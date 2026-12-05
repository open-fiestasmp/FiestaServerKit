# Fiesta server snapshot

This is a dated operational snapshot, not a promise that every feature has passed a real-player test. Private addresses, credentials, and host configuration are intentionally left out.

Last checked: 2026-12-05, 12:36–12:43 IST.

## Service and connection checks

- At 12:36 IST, the game, proxy, queue, and global-queue systemd units were active with zero recorded systemd restarts. The WorldTier service remained inactive. The game had been running since 03:20 IST; the proxy and queue since 06:25 IST, and the global queue since 06:24 IST. An active unit is not proof of a healthy workload.
- At 12:42 IST, an Oracle-origin Java status request to the public hostname returned `0/20` players in 3.9 ms. Oracle-local status requests returned `0/20` through the proxy and `0/100` through the queue. A Bedrock RakNet status request to the public hostname returned `0/20` in 1.0 ms. These are host-origin status checks, not client login, authentication, queue-admission, reconnect, gameplay, or player-latency tests.
- The Oracle Velocity proxy is running Geyser `2.12.1-b1284` with both RakNet and WebRTC transports configured on UDP ports 19132 and 19133. The RakNet status response confirms the endpoint answers a status ping; a real Bedrock client login and WebRTC gameplay session remain unverified.
- The latest available Oracle-to-Luna host-to-host sample is historical: at 11:30 IST, Java status responses took 465–544 ms (median 489 ms), and a Bedrock RakNet status response took 307 ms. No new Luna route probe was made for this update. These measurements are not player ping or gameplay results. The world is hosted in India, so putting a US proxy in front of it cannot remove the long-distance gameplay round trip.
- The last DNS check was at 11:12 IST: the public hostname resolved to Oracle, and the separate US alias did not resolve then. DNS was not rechecked for this update.
- Real-client Java and Bedrock login, queue admission, reconnect, and latency checks remain open. A RakNet status response alone does not verify the full Bedrock connection path.

## World safety and backups

- Automatic world eviction and remote offload remain disabled. The Chunky guard timer is active, but a live task-list query was unavailable; the current Chunky task state is unverified.
- At 12:36 IST, Oracle root storage had about 10.0 GiB free, below the backup's 15 GiB free-space preflight. The weekly backup timer was active for Dec 6 at 04:04 IST. No manual backup or restore was started in these checks.
- At 12:42 IST, the Overworld, Nether, End, and maintenance archive repositories were public and each still had `snapshot-2026-12-04-11` as its latest release. The dated pre-restore preservation repository is also public. Release availability does not prove ZIP integrity; the latest ZIPs have not passed full CRC or restore validation.
- `PLUGINS.md` lists plugin files and hashes. Its latest hash check was around 06:00 IST on Dec 5; that check verifies files on disk, not which plugins are currently loaded.

## Public references

- [Overworld archive](https://github.com/open-fiestasmp/world)
- [Nether archive](https://github.com/open-fiestasmp/world-nether)
- [End archive](https://github.com/open-fiestasmp/world-the-end)
- [Maintenance archive](https://github.com/open-fiestasmp/world-maintaince)
- [Dated pre-restore world snapshot](https://github.com/open-fiestasmp/world-b4-2026-12-03)
- [Plugin inventory](PLUGINS.md) — listed files and hashes; no plugin binaries or private configuration are included.

This page omits private host addresses, firewall details, credentials, live databases, and player data. The examples in this repository are templates and must be reviewed for the target server before use.
