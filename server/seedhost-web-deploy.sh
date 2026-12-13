#!/bin/bash
# Publishes the website on the web host (the seedhost.org cPanel account). Installed as ~/bin/seedhost-web-deploy.
#
# The GitHub Actions upload key can run only this script: its authorized_keys line is
#   restrict,command="/home/<user>/bin/seedhost-web-deploy" ssh-ed25519 AAAA... seedhost-web GitHub Actions
# so whoever holds that key can publish a new site or put an earlier one back, and nothing else
# (no shell, no file access, no port forwarding). An upload may only hold static web files and one
# top-level .htaccess without handler directives, so it can't make the host run code (PHP, CGI).
#
#   publish   read a .tgz of dist/ on stdin, back up public_html, then swap the new files in
#   rollback  restore the newest backup; each further rollback goes one version further back
#
# The owner's own (full) key runs it as:  ssh <host> '~/bin/seedhost-web-deploy publish' < site.tgz
set -euo pipefail
umask 022
cmd=${SSH_ORIGINAL_COMMAND:-${1:-}}
site=$HOME/public_html
backups=$HOME/site-backups
max_upload=$((100 * 1024 * 1024))

mkdir -p "$backups" "$HOME/tmp"
exec 9>"$backups/.lock"
flock -w 600 9 || { echo "Another deploy is still running" >&2; exit 1; }
log() { printf '%s %s %s\n' "$(date '+%F %T')" "${SSH_CLIENT%% *}" "$*" >>"$backups/deploy.log"; echo "$*"; }
fail() { log "FAILED $cmd: $*"; echo "$*" >&2; exit 1; }

tmp=$(mktemp -d "$HOME/tmp/seedhost-web.XXXXXX")
trap 'rm -rf "$tmp"' EXIT

# Unpack an archive into $tmp/site after checking it holds only plain files and folders with safe paths.
unpack() {
  tar -tvzf "$1" >"$tmp/types" 2>/dev/null || fail "Not a readable .tgz archive"
  tar -tzf "$1" >"$tmp/names"
  if grep -qv '^[-d]' "$tmp/types"; then fail "The archive may only hold files and folders (no links or devices)"; fi
  if grep -Eq '^/|(^|/)\.\.(/|$)' "$tmp/names"; then fail "Unsafe path in the archive"; fi
  mkdir "$tmp/site"
  tar -xzf "$1" -C "$tmp/site" --no-same-owner --no-same-permissions
  # The certificate checks and cgi-bin belong to the host, never to an upload.
  rm -rf "$tmp/site/.well-known" "$tmp/site/cgi-bin"
  for f in index.html download.html 404.html .htaccess; do
    [ -f "$tmp/site/$f" ] || fail "The new version has no $f"
  done
  # Static files only: anything the host could run (php, phtml, cgi, shtml, .user.ini...) is refused,
  # including double extensions such as page.php.html.
  (cd "$tmp/site" && find . -type f ! -path ./.htaccess) >"$tmp/files"
  : >"$tmp/refused"
  grep -Eiv '^\./([a-z0-9_-]+/)*[a-z0-9_][a-z0-9_.-]*\.(html|css|js|json|xml|txt|svg|ico|png|jpe?g|gif|webp|avif|mp4|webm|woff2?|pdf|webmanifest)$' "$tmp/files" >>"$tmp/refused" || true
  grep -Ei '\.(php[0-9]*|phtml|phar|cgi|pl|py|sh|shtml|asp|aspx|jsp)(\.|$)' "$tmp/files" >>"$tmp/refused" || true
  if [ -s "$tmp/refused" ]; then
    fail "Only static web files can be published, not: $(head -5 "$tmp/refused" | tr '\n' ' ')"
  fi
  if grep -Eiq '\b(AddHandler|SetHandler|RemoveHandler|Action|ScriptAlias|ForceType|Includes)\b|php|x-httpd|ExecCGI|Set(Input|Output)Filter|Add(Input|Output)Filter\b|auto_(pre|ap)pend' "$tmp/site/.htaccess"; then
    fail ".htaccess may not change how files are run (handler, PHP, CGI or filter directives)"
  fi
}

# Make public_html match $tmp/site: copy the new files over (assets first, so new pages never point at
# missing files), then remove whatever the new version no longer has. .well-known and cgi-bin stay.
swap_in() {
  find "$tmp/site" -type d -exec chmod 755 {} +
  find "$tmp/site" -type f -exec chmod 644 {} +
  # Copy entry by entry: public_html itself keeps its own owner, group (nobody) and mode.
  shopt -s dotglob nullglob
  if [ -d "$tmp/site/assets" ]; then cp -R --preserve=mode,timestamps "$tmp/site/assets" "$site/"; fi
  for e in "$tmp/site"/*; do cp -R --preserve=mode,timestamps "$e" "$site/"; done
  shopt -u dotglob nullglob
  (cd "$tmp/site" && find . -mindepth 1 | sort) >"$tmp/keep"
  (cd "$site" && find . -mindepth 1 \
      ! -path ./.well-known ! -path './.well-known/*' ! -path ./cgi-bin ! -path './cgi-bin/*' | sort -r) |
    while IFS= read -r p; do
      grep -qxF -- "$p" "$tmp/keep" || rm -rf -- "$site/${p#./}"
    done
}

case "$cmd" in
  publish)
    head -c $((max_upload + 1)) >"$tmp/upload.tgz"
    [ "$(stat -c %s "$tmp/upload.tgz")" -le "$max_upload" ] || fail "The upload is larger than 100 MB"
    unpack "$tmp/upload.tgz"
    stamp=$(date +%Y%m%d-%H%M%S)
    tar -C "$site" -czf "$backups/public_html-$stamp.tgz" .
    swap_in
    ls -1t "$backups"/public_html-*.tgz | tail -n +11 | xargs -r rm -f
    log "Published; the previous version is in site-backups/public_html-$stamp.tgz"
    ;;
  rollback)
    last=$(ls -1t "$backups"/public_html-*.tgz 2>/dev/null | head -1 || true)
    [ -n "$last" ] || fail "No backup left to restore"
    unpack "$last"
    swap_in
    # Mark it used, so the next rollback goes one version further back.
    mv "$last" "$last.restored"
    ls -1t "$backups"/*.restored 2>/dev/null | tail -n +11 | xargs -r rm -f
    log "Rolled back to $(basename "$last")"
    ;;
  *)
    echo "Allowed commands: publish (with a .tgz on stdin), rollback" >&2
    exit 2
    ;;
esac
