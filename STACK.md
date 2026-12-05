# Fiesta server snapshot

Read this as a dated operational snapshot, not a guarantee that every feature has passed a real-player test. Private addresses, credentials, and host configuration are intentionally left out.

Last checked: 2026-12-05, 06:23–06:31 IST.

## Connection checks

- The public Java endpoint answered server-status requests. Java uses TCP port `25565`.
- Geyser is configured for its `both` transport: Bedrock uses TCP and UDP port `19132`, plus UDP port `19133` for the separate NetherNet/WebRTC transport. See the [Geyser port-forwarding guide](https://geysermc.org/wiki/geyser/port-forwarding/).
- Oracle-to-Luna Java status probes succeeded 5/5, with a median response of about 497 ms. Bedrock RakNet status probes succeeded 3/3, with a median of about 248 ms.
- These are host-to-host status checks. They do not measure a player's ping or prove a Java/Bedrock login, queue transfer, or gameplay session. Real-client testing remains open. The world runs in India, so a US proxy cannot remove the long-distance trip to the world.

## World safety and backups

- Automatic world eviction and remote offload remain disabled. The Chunky guard timer is active; its live progress query at 06:23 IST reported no running task.
- The Overworld, Nether, End, and maintenance archive repositories are public. Their latest checked release is `snapshot-2026-12-04-11`.
- Release availability is not an integrity check. The latest ZIPs have not passed full CRC checks or a restore test. These are world archives, not a complete server restore.
- The scheduled world-backup timer is active. No backup or restore was started during these checks.

## Public references

- [Overworld archive](https://github.com/open-fiestasmp/world)
- [Nether archive](https://github.com/open-fiestasmp/world-nether)
- [End archive](https://github.com/open-fiestasmp/world-the-end)
- [Maintenance archive](https://github.com/open-fiestasmp/world-maintaince)
- [Plugin inventory](PLUGINS.md) — listed files and hashes; no plugin binaries or private configuration are included.

This page omits private host addresses, firewall details, credentials, live databases, and player data. The examples in this repository are templates and must be reviewed for the target server before use.
