# Fiesta server snapshot

This is a dated operational snapshot, not a promise that every feature has passed a real-player test. Private addresses, credentials, and host configuration are intentionally left out.

Last checked: 2026-12-05, 11:25–11:40 IST.

## Service and connection checks

- At 11:39 IST, the game, proxy, queue, and global-queue systemd units were active with zero recorded systemd restarts. The WorldTier service remained inactive. An active unit is not proof of a healthy workload.
- At 11:40 IST, Java and Bedrock RakNet status requests to the public hostname both responded with `0/20` players. These lightweight status replies do not prove that a player can log in, pass authentication, enter the queue, reconnect, or play successfully.
- At 11:30 IST, Oracle-to-Luna Java status responses took 465–544 ms (median 489 ms); a Bedrock RakNet status response took 307 ms. These are host-to-host probes, not player ping or gameplay measurements. The world is hosted in India, so putting a US proxy in front of it cannot remove the long-distance gameplay round trip.
- The public hostname resolved to Oracle in the 11:12 IST DNS check; the separate US alias did not resolve then. DNS was not rechecked as part of the 11:40 status request.
- Real-client Java and Bedrock login, queue admission, reconnect, and latency checks remain open. A RakNet status response alone does not verify the full Bedrock connection path.

## World safety and backups

- Automatic world eviction and remote offload remain disabled. The Chunky guard timer is active, but a live task-list query was unavailable; the current Chunky task state is unverified.
- The four public archive repositories had `snapshot-2026-12-04-11` as their latest release at the 11:25 IST check. Release availability does not prove ZIP integrity. The latest ZIPs have not passed full CRC or restore validation.
- The scheduled backup remains subject to its free-space preflight. No manual backup or restore was started in these checks.
- `PLUGINS.md` lists plugin files and hashes. Its latest hash check was around 06:00 IST on Dec 5; that check verifies files on disk, not which plugins are currently loaded.

## Public references

- [Overworld archive](https://github.com/open-fiestasmp/world)
- [Nether archive](https://github.com/open-fiestasmp/world-nether)
- [End archive](https://github.com/open-fiestasmp/world-the-end)
- [Maintenance archive](https://github.com/open-fiestasmp/world-maintaince)
- [Plugin inventory](PLUGINS.md) — listed files and hashes; no plugin binaries or private configuration are included.

This page omits private host addresses, firewall details, credentials, live databases, and player data. The examples in this repository are templates and must be reviewed for the target server before use.
