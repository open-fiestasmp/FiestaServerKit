# fiesta stack snapshot

Checked 2026-12-04, 14:35–15:02 IST. Network figures are Oracle-host probes; they do not measure player latency.

- Oracle Main Server India hosts the authoritative Paper world. At 14:45 IST, `server.properties` showed a 20-player limit, offline-account mode, and 32-chunk view and simulation distances. AuthMe is installed, but no real-client login test was made.
- Oracle also runs the Velocity entry proxy, a separate Paper queue world, and the global queue service. All four services were active with zero recorded restarts at 14:45 IST. Main and queue `playerdata` are separate, non-symlinked directories. Queue chat capture and inventory separation still need a real-client check.
- Velocity uses offline mode with modern forwarding; both Paper backends have matching forwarding settings and secrets. AuthMe's proxy hook is enabled and its database cache is disabled. Both backend listeners are loopback-only, and UFW defaults to denying inbound connections while allowing the configured proxy and Geyser ingress. Secret values and backend addresses are omitted.
- At 14:35–14:37, five Java status probes each succeeded to the public Oracle entry and Luna's direct entry. Median TCP setup/full status exchange was 1.0/1.8 ms to Oracle and 246.9/537.4 ms to Luna. Both status responses showed 0/20 at that time. An earlier Bedrock status check at 14:00 succeeded 3/3 to each endpoint. These are status checks from Oracle, not real-client joins or gameplay latency; a proxy in the US still sends game traffic to the authoritative India server.
- An idle Paper sample at 14:39–14:40 showed 20 TPS for the 1-, 5-, and 15-minute windows. Average/minimum/maximum tick time was 0.6/0.5/5.4 ms over 5 seconds, 0.6/0.4/5.4 ms over 10 seconds, and 0.6/0.4/5.9 ms over 1 minute. No players were online; this does not establish performance under load.
- `fiesta.debarkak.xyz` resolved and TCP 25565 was reachable at 14:33. `us.fiesta.debarkak.xyz` still did not resolve. Its DNS record must be restored before players can use that name.
- Real-client Java and Bedrock joins, queue admission/reconnects, and player latency remain unverified. The proxy and queue JAR inventory is in [PLUGINS.md](PLUGINS.md); listed files do not prove that every plugin loaded.
- The guarded backup run published `snapshot-2026-12-04-11` in all four world repositories. The weekly timer is enabled for Sunday, Dec 6, around 04:02 IST; that timer-triggered run has not happened yet. No CRC or restore validation was run for this snapshot.
- The WorldTier service is absent. Production world eviction and offload are disabled, and Chunky generation remains paused. No land-claim changes have been made.

The public world snapshots live in separate repositories: [world](https://github.com/open-fiestasmp/world), [world-nether](https://github.com/open-fiestasmp/world-nether), [world-the-end](https://github.com/open-fiestasmp/world-the-end), and [world-maintaince](https://github.com/open-fiestasmp/world-maintaince). They contain world files, not a complete server restore.

This kit leaves out credentials, passwords, private addresses, and live plugin databases. Keep those in a private backup. Do not put them in an example config or commit.
