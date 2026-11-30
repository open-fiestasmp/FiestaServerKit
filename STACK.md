# fiesta stack snapshot

Checked 2026-11-30, 06:22–06:35 IST. This describes Fiesta's live layout, not a ready-made install. Verify versions and settings against your own server before copying anything.

- Oracle Main Server India hosts the authoritative Paper world. At 05:43 IST, its live settings showed a 20-player cap, offline-account mode, and 32-chunk view and simulation distances; AuthMe was enabled. Offline mode needs a secured proxy and backend.
- Oracle also runs the Velocity entry proxy, a separate Paper queue world, and the queue coordinator. Queue inventory and player state are separate from the main game.
- Contabo USA Server by Luna runs a remote proxy and waiting service. It routes players back to the Oracle world; it does not simulate a second copy of the world. A single Java status exchange from Oracle succeeded at 06:22 IST and took about 514 ms. That is a host-to-host status measurement, not player ping. Real-client route and latency checks remain open.
- At 06:22 IST, the public Java entry returned 0/20 and the Luna edge returned 0/20. The public hostname resolved to Oracle's observed outbound address at 06:23 IST. These are point-in-time, Oracle-originated checks; they do not confirm a real player's route or latency. At 06:22 IST, the game, proxy, queue, and queue coordinator services were active with zero recorded systemd restarts.
- Production WorldTier eviction is disabled. Its service unit was absent at 06:23 IST. Keep eviction off until storage limits, recovery, and player-facing cold-load checks pass.
- A read-only Paper console query at 06:00 IST reported no Chunky tasks; the guard timer was active. At 06:35 IST, Oracle remained below its 15 GiB free-space reserve, so do not resume generation or large storage jobs until headroom recovers.
- The plugin inventory is in [PLUGINS.md](PLUGINS.md). It records files and hashes; a JAR in a folder does not prove it loaded. Fetch third-party plugins from their publishers and check compatibility and license terms.

The public world snapshots live in separate repositories: [world](https://github.com/open-fiestasmp/world), [world-nether](https://github.com/open-fiestasmp/world-nether), [world-the-end](https://github.com/open-fiestasmp/world-the-end), and [world-maintaince](https://github.com/open-fiestasmp/world-maintaince). They are world backups, not complete server restores.

This kit leaves out credentials, passwords, private addresses, and live plugin databases. Keep those in a private backup. Do not put them in an example config or commit.
