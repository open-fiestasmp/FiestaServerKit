# fiesta stack snapshot

Checked 2026-11-30. This describes Fiesta's live layout, not a ready-made install. Verify versions and settings against your own server before copying anything.

- Oracle Main Server India hosts the authoritative Paper world. The last settings read, at 04:02 IST, showed a 20-player cap, offline-account mode, and 32-chunk view and simulation distances. AuthMe handles in-game login; offline mode needs a secured proxy and backend.
- Oracle also runs the Velocity entry proxy, a separate Paper queue world, and the queue coordinator. Queue inventory and player state are separate from the main game.
- Contabo USA Server by Luna runs a remote proxy and waiting service. It routes players back to the Oracle world; it does not simulate a second copy of the world. A Java status exchange from Oracle succeeded at 04:51 IST and took about 508 ms. That is a host-to-host status measurement, not player ping. Real-client route and latency checks remain open.
- The public Java entry resolved to Oracle's observed egress at 04:53 IST. Its status response showed 0/20 at 04:51 IST. At 04:52 IST, the game, proxy, queue, and queue coordinator services were active with zero recorded systemd restarts.
- Production WorldTier eviction is disabled. The WorldTier service unit was absent at 04:52 IST. Keep eviction off until quota, recovery, and player-facing cold-load checks pass.
- At 04:19 IST, the Chunky guard timer was active, but the in-process task was not queried. Check through the server console before assuming generation is idle.
- The plugin inventory is in [PLUGINS.md](PLUGINS.md). It records files and hashes; a JAR in a folder does not prove it loaded. Fetch third-party plugins from their publishers and check compatibility and license terms.

The public world snapshots live in separate repositories: [world](https://github.com/open-fiestasmp/world), [world-nether](https://github.com/open-fiestasmp/world-nether), [world-the-end](https://github.com/open-fiestasmp/world-the-end), and [world-maintaince](https://github.com/open-fiestasmp/world-maintaince). They are world backups, not complete server restores.

This kit leaves out credentials, passwords, private addresses, and live plugin databases. Keep those in a private backup. Do not put them in an example config or commit.
