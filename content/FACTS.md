# SeedHost facts sheet (source of truth for website copy)

Only state things about SeedHost (Seed Hosting) that are on this sheet or in the app repo docs at v1.0.2.
If a claim is not here, leave it out.
App version described: **1.0.2** (released 16 Dec 2026). Latest release refines the heart-shaped seed-block icon, adds Settings → Help → Report an issue with a prefilled GitHub issue, and fixes a batch of hosting, update and accessibility bugs. Website: https://seedhost.org.

## What it is
- SeedHost is a free, open-source (MIT) desktop app for running a Minecraft **Java Edition** server on your own PC and
  sharing hosting with friends. The window title / app name is "Seed Hosting"; the project, website and downloads use "SeedHost".
- Platforms: **Windows x64** (portable ZIP, run `SeedHost.exe`) and **Linux x64** (`.tar.gz`, run `./seedhost-launch.sh`
  or `./install-launcher.sh` to add it to the app menu; needs a desktop Secret Service such as gnome-keyring/libsecret).
  **No macOS build yet** ("coming soon"). Builds are unsigned (Windows SmartScreen may warn).
- Builds are **unsigned**. Tell people to keep independent backups of worlds they care about and to test with a spare world first.
- Price: free. SeedHost does **not** sell or provide cloud hosting. Your own computers supply CPU, RAM, storage and internet.
- Not an official Minecraft product; not approved by or associated with Mojang or Microsoft.
- Downloads: https://seedhost.org/download (also GitHub Releases: https://github.com/seedhost/seedhost/releases).
  Source: https://github.com/seedhost/seedhost . Help / bugs: https://github.com/seedhost/seedhost/issues .
- In-app updates (Settings -> App -> Updates) verify `SHA256SUMS.txt` before installing.

## Creating and importing servers
- Setup guide creates an official **Vanilla** or **Fabric** server for you. It downloads Mojang's official Java runtime
  (SHA-1 verified) into its own folder if you don't have a compatible Java; Java is not required up front.
