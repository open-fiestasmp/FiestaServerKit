# FiestaSMP stack snapshot

Read-only operating snapshot. Oracle checks were made on 2026-12-08 at 00:21 IST; Luna checks at about 00:21 IST. Older evidence is labeled with its original date. These notes describe observed state, not a setup guide or a guarantee that every player-facing feature works.

## Services and routing

- At 00:21 IST, Oracle's game, proxy, queue, and global-queue systemd services were active with zero recorded systemd restarts. The game service had been active since Dec 5 at 13:34 IST; proxy and queue since Dec 4 at 06:25 IST; global queue since Dec 4 at 06:24 IST. The WorldTier systemd unit is not installed. Production world eviction and remote offload remain disabled.
- The Chunky guard timer was enabled and waiting at 00:21 IST. Its guard service completed successfully at 00:04 IST. This does not establish the in-game Chunky task state; no live task list was obtained.
- A local Oracle proxy status exchange at 00:21 IST returned 4/20 players. This is a point-in-time status count, not a real-client gameplay or latency test.
- TPS/MSPT and real-client login, authentication, queue admission, reconnect, and gameplay latency were not measured in this check. RCON is disabled. A status response or a host-to-host probe is not a substitute for a player test.
- At 00:21 IST, Luna's proxy, queue, and Oracle-tunnel user-systemd services were active with zero recorded restarts. They had been active since Dec 7 at 04:37 IST. The shared filesystem had 29,305,794,560 bytes free (about 27.3 GiB; 94% used). No enforceable Fiesta-specific quota was verified; do not stage or offload world data there.
- Luna's live sockets included TCP 25565 and 19132, and UDP 19132. UDP 19133 was not listening. The prior Geyser config and startup log reported NetherNet on 19133, so the listener remains unverified and Luna is not a validated Bedrock entry point. See [Geyser's port-forwarding guide](https://geysermc.org/wiki/geyser/port-forwarding/).
- The game world remains on Oracle in India. A US proxy cannot remove the long-distance round trip to the world. Real-client Java/Bedrock login and player-latency checks remain open; host-origin status checks only establish endpoint response.

## Storage and backups

- At 00:03 IST, Oracle root had 8,702,906,368 bytes free (about 8.1 GiB; 96% used), below the backup job's configured reserve. The weekly timer was enabled and waiting for Dec 13 at 04:00:54 IST.
- The Dec 6 backup attempt ended at 04:19 IST with a safe skip because it could not preserve the configured 15 GiB free-space reserve. No backup was created by that run. Do not lower the reserve or start a large capture while storage remains below preflight.
- Do not delete world archives or worktree data to make room without verifying recovery copies and preserving outstanding changes.

## World archives

- The latest retained release check, on Dec 7, found `snapshot-2026-12-04-11` published in the Overworld, Nether, End, and maintenance archive repositories. This is release availability, not proof that the ZIP contents are intact.
- Retained full-CRC evidence remains two passes out of eight checks: snapshot-4 End and maintenance. Snapshot-5 ZIPs have not passed full CRC checks. No CRC scan or restore validation was run for this snapshot.
- [Overworld archive](https://github.com/open-fiestasmp/world)
- [Nether archive](https://github.com/open-fiestasmp/world-nether)
- [End archive](https://github.com/open-fiestasmp/world-the-end)
- [Maintenance archive](https://github.com/open-fiestasmp/world-maintaince)
- [Dated pre-restore world snapshot](https://github.com/open-fiestasmp/world-b4-2026-12-03)

## Plugin inventory and economy

- [PLUGINS.md](PLUGINS.md) records the public plugin inventory. Its latest file-hash checks are dated Dec 5; they verify listed files on disk, not that every plugin loaded or works in-game.
- On Dec 7, the production log recorded FiestaPhysicalMarket 0.2.0 with a 1% bank fee every 30 Minecraft days and 34 buy-only shop entries. Nine local core test suites passed, but no live bank deposit, withdrawal, purchase, or auction transaction was verified. Treat the economy as configured, not fully validated.
- Community feedback captured on Dec 5 asked about claim-member limits and requested Blaze Rods and Wind Charges in the shop. The Dec 7 catalog check found neither item listed. No shop or claim settings were changed in this snapshot.

## Public references and privacy

This repository omits host addresses, credentials, private configuration, live databases, and player data. Examples are templates; review them for your own server before use. Third-party plugins remain subject to their publishers' licenses and redistribution terms.
