#!/usr/bin/env bash
# Manual publish from the owner's PC. The normal path is GitHub: a push or merge to main runs
# .github/workflows/site.yml, which builds, checks and (once the owner approves the deploy) publishes.
#   ./deploy.sh            build, run the local checks, upload, then check the live site
#   ./deploy.sh --rollback put the previous live version back (again = one more version back)
# It only publishes a clean copy of GitHub's main, so the live site never drifts from the repository.
# Needs deploy.env (SEEDHOST_WEB_USER=<cPanel user>, SEEDHOST_WEB_HOST) and ~/.ssh/seedhost_web_ed25519
# (the owner's full-access key). On the host, ~/bin/seedhost-web-deploy (server/seedhost-web-deploy.sh) does the swap.
set -euo pipefail
cd "$(dirname "$0")"
source ./deploy.env
HOST=${SEEDHOST_WEB_HOST:-server359.web-hosting.com}
SSH=(ssh -i "$HOME/.ssh/seedhost_web_ed25519" -p 21098 -o BatchMode=yes -o StrictHostKeyChecking=accept-new "$SEEDHOST_WEB_USER@$HOST")
unset PLAYWRIGHT_BROWSERS_PATH  # use Playwright's default browser cache

if [[ "${1:-}" == --rollback ]]; then
  "${SSH[@]}" '~/bin/seedhost-web-deploy rollback'
  exit
fi

git fetch -q origin main
[[ -z "$(git status --porcelain)" ]] || { echo "There are uncommitted changes: commit and push them to GitHub first." >&2; exit 1; }
[[ "$(git rev-parse HEAD)" == "$(git rev-parse origin/main)" ]] || { echo "This copy is not at GitHub's main: push or pull first." >&2; exit 1; }

python build.py > /dev/null
# Local stand-in for the host first: the same checks must pass before anything is uploaded.
node serve.cjs 8799 > /dev/null & server=$!; trap 'kill $server 2>/dev/null' EXIT; sleep 1
SITE=http://127.0.0.1:8799 node check.cjs | tail -2

tar -C dist -czf - . | "${SSH[@]}" '~/bin/seedhost-web-deploy publish'

sleep 2; SITE=https://seedhost.org node check.cjs | tail -2
