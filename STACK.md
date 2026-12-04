# fiesta stack snapshot

Checked 2026-12-04, 13:47–14:13 IST. Network figures came from Oracle and do not establish player latency.

- Oracle Main Server India hosts the authoritative Paper world. `server.properties` showed a 20-player limit, offline-account mode, and 32-chunk view and simulation distances at 14:03 IST. The AuthMe JAR and config are present. The current log has AuthMe-related login/session entries, but no real-client login check was made.
- Oracle also runs the Velocity entry proxy, a separate Paper queue world, and the global queue service. All four units were active with zero recorded systemd restarts at 13:47 IST. The main and queue `playerdata` paths are separate, non-symlinked directories. The queue log shows FiestaChatArchive and FiestaQueueHold startup entries; queue chat capture and inventory separation still need a real-client check.
- The direct Luna entry answered Java status exchanges and Bedrock RakNet pings from Oracle. TCP connection setup took a median 247.6 ms; a full Java status exchange took 758.1 ms; Bedrock status pings took 256.0 ms. Oracle's main entry returned medians of 3.2 ms for Java status exchanges and 1.8 ms for Bedrock status pings.
- `fiesta.debarkak.xyz` resolved at the time of the checks. The documented `us.fiesta.debarkak.xyz` name returned NXDOMAIN from two public DNS resolvers, although Luna's direct endpoint answered. Its DNS record must be restored before players can use that name.
- Real-client Java and Bedrock joins, queue admission and reconnects, and player latency remain unverified. The proxy and queue JAR inventory is in [PLUGINS.md](PLUGINS.md); listed files do not prove that every plugin loaded.
- `snapshot-2026-12-04-11` is published in all four world repositories. The weekly backup timer is enabled for Dec 6 around 04:00 IST; a timer-triggered backup has not yet been observed. No CRC or restore validation was run for this snapshot.
- The WorldTier service is absent, and production world eviction and offload are disabled. Chunky generation is paused. No land-claim changes have been made.

The public world snapshots live in separate repositories: [world](https://github.com/open-fiestasmp/world), [world-nether](https://github.com/open-fiestasmp/world-nether), [world-the-end](https://github.com/open-fiestasmp/world-the-end), and [world-maintaince](https://github.com/open-fiestasmp/world-maintaince). They contain world files, not a complete server restore.

This kit leaves out credentials, passwords, private addresses, and live plugin databases. Keep those in a private backup. Do not put them in an example config or commit.
