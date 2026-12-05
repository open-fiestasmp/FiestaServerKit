# FiestaSMP stack snapshot

Observations checked between 19:07 and 20:04 IST on 2026-12-05. Individual checks are time-stamped below; this is a dated operating snapshot, not an installation recipe or a guarantee that every player-facing feature passed a real-client test.

## Services and routing

- At 20:04 IST, Oracle's game, proxy, queue, and global-queue units were active with zero recorded systemd restarts. The WorldTier unit was absent. The Chunky guard timer was active with its state set to `target`; the live Chunky task list could not be queried. RCON is disabled and the game service has no console TTY, so current TPS/MSPT are unverified.
- At 19:29:17 IST, Java and Bedrock RakNet status checks to the public hostname both returned 1/20. Their roughly 1 ms response times were measured from Oracle; they are not player latency measurements or real-client login tests.
- At 19:21 IST, two public DNS resolvers returned no Minecraft Java SRV record. A separate 19:07 IST check found the hostname's address matched Oracle's observed outbound address, so the public hostname currently points to Oracle, not Luna.
- Luna's proxy and queue were active with zero recorded restarts; its Oracle tunnel was active with seven historical restarts. Its local Java status endpoint returned 0/20. Three Oracle-origin status probes to Luna's proxy at 19:07 IST had a 243 ms median. These are host-to-host checks, not player login or gameplay tests.
- The game world remains on Oracle in India. Sending a player through a US proxy cannot remove the long-distance round trip to that world. Real-client Java/Bedrock login, authentication, queue admission, reconnect, and player-latency checks remain open.
- Luna's Bedrock route is not validated: the active Geyser configuration and startup log claim both transports are configured, but the current socket check disagrees. Do not treat Luna as a tested Bedrock entry point. See [Geyser's port-forwarding guide](https://geysermc.org/wiki/geyser/port-forwarding/).
- Paper's log through 19:27 IST recorded three joins, three quits, and three disconnects. None matched timeout, packet-24, decoder, watchdog, or exception patterns. The proxy journal had six disconnect-related entries but no timeout, reset, or error matches. This short log sample does not prove the earlier disconnect and high-ping reports are resolved.

## Storage and backups

- At 20:04 IST, Oracle free space remained below the configured backup preflight reserve. The timer is active and next due on Dec 6 at 04:02 IST; it has no timer-triggered run recorded, so the next attempt should skip unless free space improves.
- At 19:53 IST, Luna's shared filesystem had limited headroom. The quota tool was unavailable and the unprivileged Btrfs quota query was denied, so an enforceable Fiesta-specific quota is unverified. The planned storage headroom is not available; world staging and remote offload remain disabled.
- WorldTier production eviction remains disabled. The Chunky target hold is set, but the actual in-process task list was not verified in this check.

## World archives

- At 19:21 IST, the Overworld, Nether, End, and maintenance repositories were public and each had `snapshot-2026-12-04-11` as its latest release. The older archive and the dated pre-restore repository were public too.
- Release availability does not prove ZIP integrity. The latest snapshot ZIPs have not passed full CRC or restore validation; retained full-CRC evidence from the older checks is two passes out of eight.
- [PLUGINS.md](PLUGINS.md) lists plugin files and hashes. The Oracle game-server JAR hashes were rechecked at 19:51 IST on Dec 5, and Luna proxy/queue JAR hashes at 20:02 IST; both match the table. PlaceholderAPI hashes remain from 14:45 IST, and Oracle proxy/queue hashes remain historical from about 06:00 IST because those directories were not readable.

## Public references

- [Overworld archive](https://github.com/open-fiestasmp/world)
- [Nether archive](https://github.com/open-fiestasmp/world-nether)
- [End archive](https://github.com/open-fiestasmp/world-the-end)
- [Maintenance archive](https://github.com/open-fiestasmp/world-maintaince)
- [Dated pre-restore world snapshot](https://github.com/open-fiestasmp/world-b4-2026-12-03)
- [Plugin inventory](PLUGINS.md)

This repository omits host addresses, credentials, private configuration, live databases, and player data. Its examples are templates; review them for your server before use.