- New worlds can use a **custom seed** and a **terrain preset** (world type). "Same seed" reset regenerates the world
  from the same seed (refuses rather than making a random world if the seed can't be recovered).
- **Import** an existing stopped server folder, a `.zip` of one, or a `.mrpack` modpack. SeedHost copies it into a
  managed folder; your original folder is never modified. Server types detected on import include Paper, Purpur,
  Fabric, Quilt, Forge and NeoForge layouts (best effort).
- You can keep **multiple worlds** on one PC.

## Running a server (what the app shows)
- Start / Stop, live **Console** (send commands), **Performance** monitor (CPU, memory, tick health, uptime),
  **Players** tab (online + offline: OP, ban, whitelist).
- **Optimize server**: one click, hardware-aware: JVM memory flags, `server.properties` tuning, performance mods, and an
  optional Vanilla -> Fabric switch. Byte-exact **Undo** afterwards.
- **Automation**: scheduled restarts with countdown warnings, rotating announcements, welcome messages, and stop an
  empty server after a chosen time. On Windows a solo server can start when you sign in.

## Mods (Modrinth)
- Built-in **Modrinth** browser: search, install with dependency resolution, SHA-512 verified downloads, conflict detection.
- Puts server mods in `mods/` and client-only mods in a separate **client pack**; **Export client pack** so friends
  can install the same player-side mods. (Client pack contains only client mods, not every server mod.)
- **Update** / **Update all** (Update all backs the world up once first and reports what failed).
- Loader support for mod browsing: Fabric, Quilt, Forge, NeoForge layouts detected (best effort); releases preferred over betas.

## Backups (snapshots)
- Content-addressed **SHA-256 snapshots** of the world, incremental (unchanged files are reused, so repeat backups are small).
- Restore goes into a **separate managed folder** after you confirm (doesn't overwrite the live world blindly).
- Pin a favourite backup, delete old ones, retention settings ("Keep backups"), **Free up space** cleanup,
  **Copy to another drive**.
- A backup is taken automatically before risky actions such as "Update all" mods.

## Public address without port forwarding (playit.gg)
- Optional one-click **playit.gg** integration: "Sign in with playit.gg" in the setup guide's Public address step.
  SeedHost downloads playit.gg's official agent (pinned version, SHA-256 checked) into its own folder (no admin rights,
  nothing installed system-wide). You sign in or create a **free playit.gg account** once per PC and approve.
- Every world then gets its own public address like `something.tun.ply.gg` / `*.joinmc.link`. Friends type it into
  Minecraft's Multiplayer screen. Minecraft `online-mode` stays on.
- SeedHost **never changes your router, firewall or startup entries**. No port forwarding, no Hamachi/VPN needed for players.
- The app checks the address answers (Minecraft status ping) and detects deleted playit tunnels/agents and offers to replace them.
- Credentials are encrypted with the OS (Electron safeStorage).

## Hosting with friends (hosting groups) - the core idea
- Make a **Multi-host group** for a world and invite friends (by username through the account directory, or with a
  single-use invite code). Everyone who wants to *host* installs SeedHost (same version on every PC).
- **Only one PC hosts at a time.** SeedHost keeps an ownership record so two people can never run the same world at
  once (no "split-brain" copies). The app shows who is hosting ("Maya is hosting this server") and when you can start.
- **Handoff:** the host presses Stop and waits for the save to finish; the world is sent back to the group
  ("Sending the world to the group..."). The next friend presses **Start**, gets the latest **verified** copy, and the
  server starts on their PC. Players reconnect once it's ready.
- Transfers use mutual certificate-pinned TLS (encrypted, each PC verifies the other). Snapshots are verified by SHA-256.
- **Important limitation:** between sessions the group's world is stored on the group's home PC (by default the PC that
  created the group, i.e. the owner's). **That PC must be online/reachable for handoffs.** If you want both players'
  PCs to be able to go offline, use "Keep this group online" on a spare PC (below).
- Players who only play (don't host) do **not** need SeedHost: they need Minecraft Java, the address, the right game
  version and any required client mods.
- Closing a group: the owner keeps the world; other members' copies are removed after confirmation.

## Keep this group online (always-on device)
- One switch, **Keep this group online**, turned on from a PC that stays on (a desktop, laptop, home server or mini PC
  you leave running; it must run SeedHost on Windows or Linux x64). Call it "an always-on device" or "a PC that stays on".
  Never promise "any device".
- Two modes:
  - **Address + hand-offs**: that PC stores the world between hosts and keeps **one group address** (its playit.gg
    address) that forwards players to whoever is hosting. It never runs Minecraft itself.
  - **Address + server**: same, plus that PC **runs the server itself when nobody else is hosting**, so the world is
    reachable even when every friend is offline.
- If it's another member's PC, the owner approves the move ("Waiting for <owner> to allow this").
- Without Keep online, the address players use is the hosting PC's own playit address (so it can change when the host changes).
- Docs: https://github.com/seedhost/seedhost/blob/main/docs/always-on.md

## Bedrock players (crossplay)
- Optional switch **Let Bedrock players join** (Server settings -> Bedrock players, or setup guide). Installs
  **Geyser + Floodgate** (checksum-verified, from GeyserMC) so Bedrock Edition players (phones, tablets, consoles,
  Windows Bedrock) can join the Java server.
- Works on **Paper, Purpur, Fabric and NeoForge** servers. Not available for Vanilla, Forge or Quilt (switch is disabled
  with an explanation). Geyser on Fabric/NeoForge supports only the newest Minecraft versions; if no build fits, the app
  refuses and changes nothing. Bedrock uses its own UDP port per world.
- Note: SeedHost's setup guide *creates* Vanilla or Fabric; Paper/Purpur/NeoForge come from importing an existing server.

## Safety / honesty points worth using
- Original folders stay untouched on import. Deleting a server in SeedHost doesn't touch your original folder or tunnels.
- Nothing silently changes your OS (router, firewall, startup). Peer listeners default to localhost.
- Automated verification covers core logic, transfers, Modrinth installs and real Vanilla/Fabric servers; it does NOT prove
  every modpack works or cross-household networking in every setup. Keep backups; only run server jars/mods you trust.

## Screenshots available for pages (Seed Hosting 1.0, sample world "Mossy Hollow", sample players Maya and Theo)
Use as `<img src="@@NAME@@" ...>`; always say in the caption it's a sample world.
- `home.webp`       - Home screen (1440x900): Mossy Hollow, Sky Islands and Copper Canyon with pixel-art landscapes and join addresses.
- `appearance.webp` - App settings -> Appearance (1440x900): dark/light/system themes, six accent colours, four backgrounds, sounds.
- `storage.webp`    - App settings -> Storage (1440x900): Review space, Clear cache and movable Data location.
- `app2.webp`       - Overview of a running Fabric 1.21.1 server (1180x800): CPU/memory graphs, tick health, "Optimized" badge.
- `app1.webp`       - Mods tab (1180x800): server mods (Lithium, Fabric API) and client pack (Sodium, Iris Shaders).
- `app0.webp`       - Backups tab (1180x800): backup list with a pinned backup, retention, Copy to another drive.
- `shot-group.webp`   - Sharing -> Group (1180x800): group members and the "Keep this group online" card (Address + hand-offs, Online).
- `shot-waiting.webp` - Banner "Maya is hosting this server" on another member's PC (1180x800).
- `shot-sending.webp` - Stopping: "Sending the world to the group..." handoff progress (1180x800).
- `shot-library.webp` - Home: "Your worlds" with Mossy Hollow running and its join address (1180x800).
- `shot-console.webp` - Console tab with live server log and command box (1180x800).

## Words to avoid on the site
- "mini PC" as the requirement (say always-on device / PC that stays on). "any device". "24/7 free cloud hosting".
- relay, lease, fingerprint, ledger, park (internal jargon).
- Claims about user counts, reviews, ratings, speed numbers, or "best" without evidence.
