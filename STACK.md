# FiestaSMP stack snapshot

## Storage safeguards and backup staging — 2026-12-21 11:50 IST

The game, proxy and both queue services were active. Their recorded automatic
restart counts were 2, 0, 1 and 0 respectively. The new disk guard is active
with no recorded restarts. It requests a clean game stop below its emergency
reserve and blocks game starts until the start reserve is available. Its
stop path was checked with a disposable service.

The guarded snapshot pipeline is staging public changes. It has not published
a new release or captured a new recovery point. Capture waits for sufficient
free space, available memory and an empty server. The most recent public
releases remain the December 18 snapshots. The pipeline keeps its staging
journal for recovery after an interruption.

Production world offload and eviction remain disabled. The dedicated remote
volume has a verified cap. The [daemon draft](https://github.com/open-fiestasmp/fiesta-tiered-daemon/pull/3)
and [Paper draft](https://github.com/open-fiestasmp/FiestaWorldTierPaper/pull/2)
have passing checks for their reviewed revisions. Deployment, a verified
recovery point, an offline layout migration and a monitored pilot remain
outstanding. Low local free space continues to block rollout.

## Runtime and storage checkpoint — 2026-12-21 10:20 IST

The game, proxy and both queue services were active at the check. Their recorded automatic restart counts were 2, 0, 1 and 0 respectively. The game reported 20 TPS in the 10:00 IST sample. This was a low-load sample.

Production world offload and eviction remain disabled. Chunky reported no tasks running. The dedicated remote allocation passed its quota check. The local free-space reserve remains below the rollout threshold. The latest public world releases are still the December 18 snapshots; a guarded staging job is in progress, with publication and a fresh recovery capture still pending.

The guarded daemon and Paper changes remain in draft review. Their checked CI runs passed. A reviewed build, verified recovery point, stopped-writer layout migration and monitored pilot remain necessary. Full client latency and Bedrock gameplay remain unverified.

## Isolated offload verification — 2026-12-21 04:06 IST

- The disposable Paper/FUSE test passed a guarded move and cold recall
  through the dedicated SFTP volume. The recall took about 10 seconds in this
  synthetic test. It does not measure real-player latency.
- The standalone SFTP round trip and the Go race suite also passed. An earlier
  quota check failed once, and two earlier runtime attempts were blocked by
  test-environment restrictions. The cause of the intermittent quota check
  failure remains unverified.
- Production offload and eviction remain disabled. Draft review, a validated
  recovery point, a stopped-writer migration and a monitored pilot remain
  outstanding. The world snapshot is still staging and has not been published.
- The game, proxy and both queues were active with zero recorded systemd
  restarts at 04:05 IST. The local status checks reported no players at that
  time. Root storage was at 92% used, with about 17 GiB available.

## Main capacity, storage and backups — 2026-12-21 03:22 IST

- The main server now has 5 slots. Both queue edges and the shared coordinator
  use the same limit. The waiting server remains at 100 and the public listing
  hides the maximum. The game and proxy services were active after the change.
- The old spawn-trust plugin and its commands have been retired. LandClaim
  remains installed. Unclaimed areas do not inherit the old spawn protection.
- A guarded incremental world snapshot is staging. It has not yet been
  published or independently restore-tested. The scheduled backup previously
  timed out waiting for a quiet window. Autosave recovery remains guarded.
- The dedicated offload volume has a verified 100 GB cap. Files outside the
  volume are included in application-level accounting but do not share that
  filesystem cap. Production offload and eviction remain disabled.
- The WorldTier and Paper safety changes are still in draft reviews. Hosted
  checks passed for the checked revisions. A validated recovery point,
  reviewed deployment, stopped-writer layout migration and monitored pilot
  remain necessary. Chunky generation is held.
- Regenerable build caches and unused Codex runtime copies were cleared.
  Active runtimes, conversation history, live world data, and recovery
  databases were preserved.

## Queue and retired spawn guard — 2026-12-21 01:30 IST

Both proxies and the shared coordinator run the queue capacity update. Java
protocol clients completed registration, queue transfer and reconnect through
both routes. The four local game and proxy/queue services were active with
zero recorded restarts. Real Bedrock gameplay and player cold-load latency
remain unverified.

FiestaSpawnGuard is no longer installed. Its namespaced commands do not
resolve, and LuckPerms has no entries for its three permission nodes. LandClaim
remains installed. The old guard's source and rollback files were retained.
Production world-tier eviction and offload remain disabled.

## Land claims and runtime — 2026-12-20 23:02 IST

The game server restarted after the legacy spawn guard was archived. Paper logged that LandClaim loaded the saved claims. The old guard radius no longer applies, so unclaimed areas are outside LandClaim protection. An isolated test verified claim ownership and trust permissions. A live player trust test remains unverified.

The game, proxy and queue services were running at the check. Production world offload and eviction remain disabled. The scheduled backup was waiting for a quiet window. See [the inventory](PLUGINS.md) for current plugin hashes.

## Guarded layout rehearsal — 2026-12-18 10:37 IST

- The dedicated offload folder has a verified 30 GB cap without changing
  shared-host account or system quotas. Proxy and backup data outside the
  folder are not covered.
- A copied world bundle passed a verified round trip through the volume.
  The isolated Paper/FUSE/SFTP test passed with forward and rollback layout
  moves and guarded recall. The full Go race suite and vet passed.
- The [daemon draft](https://github.com/open-fiestasmp/fiesta-tiered-daemon/pull/3)
  includes the resumable offline layout tool. Both hosted checks passed for
  the latest revision at 10:37 IST.
- Production offload and eviction remain disabled. No live world files moved.
  Reviewed Paper deployment, independent recovery validation and a monitored
  pilot remain outstanding.
- At 10:35 IST the game, proxy and both queue services were active with zero
  recorded systemd restarts. The world-tier service was inactive.

## Queue admission and live checks — 2026-12-18 00:40 IST

- Both proxy edges and the shared coordinator loaded the updated queue bridge.
  The game and waiting backend did not need a restart. Rollback copies were kept.
- Java protocol clients completed login and reconnect through both routes.
  A separate Luna check verified game → queue → game from backend join logs.
  The same transition was checked through the public route. Temporary test
  accounts and their generated files were removed.
- The bridge distinguishes high network round trips from fresh backend tick
  health. An empty backend can admit its first player without a player-carried
  health report. Occupied backends with missing or unhealthy metrics retain
  the slower guard. Capacity and shared head-of-queue checks still apply.
- Isolated Paper/Velocity and delayed-response capacity tests passed. The
  [Queue Bridge PR](https://github.com/open-fiestasmp/FiestaQueueBridge/pull/2)
  passed its four coordinator CI jobs. These checks do not measure real-player
  latency or establish Bedrock gameplay.
- At 00:40, the game, both local proxy/queue services and the coordinator were
  active with zero recorded automatic restarts. World-tier eviction and offload
  remain disabled and Chunky generation remains paused. The shared storage
  quota is still unverified.

## Runtime and queue checks — 2026-12-17 22:22–22:40 IST

- The live /about command showed the confirmed May 4, 2023 server start date.
  Its age is calculated from that date.
- The game, proxy, queue and global queue services were active with zero
  recorded systemd restarts. An idle Spark sample reported 20 TPS and a
  4.3 ms one-minute p95 tick duration. This is not a load test.
- The [Queue Bridge PR](https://github.com/open-fiestasmp/FiestaQueueBridge/pull/2)
  added isolated capacity and delayed-coordinator reconnect checks. Local
  unit, Java integration and reconnect tests passed; the four hosted checks
  passed. This test-only change was not deployed.
- Production world-tier eviction and offload remain disabled. The shared
  storage host still has no verified enforceable Fiesta-specific quota.
  Chunky generation remains paused.

## Queue bridge rollout — 2026-12-17 18:51–19:02 IST

- Both proxies loaded the same FiestaGlobalQueue build. The update moves
  arrival and departure writes off proxy callbacks and preserves their order
  across reconnects. A delayed-coordinator regression, coordinator unit tests,
  and an isolated two-admission capacity test passed locally.
- A temporary Java protocol client completed a game-to-queue-to-game round trip
  through Oracle after rollout. Through Luna it reached the game and returned
  to the queue, but a later re-admission attempt timed out. The temporary
  accounts and their generated files were removed. These checks do not
  establish player latency under load or authenticated Bedrock gameplay.
- The [Queue Bridge source PR](https://github.com/open-fiestasmp/FiestaQueueBridge/pull/2)
  remains open. Its four hosted Python checks passed. The Java and capacity
  checks were run locally.
- At 19:01, Spark reported 20 TPS and 0.4 ms one-minute p95 tick duration
  during an idle sample. Chunky reported no tasks. Production world-tier
  eviction and offload remain disabled. The shared Luna quota and real-client
  Bedrock checks remain open.

## Live checks and isolated storage safety — 2026-12-15 17:17–17:44 IST

- The main game and queue admission threshold were set to 20. The waiting server remains at 100, the public listing hides the maximum, and view and simulation distances remain 32. A guarded restart completed with no players connected at the final check. The game recorded one automatic restart during the stop race. A graceful-stop helper was installed and tested with a disposable service. The live helper has not yet been exercised by a later restart.
- At 17:20, a Java protocol client completed a queue-to-game round trip. Earlier authenticated Java checks also passed. At 17:44, both Bedrock status endpoints answered with protocol 2259. A full Bedrock gameplay login was not verified.
- At 17:41, Spark reported 20 TPS and one-minute tick durations of 15.9/22.9/30.8/63.4 ms (minimum/median/95th percentile/maximum). This is a short sample with low occupancy. At 17:40, the public status showed one player and the waiting server showed zero.
- At 17:44, three public Java status requests completed in 2.8–6.9 ms from Oracle and three direct Luna requests in 486–496 ms. These are host-to-host status timings. Luna still forwards gameplay to Oracle, so real-client latency and a full load test remain open.
- At 17:41, Chunky reported no tasks. The guard timer was active. Production world eviction and offload remain disabled. No chunks were generated, trimmed or offloaded during these checks.
- At 17:42, the disposable Paper/FUSE admission test, remote-only unlink and Chunky-lock regressions, OpenSSH transfer test, Btrfs quota test, Go race suite and vet had passed. The Paper fixture used an earlier local bundler, while the current draft's hosted integration checks passed separately. These tests do not establish production safety or player-facing cold-load latency.
- The shared Luna filesystem still reported quotas disabled at 17:42. The prototype enforces a 30 GB application limit with 28 GB high water, but a dedicated, enforceable total-account quota is not provisioned. Existing Fiesta data already exceeds the requested cap. Owner approval and a storage plan are needed before any pilot.
- All four public world repositories still list the Dec 13 snapshot. The backup timer remains active for Dec 20. Retained full CRC evidence remains 2 of 8 checks from the earlier snapshot. No new CRC scan ran. Availability alone does not establish integrity.
- At 17:39, the Paper, WorldTier and daemon draft PR checks passed, as did the open queue-bridge checks. The Chunky backport PR is merged. No draft was deployed as a production world-tier service.

These notes are ordered by check time. Older entries describe the state at that time. Luna still forwards gameplay to the Oracle-hosted world. Real-client latency checks and an enforceable Fiesta-specific Luna storage quota remain outstanding.

## Fresh safety, queue, and resource check — 2026-12-15 01:22–01:39 IST

- FiestaWorldTierPaper PR #1 has merged to its source repository. Its hosted marker and Paper integration checks passed. This was a source-only merge: the production Paper process was not rebuilt or restarted, the world-tier service remains inactive, and production eviction/offload remains disabled.
- At 01:35, Paper, Velocity, queue, and global-queue services were active with zero systemd restarts. The 20-player limit, offline-account support, and 32/32 view/simulation distances remain configured. A status handshake showed one player on the game route and none in the waiting queue; this does not verify a real queue admission or reconnect.
- At 01:22, Spark reported 20 TPS; one-minute tick durations were 15.5/17.6/20.3/72.9 ms (minimum/median/95th/max). A short process sample used about 2.1–2.3 of four CPU cores. A thread dump showed active BlueMap tile rendering. BlueMap is configured with one low-priority render worker; no render or simulation setting was changed.
- Read-only coordinator database inspection at 01:34 showed both expected edge heartbeats fresh and no queued entries. Luna’s coordinator refresh had 29 timeout warnings in the preceding 24 hours but none in the latest 30 minutes. Three read-only requests through its SSH forward returned in about 0.49 seconds; they did not exercise signed queue claims or player handoff. Real-client queue admission, reconnect, and gameplay remain unverified.
- Luna’s shared filesystem has no verified enforceable Fiesta-specific quota. No world data has been offloaded. Keep eviction/offload disabled until the total-account limit and reserve are enforced and the full safety gates pass.
- The four public world repositories still list `snapshot-2026-12-13-1` as latest. No full ZIP CRC or restore check was run, so availability is verified but archive integrity is not.

## Fresh Oracle performance and Luna backend route check — 2026-12-15 00:10–00:19 IST

- From Luna, the Velocity endpoint and its local queue Paper endpoint returned Java status in about 14 and 19 ms. The configured main-game backend also returned Paper status through the Oracle tunnel in about 502 ms. All three status responses showed zero online. These checks confirm host-to-host status paths only; they do not confirm player login, queue transfer, reconnect, or gameplay.
- Oracle's read-only Spark sample at 00:19:55 reported 20 TPS. Tick durations (min/median/95th/max ms) were 0.2/0.3/0.4/8.1 over 10 seconds and 0.2/0.3/0.4/8.1 over one minute. CPU was 2% system-wide and 0% for Paper over the reported windows. The status probes earlier in this check showed zero players; no load benchmark was performed.
- At 00:19:57, Paper, proxy, queue, and global queue were active with zero recorded systemd restarts. No production change was made.

## Fresh Luna route, storage, and plugin check — 2026-12-15 00:10–00:13 IST

- Luna's active Velocity service is `fiesta-velocity.service`; its queue service and Oracle tunnel were also active. The inactive `fiesta-proxy.service` name is stale and does not represent Luna's current proxy unit. The active Velocity and queue units each had zero recorded restarts; the tunnel had ten lifetime restarts.
- Luna's shared filesystem was 78% used with about 108 GB available. Btrfs quotas were disabled, and the Fiesta directory had no verified hard quota. Do not offload or enable eviction there.
- A Java status exchange from Oracle to Luna completed in about 480 ms and returned a Velocity response. This is host-to-host status timing, not player ping or proof of a real login. Luna still routes gameplay to Oracle, so it does not give U.S. players a local world.
- At 00:13, all seven JARs in each of the Oracle proxy, Oracle queue, Luna proxy, and Luna queue directories matched the public inventory by filename and SHA-256. This checks files on disk, not that every plugin loaded or works. [PLUGINS.md](PLUGINS.md) records the inventory.
- No route, service, setting, queue, world, or player data changed.

## Fresh QueueBridge integration smoke — 2026-12-15 00:02 IST

- Compiled the current FiestaQueueBridge source in a temporary directory against the installed Velocity and AJQueue APIs. All 11 coordinator unit tests and the Java integration smoke passed. The smoke covers shared FIFO/claims, AJQueue wrappers, login grace, duplicate suppression/cancellation, and fail-closed behavior during an injected coordinator outage.
- This used a temporary local coordinator. It does not verify live Oracle/Luna queue admission, cross-proxy reconnect, or gameplay. QueueBridge PR #2 is open with four passing CI checks; no production change was made.

## Fresh Paper safety and Chunky check — 2026-12-15 00:00 IST

- A read-only `/chunky progress` console query returned `No tasks running.` The WorldTier service is inactive and no WorldTier JAR was found in the live Paper plugin directory. Production eviction/offload remains disabled.
- The WorldTierPaper marker fixture passed all seven groups on the current open PR head; GitHub reports both checks passing. The PR has no submitted review and has not been merged or deployed. CI and fixture results do not establish production eviction safety or player cold-load performance.
- Paper, Velocity, and both queue services were active with zero recorded systemd restarts at 23:58 IST. No production setting, service, route, queue, world, or player data changed.

## Fresh direct Luna Java endpoint check — 2026-12-14 23:55 IST

- From Oracle, a Java status handshake to Luna's public proxy endpoint completed successfully. TCP connect took 328.5 ms and the full status exchange took 613.6 ms. Velocity replied with 0 online and a 20-player maximum.
- This confirms the endpoint answered from Oracle. It does not confirm that the endpoint is reachable from a player's network or that a real client can authenticate and join. A `...` status field in a launcher screenshot is not a completed login result.
- Luna still forwards gameplay to the Oracle world, so this path does not give U.S. players a local world or remove the cross-region game latency. No real-client test or route/configuration change was made.

## Follow-up idle Spark and status sample — 2026-12-14 23:41 IST

- A read-only `spark tps` console query reported 20 TPS across 5-second, 10-second, 1-minute, 5-minute, and 15-minute windows. Tick durations (min/median/95th percentile/max ms) were 0.3/0.4/0.4/5.1 over 10 seconds and 0.3/0.3/0.4/7.0 over one minute. CPU use was 3/3/3% system-wide and 1/1/0% for Paper over 10 seconds, 1 minute, and 15 minutes.
- At 23:41:43, local status showed 0 online at the public proxy (maximum hidden), 0/20 on Paper, 0/100 in the queue, and no established proxy sessions. This is an idle sample, not evidence of performance under player load or proof that the previous lag report is fixed for all users.
- The Paper journal had no packet-24/decoder, watchdog, slow-tick, or timeout matches in its preceding 30-minute sample. No setting or service was changed.
- A separate 24-hour log count at 23:43 found no packet-24/decoder matches. Oracle proxy logs had seven timeout and six exception matches; three `NativeIoException` entries showed “Connection reset by peer,” and the latest matching proxy event was at 18:05 IST. Luna Velocity logs had 31 timeout matches (30 `HttpTimeoutException` entries), latest at 18:42 IST; the tunnel journal had 26 “connection refused” matches, latest at 15:57 IST. None of these match categories appeared in the latest 30-minute samples. These older transient events remain under investigation; their absence in a short recent window does not prove the route/queue issues are fixed.
- Follow-up correlation at 23:47: all 26 tunnel “connection refused” entries fell in the same minute as the Paper startup on Dec 14 at 15:57 IST, consistent with a brief backend-not-ready window rather than a persistent tunnel failure. Luna logged two HTTP timeouts in the 18:42 IST minute; the coordinator logged 40 successful responses in that minute, but its access log omits source identity, so those responses cannot be tied to Luna's timed-out requests. The edge-side timeout cause remains unverified.

## Fresh Oracle/Luna route and runtime check — 2026-12-14 23:23–23:33 IST

- At 23:23, Paper, proxy, queue, and global-queue services were active with zero recorded systemd restarts. At 23:28, Luna's proxy and queue user services were active with zero restarts; its Oracle tunnel was active with 10 lifetime restarts, but no timeout or restart event appeared in its previous 30-minute journal window.
- At 23:33, Oracle-local Java status returned 0 online at both Velocity (maximum hidden) and Paper (0/20). The queue returned 0/100 at 23:31, with zero established Oracle proxy sessions. The global-queue journal recorded 268 successful HTTP responses and no other HTTP responses in the five minutes before 23:23. These are status/coordinator observations, not real-client queue admission or reconnect tests.
- Five Oracle-origin Java status exchanges to Luna at about 23:27 measured 478.6–491.8 ms (482.0 ms median). At 23:29, status requests through Luna's gameplay and queue forwarding paths reached Oracle Paper in about 498 ms and 490 ms. These are host-to-host status timings, not player ping. Luna's proxy currently forwards gameplay to the Oracle world, so it cannot remove the cross-region round trip or provide a U.S.-local world.
- Direct-client connectivity through the Luna edge was not tested. The host-side route checks do not establish the state of Oracle's cloud firewall/security list or prove that a player can complete a login; no firewall, route, or proxy setting was changed.
- In the 30 minutes before 23:31, Paper had no logged packet-24/decoder, timeout, watchdog, or slow-tick matches. Proxy logs had six disconnect records and no timeout, exception, packet-24, or connection-failure matches. Disconnect records alone do not establish a fault. A four-second process sample averaged about 3.8% CPU for Paper; no live TPS/MSPT query was available because RCON is disabled and the service has no console stdin.
- At 23:33, Oracle root had about 30 GiB free (85% used), host memory available was about 9.5 GiB, and swap was disabled. Luna's shared filesystem had about 108 GB available, but Btrfs quotas were disabled and no enforceable Fiesta-specific storage cap was verified. Keep offload and eviction disabled.
- Chunky guard state remained `target`, its admission-hold marker was present, `continue-on-restart` was false, and no active-task lock was held at 23:32. The guard timer is active; a direct `/chunky progress` query remains unavailable. No generation or eviction was started.
- The latest successful world backup remains the Dec 13 run, which published `snapshot-2026-12-13-1`; the four world repositories still listed that release at 23:33. The next scheduled run is Dec 20. No CRC or restore validation was performed, so publication does not establish archive integrity.
- No production setting, route, service, queue, world, backup, or player data was changed in this check.

## Follow-up service, storage, and PR check — 2026-12-14 22:42–22:43 IST

- The game, proxy, queue, and global-queue services were running with zero systemd restarts. The game service has been active since 15:57 IST; proxy and queue since Dec 13 at 06:20 IST; global queue since Dec 10 at 06:22 IST.
- Oracle root had about 30 GiB free (85% used); available memory was about 9.5 GiB and swap was disabled. No watchdog, slow-tick, exception, or error matches appeared in the checked Paper log window. TPS/MSPT and current player count were not queried.
- The Chunky guard timer was active and its short service run succeeded at 22:43:41. This does not show whether a Chunky task is running; no direct task query was available. The weekly world-backup timer was active, with its next run scheduled for Dec 20 at 04:00:47 IST.
- No WorldTier service was active and no WorldTier plugin JAR was found in the game plugin directory. Production eviction/offload remains disabled.
- FiestaTieredDaemon PR #3 is still a draft. Its new read-only Btrfs quota collector (`fb017d1`) passed both hosted checks at 18:20 IST, and the full local race-enabled Go suite plus `go vet` passed. It is prototype code, not installed or connected to eviction. Luna's earlier 18:12 check found quotas disabled and the Fiesta directory was not a Btrfs subvolume; the collector requires an isolated quota subvolume covering all Fiesta-managed files.
- FiestaWorldTier PR #4 remains a draft with six passing checks; FiestaWorldTierPaper PR #1 remains open with two passing checks. Neither is deployed. Real-client cold-load, Java/Bedrock queue/reconnect, and player latency checks remain outstanding.
- No server setting, service, route, queue, render, world, or player data was changed.

## Follow-up route and performance check — 2026-12-14 18:00–18:04 IST

- Five Oracle-origin Java status probes to the public hostname succeeded (2.4 ms median); five to Luna's direct edge also succeeded (507.1 ms median). RakNet status probes succeeded 5/5 to both: 2.0 ms median to the public hostname and 245.1 ms to the Luna edge. These measure Oracle-to-endpoint status round trips, not player latency or gameplay. The public hostname did not resolve to Luna's host.
- At 18:03, the public status response reported two online; Luna's direct edge reported zero. The maximum remains hidden. These are proxy status counts, not real-client validation.
- Proxy and queue logs from the previous two hours had no packet-24, decoder, connection-reset, timeout, retry, or coordinator-timeout matches. Paper's latest log had no watchdog, slow-tick, exception, or error matches in the previous ten minutes.
- Short process samples around 18:00–18:03 measured Paper at roughly 2.5 CPU cores. The BlueMap render thread was the busiest individual thread. TPS/MSPT could not be queried through a verified read-only console, so this does not establish a tick-rate problem or prove BlueMap is its cause.
- No route, queue, service, render, or world setting was changed. Production eviction/offload remains disabled.

## Follow-up live and CI check — 2026-12-14 17:42–17:45 IST

- Paper startup logs confirm Chunky 1.5.20 was loaded and enabled at 15:57–15:58 IST. The installed JAR SHA-256 is recorded in `PLUGINS.md`; its `ChunkProgress` and `TaskProcessLock` class files match the staged 1.5.20 CI artifact, although the complete JAR hashes differ. The later startup timestamp means the older 1.5.16 inventory entry was stale.
- The Chunky admission hold file is present, guard state is `target`, and the guard timer is active. No direct `/chunky progress` query was available, so this does not claim there are no active tasks. Production region eviction/offload remains disabled.
- A strict, read-only Luna check found Btrfs quotas disabled and the Fiesta directory is not a Btrfs subvolume. No enforceable per-Fiesta OS quota is in place; production offload stays disabled.
- FiestaWorldTierPaper PR #1 remains open. Its full disposable integration run passed on the prior code revision, including restored cold-chunk delivery to a loopback client and the shared Paper/Chunky task-admission test. A documentation-only follow-up triggered another CI run; that run also completed successfully at 17:58 IST. These CI runs are not evidence of real-player latency or live Luna behavior.
- FiestaTieredDaemon PR #3 remains an open draft; its full race-enabled Go suite, `go vet`, and both hosted checks passed after quota proof was bound to the requested subvolume path. FiestaWorldTier PR #4 remains an open draft with all six checks passing. Neither PR is deployed.

## Latest live check — 2026-12-14 15:34–16:28 IST

- Paper, Velocity, and both queue services were active with zero recorded systemd restarts. A host-origin Java status probe at 15:43 returned 0 online; the maximum is hidden. No real-client login, queue admission, reconnect, or player-latency test was performed.
- Three Oracle-origin Java status probes to Luna returned a 733 ms median round trip (718–801 ms). This is host-to-host status timing, not player latency. Luna-origin TCP probes back to Oracle timed out; UDP probes did not complete. The direct reverse route is not verified, and the U.S. proxy is not ready to serve as an Oracle backend path.
- At 15:51, a temporary loopback-only SSH forward from Oracle through Luna reached the local Paper status endpoint successfully. The listener was closed immediately after the probe. This proves a possible transport path, not improved latency; no persistent tunnel or player route was configured.
- Oracle root had about 31 GiB free. Luna's shared filesystem had about 100 GiB free, but no Fiesta-specific hard quota or protected reserve could be verified. Keep world offload and production eviction disabled.
- The weekly backup timer and Chunky guard timer were active; idle Chunky generation was inactive. The latest recorded backup succeeded on Dec 13 and published `snapshot-2026-12-13-1` to all four world repositories. The next run is scheduled for Dec 20. The ZIPs have not passed full CRC checks; publication is not an integrity check.
- At 15:50, all four public world repositories still had `snapshot-2026-12-13-1` as their latest release. Retained CRC evidence remains 2/8: snapshot-4 End and maintenance passed; snapshot-4 Overworld is unchecked, snapshot-4 Nether did not pass, and snapshot-5 has no CRC result.
- FiestaTieredDaemon PR #2 is open/draft with two passing checks. Its focused race suite passed locally on Dec 14. FiestaWorldTierPaper PR #1 is open with two passing checks; the local restore, region-lease, and Chunky guard fixtures passed. Neither PR is deployed, and production eviction/offload remain disabled.
- FiestaChunky PR #9 is merged. Its progress-window fix passed 56 common tests and built as 1.5.20. After Java, Bedrock, and local queue status all showed 0 online at 15:54, the candidate replaced the installed 1.5.16 JAR and Paper restarted. Startup logs confirmed 1.5.20 loaded without Chunky errors or generation starts. A post-restart check at 16:28 found Paper, Java, Bedrock, and queue responding with 0 online. This is status evidence, not a real-client gameplay test.
- The tagged Luna SFTP round-trip was not repeated because its test credentials were not present in the current environment. The latest retained synthetic run took about 124.6 seconds for a roughly 37 KB fixture; that is too slow for production cold-load acceptance. It does not establish a Fiesta-specific quota or crash durability.

## Earlier live operational check — 2026-12-14 00:30–00:47 IST

- Paper, Velocity, both queue services, and the Chunky guard timer were active. Paper had zero systemd restarts since its current start on Dec 13 at 09:09 IST. Idle Chunky generation was inactive; Paper reported no running Chunky tasks. Production world eviction and remote offload remain disabled.
- Paper reported 20 TPS across 5-second to 15-minute windows. Tick durations were 0.3/0.4/0.5/6.3 ms (min/median/95th/max) over 10 seconds and 0.3/0.4/0.5/9.6 ms over one minute. This short sample is not a load test.
- Oracle-origin Java and Bedrock protocol status probes succeeded. The public Java endpoint reached Velocity; local Paper gameplay and queue endpoints also answered. A Bedrock status display mismatch remains under investigation. These checks do not replace real-client login, queue-admission, reconnect, or latency tests.
- The weekly world-backup timer is active. The Dec 13 run completed successfully and published snapshots for all four world repositories; the next run is scheduled for Dec 20. Publication does not verify ZIP integrity or capture unsaved in-memory changes.
- Root storage was about 31 GiB free. The Luna filesystem had about 100 GiB free, but Btrfs quotas are disabled and no Fiesta-specific hard cap is enforced. Do not enable production offload until the shared-host quota/reserve is enforceable.
- All 31 Oracle Paper plugin JAR filenames and SHA-256 hashes matched this inventory table at 00:47 IST. Hashes verify files on disk, not that each plugin loaded or works in-game.


## Latest live operational check — 2026-12-12 02:05–02:24 IST

- At 02:13, the game, proxy, queue, and global-queue services were active with zero systemd restarts. Paper started at 21:43 IST on Dec 11; proxy and queue started on Dec 10. A localhost status handshake at 02:12 returned 1/20 on the proxy and main server and 0/100 on the queue. These are status counts, not real-client connection checks.
- A read-only `server.properties` check at 01:56 showed a 20-player limit, `online-mode=false`, and 32-block view and simulation distances. AuthMe is installed; real-client authentication was not tested.
- Paper reported 20 TPS at 02:05:55. At 02:06:07, average/minimum/maximum tick times were 22.2/18.7/34.0 ms over one minute (22.2/19.8/29.4 ms over five seconds). This short host sample is not a player-load benchmark or ping measurement.
- Oracle root had 1.2 GiB free and reported 100% use at 02:11. The weekly world-backup timer is active for Dec 13 at 04:02 IST, but the last run failed its 15 GiB free-space preflight on Dec 6. No backup was started in this check.
- The Chunky guard timer is active and its state remains `target`; `/chunky progress` reported no running tasks at 02:12:08. The WorldTier service is not installed. Production world eviction and offload remain disabled.
- At 02:12, all four public world repositories still had `snapshot-2026-12-04-11` as their latest release. No CRC check was run; HTTP availability does not verify ZIP integrity. The archives may not contain later saved world changes.
- WorldTier PR #4 remains open and draft at `e86f0f5`; all six checks pass. FiestaChunky PR #9 remains open with its build passing; its source base is `compat/1.5.14`, while the live server has Chunky 1.5.16, and the candidate is not installed. WorldTierPaper PR #1 remains open with its marker and Paper integration checks passing. None is merged or deployed.
- At 02:21, a strict host-key-pinned, read-only Luna check found 24 GiB free on its shared 450 GiB filesystem (95% used). The quota tool is absent and a privileged Btrfs qgroup query was unavailable, so no hard Fiesta-specific cap is verified. No Fiesta files were staged or transferred.
- At 02:23–02:24, three Oracle-to-Luna TCP connect handshakes took a median 249.6 ms (226.3–260.6 ms). Three Bedrock RakNet status probes received responses at a 243.1 ms median (242.0–255.4 ms). A complete Java status exchange returned 0/20 and took 472.4 ms median elapsed time, including connection and protocol exchange. These are host-to-host measurements, not player latency or gameplay tests. Real-client login, queue transfer, reconnect, and supported Bedrock gameplay checks remain open.

## Latest live and route check — 2026-12-11 22:30–22:53 IST

- At 22:46, the game, proxy, queue, and global-queue services were active with `NRestarts=0`. Paper started at 21:43 IST for the plugin update; proxy and queue started on Dec 10. The cap remains 20, view and simulation distance remain 32, `online-mode=false`, `allow-flight=false`, and RCON is disabled. AuthMe is installed; real-client authentication was not tested.
- At 22:46, an Oracle-local status handshake returned 3/20 on the proxy and main server, and 0/100 on the local queue. The round trips were 4.1 ms, 1.7 ms, and 1.7 ms. These are local status timings, not player latency or gameplay tests.
- At 22:37:51 IST, Oracle's proxy and main server each reported 2/20, and the local queue reported 0/100. Five status probes to the public Java endpoint at 22:31:55–22:31:58 returned 2/20 with a median 1.8 ms round trip (1.5–4.8 ms). Five Oracle-to-Luna Java probes returned 0/20 with a median 483.4 ms round trip (464.9–488.4 ms). These are host-origin status timings, not player latency or gameplay tests.
- Five Bedrock status probes at 22:34:45 returned 2/20 with a median 0.8 ms round trip (0.6–1.4 ms) from Oracle. The public hostname resolves to Oracle; `us.fiesta.debarkak.xyz` did not resolve at 22:20. Real-client Java/Bedrock login, queue transfer, reconnect, and latency tests remain open.
- A Spark sample at 22:35:10–22:35:12 reported 20 TPS across 5-second, 10-second, 1-minute, 5-minute, and 15-minute windows. Tick durations (min/median/95th/max ms) were 19.6/21.7/24.8/32.8 over 10 seconds and 19.1/21.7/25.0/86.1 over one minute. CPU usage was 15/16/17% system-wide and 13/14/15% for Paper over 10 seconds, 1 minute, and 15 minutes. This is a short host sample, not a player-load benchmark.
- Paper's current `latest.log` had no packet-ID-24, decoder, reset, or timeout matches since startup. The proxy journal had no timeout, reset, or decoder matches in the previous hour. This quiet sample does not prove the earlier client issue is resolved.
- At 22:46, Oracle had about 1.4 GiB available (100% used), below the backup service's 15 GiB reserve. The weekly timer is active for Dec 13; the Dec 6 run stopped safely at preflight. Do not bypass the reserve or start a large backup, CRC scan, generation job, or staging transfer.
- At 22:53, all four public world repositories still list `snapshot-2026-12-04-11` as the latest release. The older `world-b4-2026-12-03` repository is public but has no release. No newer full CRC results were found; retained evidence remains 2 of 8 checks passed. Do not treat download availability as ZIP integrity.
- A pinned read-only check at 22:37 found Luna's shared filesystem about 95% used with limited free space. The `quota` and `repquota` tools are unavailable, so a Fiesta-specific hard cap and protected reserve are not verified. No Fiesta data was staged or offloaded.
- At 22:48, the Chunky guard timer was active and its state file remained `target`. The latest direct `chunky progress` response, at 22:35, reported no running task. The WorldTier service is inactive and no WorldTier plugin JAR is installed; production eviction and offload remain disabled.
- FiestaWorldTierPaper PR #1 remains open with its marker-fixture and Paper-integration checks passing; it is not merged or deployed. FiestaChunky PR #9 remains open with its build passing and a duplicate workflow skipped; it is not installed. Source/CI checks do not verify runtime behavior or player experience.

## Prior read-only refresh — 2026-12-11 15:59–16:24 IST

- At 16:16 IST, the game, proxy, queue, and global-queue services were active with zero recorded systemd restarts. A Java status probe at 16:02 returned 0/20 from Oracle; this is a host-origin status result, not a current player count, real-client login, or latency measurement.
- Oracle storage remained below the backup job's 15 GiB free-space reserve at 16:16. The weekly backup timer is active for Dec 13; the last recorded run safely stopped at preflight on Dec 6. No backup or large generation job was started during this refresh.
- Luna's shared filesystem was checked at 16:17 IST. The `quota` utility is absent, so a Fiesta-specific storage limit and safe reserved capacity could not be verified. No files were staged or transferred, and world offload remains disabled.
- At 15:59 IST, the Chunky guard timer was active, its admission hold remained present, and the WorldTier scheduler/access-tracking settings were unset. Production world eviction and offload remain disabled; Chunky task progress was not verified in this check.
- FiestaChunky PR #8 and WorldTier CLI PRs #2 and #3 merged into their source branches at about 16:22 IST. Their passing CI and local fixture results cover source code only: no plugin JAR was installed, no service was restarted, and production eviction remains disabled. WorldTier Paper PR #1 is still open and undeployed.
- A current GitHub release-list request failed with HTTP 502. The latest retained successful archive listing check is from Dec 8 and reported `snapshot-2026-12-04-11` in all four repositories; current release state is unverified. No full ZIP CRC check or restore validation was run.
- Real-client Java or Bedrock login, queue admission/reconnect, player latency, and cold-world restore were not tested. RCON remains disabled, so there is no fresh TPS/MSPT sample.

## Latest read-only recheck — 2026-12-11 00:04–00:10 IST

- At 23:54 IST on Dec 10, the game, proxy, queue, and global-queue services were active with zero recorded systemd restarts. A Java status request through the local public listener returned 0/20; this is an Oracle-local status probe, not a real-client login or player-latency measurement. The game service was still active with zero recorded restarts at 00:04 IST.
- The Oracle game-server inventory was rehashed at 00:10 IST: 31 root-level plugin JARs and 13 PlaceholderAPI expansions match `PLUGINS.md`. This includes Chunky 1.5.14, SkinsRestorer 15.12.7, and SpearAttributeSwapFixer 2.3.1. Hash matches verify files on disk, not plugin health.
- Fiesta's Chunky guard timer succeeded at 00:07 IST. Its task lock was free and no generation task was running. The guard remains in target state; no generation was started. Chunky 1.5.14 is deployed. Its lifecycle/admission changes are merged, while Paper world-tier restore PR #1 remains open with CI passing; it is not deployed and production eviction/offload remains disabled.
- Luna's shared-storage check could not verify an enforceable per-Fiesta quota, so offload remains disabled. No newer public world snapshot has been published: all four repositories still have `snapshot-2026-12-04-11` as their latest release. No CRC verification was run.
- No external real-client Java or Bedrock login, queue transfer, player-latency check, or cold-world restore test was performed. The local status probe must not be used as evidence for those checks.

## Latest Oracle and Luna check — 2026-12-10 17:39–17:50 IST

- At 17:39, Oracle game, proxy, queue, and global-queue services were active with zero systemd restarts. The game process had started Dec 9 at 06:57 IST; the proxy and queues had started Dec 10 around 06:22–06:23 IST. The player limit remains 20, offline-account support remains enabled, and view/simulation distances remain 32/32.
- Between 17:40 and 17:43, five Oracle-origin Java status probes to both loopback and the public hostname reported 4/20. Java status round trips were 0.8–2.6 ms to loopback and 3.3–9.4 ms through the public hostname. Three Bedrock RakNet status pings returned 4/20, protocol 26.60, in 0.6–1.9 ms locally and 1.2–2.9 ms through the public hostname. These are Oracle-host status checks, not player latency or real-client joins.
- At 17:49, Luna's Velocity, queue, and Oracle-tunnel user services were active. Velocity and queue had zero recorded restarts; the tunnel had one. Three Oracle-origin status probes to Luna returned 0/20: Java 482–520 ms and Bedrock protocol 26.60 at 246–265 ms. These measure the Oracle-to-Luna network path, not player gameplay latency.
- DNS checked around 17:46 showed the public hostname resolving to Oracle's egress address; the US alias had no A record and no Minecraft SRV record was present. The public hostname therefore does not provide automatic geographic routing to Luna.
- At 17:49, Luna's shared Btrfs filesystem had about 24 GiB free and the Fiesta home directory used about 57 GiB. No enforceable Fiesta-specific quota was verified: quota tools were absent and the non-root qgroup query was denied. Keep world offload disabled until a hard quota and shared-host reserve are in place.
- At 17:46, Oracle world folders totalled 81,563,067,040 bytes, above the configured 80,000,000,000-byte Chunky target. The guard state was `target`, its five-second timer was active, and the Chunky task lock was not held during the check. Oracle root had 4,776,501,248 bytes free (about 4.45 GiB), below the backup job's 15 GiB reserve.
- The weekly world-backup timer is active for Dec 13. The Dec 6 run safely stopped before staging because it could not preserve the 15 GiB reserve. Do not bypass that reserve or start a large backup/generation job while disk space is this low.
- All four public world repositories still mark `snapshot-2026-12-04-11` as Latest (checked at 17:53). No full ZIP CRC checks were run in this check; release availability does not prove archive integrity.
- The WorldTier remote-recovery fix is merged, but the Paper restore integration PR #1 and Chunky lifecycle/admission PR #6 remain open. Their latest GitHub checks passed (the Chunky PR also has one skipped redundant check), but neither change is deployed. No WorldTier plugin is present in the live Paper plugin directory, and production eviction/offload remains disabled.
- No real-client login, queue transfer, reconnect, gameplay-latency, or cold-world restore check was performed.

## Latest Oracle check — 2026-12-09 07:33–07:43 IST

- At 07:43, the game, proxy, queue, and global-queue services were active with zero systemd restarts. The Chunky guard and weekly backup timers were active; no WorldTier service is installed, so production eviction remains disabled. Paper reported 1/20 through the public Java endpoint.
- Three Oracle-origin Java status checks returned 1/20 in 2.9–5.3 ms. Three Bedrock RakNet status pings returned 1/20 in 2.1–2.6 ms. These are host-side status probes, not player ping, login, queue admission, or gameplay tests.
- DNS checked at 07:33 showed the public hostname resolving to Oracle; the US alias had no A/AAAA result and the Minecraft SRV query was empty. Public joins therefore still enter through Oracle. No DNS or firewall change was made.
- Main settings checked at 07:33 remain a 20-player limit, offline-account support, and 32-chunk view and simulation distances. No setting changed.
- At 07:43, Oracle root had 6,437,896,192 bytes free (about 6.0 GiB), below the backup job's 15 GiB reserve. The Dec 6 scheduled backup safely stopped before staging because it could not preserve that reserve. The next timer is scheduled for Dec 13 at 04:02 IST. Do not bypass the reserve or start large storage jobs.
- Paper safety PR #1 now pins its combined integration job to FiestaChunky PR #3's current-master race-fix commit. The marker fixtures passed; the patched-Paper/Chunky integration job was still running at 07:43. Both changes remain in open PRs and are not deployed. No production generation or world eviction was enabled.
- No real-client Java/Bedrock login, queue transfer, reconnect, gameplay latency, cold-world restore, or Luna quota test was performed in this check.

## Latest Oracle and Luna check — 2026-12-09 05:38–05:44 IST

- At 05:44, the game, proxy, queue, global-queue, Chunky guard timer, and world-backup timer were active. The four Oracle services reported zero systemd restarts; the game process started at 05:14:33. Luna's proxy, queue, and Oracle tunnel user services were active with zero recorded restarts. Main settings remain a 20-player cap and 32-chunk view and simulation distances.
- At 05:39, Paper reported 20.0 TPS across its 1-, 5-, and 15-minute windows. A `spark tps` sample at 05:40 showed tick durations (min/median/95th percentile/max) of 0.2/0.3/0.3/8.4 ms over 10 seconds and 0.2/0.3/0.3/8.7 ms over one minute. CPU use was 2/2/3% system-wide and 1/1/1% for Paper. The local proxy status probe returned 0/20 at 05:43. This is an idle snapshot, not a load test or real-player latency measurement.
- Five Oracle-origin Java status handshakes to Contabo USA Server by Luna at 05:43 returned 0/20, with a 260.8 ms median (252.7–292.4 ms). The public hostname status probe returned 0/20 in 0.9 ms from Oracle. These host-origin status checks do not verify real-client login, queue transfer, gameplay, or player ping.
- `/chunky progress` returned `No tasks running` at 05:40. `continue-on-restart` remains `false`; no generation was started. The guard timer is active and its idle command is still adding repeated `No tasks to pause` lines to the game log. FiestaChunky PR #4 contains a quiet-idle response change and has a passing build, but it is not deployed.
- Oracle root had 6,502,776,832 bytes free (about 6.1 GiB; 97% used), below the backup job's 15 GiB reserve. The backup timer remains active; the last run safely stopped at preflight. Do not bypass the reserve or run large storage jobs.
- Luna's shared filesystem had 26,132,361,216 bytes free (about 24.3 GiB; 95% used). The `quota` utility is unavailable, so an enforceable Fiesta-specific quota is still unverified. WorldTier eviction/offload remains disabled: no WorldTier plugin JAR or service is installed. Do not stage or offload world data to Luna until its shared-storage cap and safe reserve are verified.
- The WorldTier Paper marker fixture passed locally at 05:37. Its open PR checks passed, but that is not a production deployment or proof of full-disk, real-player cold-load, and Luna outage safety. Real-client Java/Bedrock, queue/reconnect, and gameplay checks remain open.

## Oracle game-server restart check — 2026-12-09 05:14–05:18 IST

- Only the game service restarted, at 05:14 IST, to load Chunky 1.5.9. The production log confirms that Chunky loaded and enabled, and Paper reached `Done` at 05:15:18. The proxy and both queue services stayed active with zero recorded systemd restarts.
- The console reported `No tasks running` at 05:15:19 and again at 05:15:29. Chunky's `continue-on-restart` remains `false`; no generation was started. TPS was 19.6 for the 1-, 5-, and 15-minute windows at 05:16, during the first minutes after startup. No MSPT sample was recorded.
- A local Java status probe through the proxy reported 0/20 at 05:16. This is a host-origin status count, not a real-client login or gameplay check. Main-server settings remain at 20 player slots and 32-chunk view/simulation distances.
- Oracle root had 6,534,004,736 bytes free (about 6.1 GiB; 97% used) at 05:18, below the backup job's 15 GiB reserve. The Dec 6 backup attempt safely stopped at preflight. Do not bypass the reserve or run large storage jobs.
- WorldTier eviction/offload remains disabled: no WorldTier plugin JAR or service is installed. FiestaWorldTier PR #1 is merged and its Python/OpenSSH CI passed, but this is repository/test evidence, not a deployed eviction system. The Paper integration PR remains open. Do not enable offload while Luna's enforceable Fiesta-specific quota and reserve are unverified.
- The latest retained route measurements remain the 01:12 Oracle-to-Luna host status probes. Real-client Java/Bedrock login, queue transfer, reconnect, gameplay, and player-latency checks were not performed in this update.

## Earlier Oracle and route sample — 2026-12-09 01:05–01:12 IST

- The game, proxy, queue, and global-queue services were active with zero recorded systemd restarts. The Chunky guard timer was active; its state was `target`. The three world folders occupied about 81.3 GB, above the 80 GB generation target. Recent guard commands found no Chunky task to pause. No generation was started.
- A brief Paper console sample at 01:07 reported TPS of 20.0/19.8/19.9 for the 1-, 5-, and 15-minute windows. Tick times at 01:07 averaged 25.1 ms over one minute, with a 20.7 ms minimum and 75.4 ms maximum. This is a short sample, not a load test.
- Oracle root had 6,683,324,416 bytes free (about 6.2 GiB; 97% used) at 01:11. The weekly backup timer was active, but the last run safely stopped at preflight on Dec 6 because it could not preserve the configured 15 GiB free-space reserve. Do not bypass that check or start large storage jobs while below the reserve.
- At 01:11, one Java status probe and one Bedrock RakNet status probe through the public entry each returned 1/20. Five Oracle-origin probes to Contabo USA Server by Luna at 01:12 succeeded on each transport: Java median 509.1 ms (480.2–529.4 ms), Bedrock median 245.5 ms (243.5–319.8 ms). These are host-to-host status round trips, not player ping, login, queue admission, or gameplay measurements.
- Production world eviction remains disabled: no WorldTier service unit or plugin JAR is installed. The test fixes remain in open pull requests and are not deployed.

## Latest Oracle and route check — 2026-12-09 00:01–00:05 IST

- The game, proxy, queue, and global-queue services were active with zero recorded restarts. Main Java settings remain a 20-player cap and 32-chunk view and simulation distances.
- Oracle root had 6,794,219,520 bytes free (about 6.3 GiB; 97% used). Available host memory was about 8.7 GiB. No fresh TPS/MSPT sample was taken; the 20.0 TPS reading below is from 21:56 IST on Dec 8.
- The world-backup timer was active for Dec 13 at 04:00:56 IST. The Dec 6 run safely stopped at preflight because Oracle could not keep the configured 15 GiB reserve plus staging space. Do not bypass that check.
- The Chunky guard timer was active with its target state. Recent server logs repeatedly reported no Chunky task to pause. The WorldTier service unit is absent and no WorldTier plugin JAR is installed, so production eviction remains disabled.
- Five Java status probes per endpoint succeeded for the public entry (1/20, median 1.6 ms), local proxy (1/20, median 0.6 ms), main backend (1/20, median 1.4 ms), and Luna proxy (0/20, median 510.4 ms). The public DNS result matched Oracle's observed egress, not Luna. One initial 422.6 ms public sample was not reproduced by the five follow-up checks. These are host-origin status measurements, not player latency or gameplay tests.
- Three Bedrock RakNet status probes each succeeded at the public entry (1/20, median 1.2 ms) and Luna edge (0/20, median 247.8 ms). These do not verify a real Bedrock login, queue transfer, or gameplay session.
- Luna's Geyser config check at 00:34 IST recorded `transport: both`, signaling/RakNet on port 19132, and WebRTC on UDP 19133. A separate config check at 21:15 IST on Dec 8 recorded `stun-discovery: false`; with that setting, an idle UDP 19133 socket is not expected. Its absence is not evidence of a bind failure. A real Bedrock NetherNet session is still unverified. Geyser's [port-forwarding guide](https://geysermc.org/wiki/geyser/port-forwarding/) says the WebRTC port needs UDP forwarding when using both transports.

## Latest Luna service and listener check — 2026-12-09 00:34 IST

- Strict-host-key SSH confirmed the pinned host. The Velocity edge, queue backend, and Oracle tunnel user services were active with zero recorded restarts.
- Geyser was configured for `transport: both`, TCP signaling and RakNet on port 19132, and WebRTC on UDP 19133. The 00:34 socket check found TCP and UDP 19132 listeners. A Dec 8 config check recorded `stun-discovery: false`, so no idle UDP 19133 listener is expected; the earlier observation does not establish a fault. Real Bedrock connectivity remains unverified. Geyser's [port-forwarding guide](https://geysermc.org/wiki/geyser/port-forwarding/) requires UDP forwarding for `webrtc-port` when both transports are enabled.
- Luna is shared, and the read-only checks did not establish an enforceable Fiesta-specific storage cap or enough reserved capacity for world offload. Keep world offload and large staging disabled until a hard cap and safe reserve are verified.
- On Dec 8 at 23:56 IST, the 7 Luna proxy and 7 Luna queue plugin JAR hashes matched [the inventory](PLUGINS.md). A JAR hash confirms the file on disk, not a successful player connection.

## Earlier Oracle check — 2026-12-08 21:46 IST

This was a read-only check from Oracle. It does not include a fresh Luna probe or a real-client gameplay test.

- Game, proxy, queue, and global-queue services were active with zero recorded systemd restarts. The WorldTier service unit was inactive. Production eviction was previously confirmed disabled and was not changed.
- Local Java status responses showed 1/20 at the proxy, 1/20 at the main backend, and 0/100 at the queue. These host-origin status responses do not verify player authentication, queue transfer, commands, gameplay, or player latency.
- Oracle root had 6,965,833,728 bytes free (about 6.5 GiB; 97% used). Host memory available was about 5.8 GiB. No current TPS/MSPT sample was taken.
- The Chunky guard timer was active and its latest one-shot succeeded. No Chunky generation was started during this check. The world-backup timer remained active for Dec 13; the last backup attempt safely stopped at preflight on Dec 6 because it could not preserve the configured 15 GiB free-space reserve. Do not bypass that check.
- The last Luna storage check, at 20:10 IST, found about 27.1 GiB free and no enforceable Fiesta-specific quota. Treat that as historical. No new Oracle-to-Luna latency or real-client Bedrock check was made in this refresh, so older route measurements below are not current measurements.

### Queue message correction — 2026-12-08 21:54 IST

- The waiting-room tips incorrectly said the main server was offline for a November world restore. With the queue empty, I replaced those four stale messages with neutral lobby, capacity, login, and separate-inventory tips, then restarted only the queue service. FiestaQueueHold enabled successfully; YAML validation passed and the rest of the queue configuration was left unchanged.
- At 21:54, local Java status responses showed proxy 1/20, main 1/20, and queue 0/100. All four Oracle services were active; the main server and proxy were not restarted. These are host-origin status responses, not real-client transfer or command tests.

### TPS sample — 2026-12-08 21:56 IST

- Paper console reported 20.0 TPS for the 1-, 5-, and 15-minute windows. This is a brief server sample, not a load test. No MSPT value or real-player latency sample was captured.

## Earlier Oracle/Luna snapshot — 2026-12-08 18:30–18:33 IST

- Oracle's game, proxy, queue, and global-queue services were active with zero recorded systemd restarts. The Chunky guard timer was active; the WorldTier service unit was absent. No Chunky task was reported, and production world eviction remains disabled.
- Main Java settings remain 20 player slots with 32-chunk view and simulation distances. `fiesta.debarkak.xyz` resolves to Oracle. Velocity's configured initial server try order is the local queue, then the local game backend.
- Five Oracle-origin Java status checks returned 0/20 from the local proxy and public hostname; the local queue backend returned 0/100. Median round trips were 0.7 ms locally and 1.6 ms through the public hostname. Five checks to Luna's separate Java proxy returned 0/20 with a 703.3 ms median round trip from Oracle.
- Five Bedrock RakNet status pings succeeded at both endpoints: 0/20 at each, with 0.3 ms median to Oracle and 344.8 ms to Luna. These Java and Bedrock probes confirm endpoint status only; they do not confirm a real client can authenticate, enter the queue, reconnect, or play, and their timings are not player ping.
- Oracle root had 7.2 GB free (97% used), below the backup job's 15 GiB reserve. Host memory available was about 6.2 GiB; the game cgroup used about 15.3 GB, swap use was about 6.7 GiB, and OOM counters were zero. The latest direct TPS/MSPT sample remains from 17:43/18:01 IST, not this check.
- The Oracle backup timer was active for Dec 13 at 04:01 IST. Its last run safely stopped at preflight on Dec 6 because it could not preserve the configured free-space reserve. Do not bypass that check.
- Luna's proxy, queue, and Oracle-tunnel user services were active with zero recorded restarts. Its shared filesystem had about 27.2 GiB free (94% used); no enforceable Fiesta-specific quota was verified. This is below the planned 80–100 GB shared-storage allowance, so keep remote staging and world offload disabled.
- A world-size refresh at 18:22 IST reported about 81.3 GB across the three main world folders. Do not start large Chunky generation while Oracle is below its reserve.

## Earlier snapshot — 2026-12-08 00:21–00:25 IST

### Services and routing

- At 00:21 IST, Oracle's game, proxy, queue, and global-queue systemd services were active with zero recorded systemd restarts. The game service had been active since Dec 5 at 13:34 IST; proxy and queue since Dec 4 at 06:25 IST; global queue since Dec 4 at 06:24 IST. The WorldTier systemd unit is not installed. Production world eviction and remote offload remain disabled.
- The Chunky guard timer was enabled and waiting at 00:21 IST. A live console query at 00:23 IST reported no Chunky tasks running.
- A local Oracle proxy status exchange at 00:21 IST returned 4/20 players. This is a point-in-time status count, not a real-client gameplay or latency test.
- At 00:23 IST, `/tps` returned 20.0/19.6/19.2 for 1/5/15 minutes. Paper tick-time averages were 46.2 ms over 5 seconds, 48.6 ms over 10 seconds, and 47.0 ms over one minute; the one-minute maximum was 111.1 ms. A short host sample showed 6.5 GiB available memory and about 66–70% CPU idle; swap usage was about 6.5 GiB, with no ongoing swap-in/out in the later samples. These are brief measurements, not a load benchmark or a cause diagnosis.
- At 00:25 IST, the public hostname resolved to Oracle's observed outbound address. Java status exchanges from Oracle returned 4/20 in 2.4 ms through the public hostname and 0/20 in about 488–496 ms through Luna's edge. This confirms the public hostname is not using Luna; these are host-origin status probes, not player ping or gameplay tests. Real-client login, authentication, queue admission, reconnect, and gameplay latency remain unverified.
- At 00:21 IST, Luna's proxy, queue, and Oracle-tunnel user-systemd services were active with zero recorded restarts. They had been active since Dec 7 at 04:37 IST. The shared filesystem had 29,305,794,560 bytes free (about 27.3 GiB; 94% used). No enforceable Fiesta-specific quota was verified; do not stage or offload world data there.
- Luna's live sockets included TCP 25565 and 19132, and UDP 19132. UDP 19133 was not listening. The prior Geyser config and startup log reported NetherNet on 19133, so the listener remains unverified and Luna is not a validated Bedrock entry point. See [Geyser's port-forwarding guide](https://geysermc.org/wiki/geyser/port-forwarding/).
- The game world remains on Oracle in India. A US proxy cannot remove the long-distance round trip to the world. Real-client Java/Bedrock login and player-latency checks remain open; host-origin status checks only establish endpoint response.

### Storage and backups

- At 00:21 IST, Oracle root had 8,678,010,880 bytes free (about 8.1 GiB; 96% used), below the backup job's configured reserve. The weekly timer was enabled and waiting for Dec 13 at 04:01:57 IST.
- The Dec 6 backup attempt ended at 04:19 IST with a safe skip because it could not preserve the configured 15 GiB free-space reserve. No backup was created by that run. Do not lower the reserve or start a large capture while storage remains below preflight.
- Do not delete world archives or worktree data to make room without verifying recovery copies and preserving outstanding changes.

## World archives

- A GitHub API check on Dec 8 confirmed that `snapshot-2026-12-04-11` remains the latest public release in the Overworld, Nether, End, and maintenance archive repositories. This is release availability, not proof that the ZIP contents are intact.
- Retained full-CRC evidence remains two passes out of eight checks: snapshot-4 End and maintenance. Snapshot-5 ZIPs have not passed full CRC checks. No CRC scan or restore validation was run for this snapshot.
- [Overworld archive](https://github.com/open-fiestasmp/world)
- [Nether archive](https://github.com/open-fiestasmp/world-nether)
- [End archive](https://github.com/open-fiestasmp/world-the-end)
- [Maintenance archive](https://github.com/open-fiestasmp/world-maintaince)
- [Dated pre-restore world snapshot](https://github.com/open-fiestasmp/world-b4-2026-12-03)

## Plugin inventory and economy

- [PLUGINS.md](PLUGINS.md) records the public plugin inventory. Its latest file-hash checks ran on Dec 8 from 04:26 to 04:37 IST; they verify files on disk, not that every plugin loaded or works in-game.
- On Dec 7, the production log recorded FiestaPhysicalMarket 0.2.0 with a 1% bank fee every 30 Minecraft days and 34 buy-only shop entries. Nine local core test suites passed, but no live bank deposit, withdrawal, purchase, or auction transaction was verified. Treat the economy as configured, not fully validated.
- Community feedback captured on Dec 5 reported a five-chunk claim cap, trouble joining another claim list, and asked for Blaze Rods and Wind Charges. The saved older claim config had a limit of 5; a Dec 8 read-only check found the current limit at 64. The separate trusted-membership limit remains 1, but the reported join problem was not reproduced. A Dec 8 DeluxeMenus check found entries for both requested shop items; the physical-market catalog did not list them. No in-game purchase was verified.

## Public references and privacy

This repository omits host addresses, credentials, private configuration, live databases, and player data. Examples are templates; review them for your own server before use. Third-party plugins remain subject to their publishers' licenses and redistribution terms.

## Luna Geyser update — 2026-12-15 01:54 IST

- Luna's Geyser-Velocity was upgraded from `2.12.1-b1284` to the official `2.12.2-b1335` build. The downloaded JAR's SHA-256 matched Geyser's publisher metadata. A verified copy of the old JAR was retained, and the live config matched its pre-upgrade backup and was left unchanged.
- Only Luna's Velocity service was restarted. It came back active and logged Geyser 2.12.2 starting on UDP 19132. Java and RakNet status probes succeeded and showed zero players after the restart. No real Bedrock login was performed.
- The public hostname still routes to Oracle, where Geyser remains on `2.12.1-b1284`. The public status showed one player at 01:58 IST, so Oracle was not restarted. Updating Luna did not change the public-facing Geyser version.

## Oracle Geyser update — 2026-12-15 07:37 IST

- Oracle Main Server India’s proxy Geyser-Velocity was upgraded from `2.12.1-b1284` to official build `2.12.2-b1336`; the artifact hash matched GeyserMC publisher metadata. The existing `transport: both` configuration was preserved, and Floodgate was not changed.
- Only the proxy service was restarted. It returned active, loaded Geyser 2.12.2, and has zero recorded systemd restarts. Local Java and hostname Bedrock status probes showed zero players; the Bedrock hostname ping advertises 26.70 / protocol 2259. A third-party Java status monitor also reported zero players.
- These were status checks only. No real Java or Bedrock client login, gameplay, queue admission, or latency test was performed. A Java status connection from the same host to the public hostname failed, so external Java reachability still needs confirmation from a separate network.
