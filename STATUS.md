# FiestaSMP status

## Runtime and connection checks — 2026-12-23 15:04 IST

- Game, proxy and queue services were active. The game limit is 20, the
  waiting-server limit is 100, and the public listing hides the maximum.
- Fresh Java protocol-client checks completed registration, queue transfer
  and reconnect through both entry points. These checks used automated clients
  and do not measure the experience of players on other networks.
- The hosted Java and Bedrock UDP status probes passed. Bedrock TCP signaling
  timed out externally despite a local listener. Cloud ingress could not be
  inspected with the instance's current permissions. Real Bedrock gameplay
  and latency remain unverified.
- Production world offload and eviction remain disabled. Chunk generation
  is held by the storage guard. The daemon and Paper safety candidates
  passed local race, vet and marker checks. Review and a monitored rollout
  remain outstanding.
- The [plugin inventory](PLUGINS.md) reflects the installed files at this
  check. The old spawn guard and plant leaderboard JARs are absent.

## Runtime and recovery checkpoint — 2026-12-22 17:48 IST

- The operations backup published and verified at 17:29. An isolated
  six-file restore passed at 17:47. This is a sample restore.
- The incremental world backup captured a save barrier and confirmed
  automatic saving enabled at 17:31. Transfer was still running at 17:47.
  The previous published snapshot remains available until publication
  completes and is verified.
- CoreProtect history is still importing into the remote database.
  The production plugin remains disabled pending the verified import,
  logical backup, full isolated restore and a quiet activation window.
  The isolated plugin and rollback fixtures passed. Some damaged source
  records were excluded from the import and the original archive is retained.
- At 17:47, the game reported 20 TPS and a one-minute 95th-percentile tick
  duration of 28.8 ms. Local status returned two players at that instant.
  This sample does not establish player latency or performance under load.
- Production world offload and eviction remain disabled, and Chunky
  generation remains held. Guarded candidate tests passed. Review and a
  monitored rollout remain outstanding.

## Recovery and backup checkpoint — 2026-12-22 16:49 IST

- The private operations backup completed at 16:41. An isolated restore of
  six sampled files passed at 16:48. This does not establish a full-world
  restore.
- The CoreProtect history import is running on the backup host. At 16:48,
  the final large table had passed 96 million imported rows. Each batch is
  checked before its progress is committed. The original archive is retained
  for recovery because some source records were damaged.
- The production plugin remains disabled. Activation requires the complete
  import, a verified logical backup and isolated restore, and a quiet game
  window. The guarded activation and rollback fixtures passed. A modified
  plugin file was rejected.
- Production world offload and eviction remain disabled. The guarded world
  migration still needs review and a monitored rollout. Chunk generation
  remains held.


## Service and route recheck — 2026-12-22 16:03–16:07 IST

- The game, proxy and both queue services were active. Their recorded
  restart counters were 2, 0, 1 and 0. Paper reported 20 TPS over 1, 5
  and 15 minutes, with 0.4 ms average tick time over one minute. The
  local and proxy status counts were zero during the check.
- The [hosted route rerun](https://github.com/open-fiestasmp/FiestaServerKit/actions/runs/50888630218)
  finished at 15:55 IST. Java and Bedrock RakNet status each passed 3/3.
  Bedrock TCP signaling timed out 3/3. Local listeners respond and the
  host firewall permits the ports. The effective cloud ingress rules
  remain unverified.
- A Luna-host probe also timed out on the public TCP routes. Its UDP
  attempt was denied locally, so it cannot verify public UDP reachability.
  These are host-to-host checks. Authenticated Bedrock play and player
  latency still need a real client on another network.
- Production world offload and eviction remain disabled. Chunk generation
  remains held. The guarded candidates still require review and a monitored
  rollout.

## Snapshot and route checks — 2026-12-22 01:38 IST

- All four source ZIPs for `snapshot-2026-12-21-1` passed full streamed CRC
  and tagged Git blob checks. The Overworld finished at 00:47. An isolated
  Paper server started and stopped with the complete maintenance snapshot
  after restoring its companion datapack from the matching Overworld. One
  saved chunk in each survival dimension also loaded with its expected block.
  A full survival-world restore remains unverified.
- The [external route check](https://github.com/open-fiestasmp/FiestaServerKit/actions/runs/50887124447)
  ran twice, with the second attempt finishing at 01:37. Both runs passed
  Java status and Bedrock RakNet status 3/3. Bedrock TCP signaling timed out
  3/3 on each run. The unit tests passed, and the external check failed.
  A short host capture saw the UDP probes and no matching signaling TCP
  attempts during the second run. The local signaling listener responds.
- Check the cloud ingress rules attached to the public instance, including
  TCP 19132. The instance identity could not read those rules, so the exact
  cloud-side cause remains unconfirmed. WebRTC and authenticated Bedrock
  gameplay still need a client on another network.
- The game, proxy and both queue services were active at 01:33, with restart
  counters of 2, 0, 1 and 0 respectively. Production world offload and eviction
  remain disabled. The isolated guarded transfer tests passed, and a reviewed
  stopped-writer migration and monitored pilot remain outstanding.

## Snapshot integrity and maintenance restore — 2026-12-22 00:57 IST

- All four ZIPs for `snapshot-2026-12-21-1` passed full streaming CRC and
  Git-blob verification. End, Nether and maintenance passed on December 21.
  Overworld passed at 00:47 IST on December 22.
- The complete maintenance snapshot started and stopped cleanly in an isolated
  Paper 1.21.11 server at 00:57 IST. Its level metadata referenced a datapack
  included in the matching Overworld snapshot. Restoring that pack alongside
  the maintenance files removed the missing-pack warning. The original level
  metadata was retained.
- The maintenance check did not test every chunk in play. A full isolated
  restore of the main world and both dimensions remains unverified. Production
  offload and eviction remain disabled.

## Cold recall and connection checkpoint — 2026-12-22 00:03 IST

- The isolated Paper/FUSE test passed with the dedicated remote volume.
  With a pre-generated seven-by-seven chunk area, a loopback Java client
  received the target chunk 7.7 seconds after the teleport request. Paper's
  send event preceded receipt by 10 ms. This synthetic test excludes a
  player's internet connection and does not establish production latency.
- The daemon's Go race suite and vet passed. Production offload and eviction
  remain disabled. Independent review, a verified recovery plan, a
  stopped-writer migration and a monitored pilot remain.
- A Java test client completed login, queue transfer, return and reconnect at
  23:49 IST. The temporary account and generated files were removed. Bedrock
  status responses have been observed, but authenticated Bedrock gameplay
  remains unverified.
- Full archive integrity checks passed for the End, Nether and maintenance.
  The guarded Overworld check is still running. A sampled restore passed.
  A full-world restore remains unverified.

## Guarded recall and archive checkpoint — 2026-12-21 22:11 IST

- The daemon's draft recall change passed the Go race suite and vet. A
  disposable Paper/FUSE test using the shared storage passed, including a
  loopback Java client loading the expected block. The client received the
  target chunk 22.5 seconds after login in this synthetic run. This does not
  establish external player latency. The draft's two hosted checks passed.
- Production offload and eviction remain disabled. The live Paper build lacks
  the candidate controls. Independent review, a verified recovery plan, a
  stopped-writer layout migration and a monitored pilot remain necessary.
- The maintenance ZIP passed a fresh full check at 22:09. The End and Nether
  ZIPs passed at 16:15 and 19:37 respectively. The Overworld check is running
  with a resource guard. A sampled restore passed earlier. A full-world restore
  remains unverified.
- At 22:09 the game, proxy and both queue services were active with recorded
  restart counts of 2, 0, 1 and 0. Paper reported 20 TPS and 0.4 ms average
  tick time over one minute in that sample. The local status reported no
  players at 22:08. These observations do not measure peak-load performance.
- The archive reader now supports pausing without deliberately closing the
  connection. A network failure still requires verified prefix replay.
  The reader's 22 unit tests passed. Chunky generation remains held.

## Route and recovery checkpoint — 2026-12-21 19:06 IST

- Java 26.2 login, game-to-queue-to-game transfer and reconnect passed
  through both routes with disposable clients at 18:59–19:00. Test accounts
  and their generated files were removed. These tests do not measure
  external player latency. Bedrock status responded at 18:51, but full
  authenticated Bedrock gameplay remains unverified.
- At 19:05, Paper reported 20 TPS and 17.7 ms average tick time over one
  minute. One player was online at the local check. The game, proxy and both
  queue services were active, with recorded restart counts of 2, 0, 1 and 0.
- The guarded offload and retained-copy retirement rehearsal passed on a
  disposable Paper runtime. Daemon, WorldTier and Paper draft checks passed
  at 19:05. Production offload and eviction remain disabled. Review, a
  stopped-writer migration and a monitored pilot are still needed.
- Full ZIP checks remain in progress. End and maintenance passed earlier;
  Nether and Overworld have no completed full ZIP results yet. The guarded
  checker replays a verified prefix after interruptions. A sampled restore
  passed, while a full-world restore remains unverified.
- An encrypted historical database copy passed independent reconstruction
  and hash verification before its local duplicate was removed. The live
  database was left intact.

## Guarded recovery and offload verification — 2026-12-21 18:42 IST

- A disposable Paper runtime passed the guarded offload, cold recall and
  retained-copy retirement test. The corrected daemon fixture and Go race
  suite and vet passed. The daemon draft's two hosted checks passed.
- Production offload and eviction remain disabled. The live Paper build
  lacks the candidate controls. Independent review, a stopped-writer layout
  migration and a monitored pilot are still needed.
- The private encrypted historical database copy passed an independent
  full-stream SHA-256 reconstruction check. Its verified duplicate was removed
  from local storage. This does not validate a full-world restore.
- The full ZIP checker is still processing the Nether and Overworld snapshots
  in sequence. It pauses when the resource guard fails. Completed End and
  maintenance checks remain the only retained full ZIP results.
- The verifier now supports bounded reconnects with verified prefix replay.
  Its unit tests and a small public archive check passed. A process restart
  still starts the full check again.


## Snapshot verification — 2026-12-21 16:15 IST

- The four `snapshot-2026-12-21-1` tags were checked against the pinned,
  fully verified `snapshot-2026-12-18-2` Git trees. All 1,481 changed Git
  blobs matched their declared sizes and hashes. The tags were rechecked
  after verification. Removed paths were accounted for in the tree comparison.
- The maintenance and End ZIPs passed full streamed integrity checks at 15:06
  and 16:15 respectively. Nether and Overworld remain unverified by full ZIP
  checks. The guarded checker is working through them one at a time. A
  sampled Overworld chunk loaded in an isolated Paper restore at 14:58. A full-world restore remains untested.
- The game, proxy and both queues were active at 15:53. Their recorded
  restart counts were 2, 0, 1 and 0 respectively. The local status check
  reported no players at 15:53.
- The dedicated offload quota passed a fresh check at 15:31. Local free
  space remains below the rollout reserve. Production offload and eviction
  remain disabled, and Chunky generation remains held.

## Guarded backup and route checks — 2026-12-21 14:52 IST

- The guarded capture published `snapshot-2026-12-21-1` for all four
  worlds at 14:46. Automatic saving was confirmed enabled at 14:44 before
  publication. The release tags and sample Git blobs were verified.
  Sample region headers and compressed chunk payloads passed checks.
  Full ZIP integrity and full-world restore checks remain open.
- Backend status pings repeatedly prevented a quiet capture window.
  A revised guard passed its tests and now tolerates loopback-only backend
  status traffic while retaining player and ingress checks. Capture still
  requires a stable quiet window and automatically restores saving.
- The game, proxy and both queue services were active at 14:30. Their
  recorded restart counts were 2, 0, 1 and 0 respectively. A disk reserve
  guard is active. The game service had an earlier memory-related restart.
- Java login, queue transfer and reconnect passed through both routes at
  13:39–13:40 using test clients. Host-to-host status round trips were
  roughly 240–250 ms. These checks do not establish player gameplay ping.
  External Java checks passed; external Bedrock signaling checks timed out.
  Authenticated Bedrock gameplay and its route remain unverified.
- Production world offload and eviction remain disabled. Isolated
  Paper, storage and recovery tests passed. Reviewed deployment, a verified
  recovery point, a stopped-writer migration and a monitored pilot remain.
  Chunky generation is held.
- The dedicated shared-host volume has a 100 GB cap. Other shared-host
  files remain outside that volume. Local disk space remains under pressure
  and is monitored by the reserve guard.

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

## World archives and guarded offload — 2026-12-18 21:40 IST

- The dedicated offload filesystem on the shared host now has a verified
  100,000,000,000-byte cap. The cap covers that filesystem only. Other files,
  host snapshots and shared-host usage remain outside it. The daemon also
  accounts for other files when calculating its offload high-water mark.
- All four public world repositories have date-free descriptions and dated
  READMEs with download and restore instructions. The guarded backup published
  `snapshot-2026-12-18-5` to all four at 20:35 IST. The release tags and
  README dates were checked at 21:40 IST. Changed Git blobs were verified
  against the earlier checked base; the new ZIPs have no full CRC check.
- The [daemon draft](https://github.com/open-fiestasmp/fiesta-tiered-daemon/pull/3)
  and [Paper draft](https://github.com/open-fiestasmp/FiestaWorldTierPaper/pull/2)
  remain open. Both revisions passed their hosted checks at 21:59 IST.
  Neither draft has an independent review or production deployment.
- A disposable Paper/FUSE/SFTP round trip through the dedicated volume
  passed at 21:05 IST. A separate restored Paper fixture verified blocks,
  entities, POI and oversized chunks at 20:50 IST. Isolated service startup,
  shutdown, restart and disabled-pilot refusal also passed.
- A candidate offline incremental exporter and Python capture, publication
  handoff and cleanup passed a disposable rehearsal at 21:57 IST. Publication
  was mocked in the rehearsal. The Go race suite, vet and Python tests passed.
  This path is not installed in the live backup timer.
  A coordinated backup workflow and independent recovery rehearsal remain
  necessary before mounting production worlds.
- Production offload and eviction remain disabled. The live Paper process
  lacks the candidate controls, and the existing backup preflight refuses
  mounted worlds. No live world regions were moved. A reviewed deployment,
  stopped-writer migration, recovery plan and monitored pilot remain.
  Real-player cold-load latency is unverified.
- At 21:58 IST the game, proxy and both queue services were active with zero
  recorded systemd restarts. The world-tier service was inactive.
- Old isolated test fixtures were preserved as verified archives to recover
  space. Root free space returned above the 15 GiB reserve at 21:55 IST.
  The remaining margin is small and needs monitoring.

## Backup and guarded offload — 2026-12-18 14:05 IST

- The guarded incremental backup published `snapshot-2026-12-18-2` to all
  four world repositories. Automatic saving was confirmed enabled before
  publication began. The backup service exited successfully.
- The new tags match their repository heads. All 93 changed Git blobs were
  downloaded and verified against their Git hashes. Unchanged entries match
  the previous snapshot's Git tree. A disposable Paper server loaded a known
  saved chunk from the new snapshot and verified its expected block. The new
  ZIPs have not had a full CRC check or a full-world restore rehearsal.
- The dedicated offload folder remains capped at 30 GB. The isolated daemon
  passed its tests, a Paper snapshot restore and a synthetic remote-storage
  round trip. The [daemon draft](https://github.com/open-fiestasmp/fiesta-tiered-daemon/pull/3)
  and [Paper draft](https://github.com/open-fiestasmp/FiestaWorldTierPaper/pull/2)
  have passing checks. Production eviction and offload remain disabled.
- The guarded Paper build, stopped-writer layout migration and independent
  recovery plan still need review before a monitored pilot. Local test
  latency does not establish real-player latency.

## Snapshot verification — 2026-12-18 11:45 IST

- All four `snapshot-2026-12-18-1` source ZIPs passed a complete streamed
  CRC and Git blob comparison. Maintenance, End, Nether and Overworld each
  finished by 11:45 IST. ZIP directory records and the tagged Git trees were
  checked as well. No world archive was extracted on the production disk.
- A disposable Paper instance loaded a known saved Overworld chunk from the
  snapshot and returned the expected block. A full-world restore and actual
  player recovery have not been verified.
- The backup preflight now refuses mounted worlds, remote markers and
  unrecognized tier state. This prevents an ordinary local snapshot from
  silently omitting remote-only regions. A coordinated tier-aware export is
  still needed before enabling offload in production.
- Production offload and eviction remain disabled. The dedicated shared-host
  folder remains capped at 30 GB.

## Guarded layout rehearsal — 2026-12-18 10:37 IST

- The dedicated offload folder has a verified 30 GB cap. Other shared-host
  files and quotas remain unchanged.
- A copied world bundle passed a verified round trip through the dedicated
  volume. The full Go race suite, vet and disposable Paper/FUSE/SFTP test passed.
  The layout test exercised forward moves and rollback before guarded recall.
- The [daemon draft](https://github.com/open-fiestasmp/fiesta-tiered-daemon/pull/3)
  now includes resumable offline directory moves and avoids hashing all
  unindexed regions at startup. Both hosted checks passed for the latest
  revision at 10:37 IST.
- Production eviction and offload remain disabled. No live world directories
  were moved. A reviewed Paper deployment, independently verified recovery
  backup and monitored pilot are still required. Real-player recall latency
  remains unverified.
- At 10:35 IST the game, proxy, queue and coordinator services were active
  with zero recorded systemd restarts. The world-tier service was inactive.

## Dedicated offload storage — 2026-12-18 09:27–09:45 IST

- A dedicated 30 GB filesystem now caps the offload folder. The shared host's
  account-wide and system-wide quotas were left unchanged. The cap covers the
  dedicated folder only. Existing proxy and backup files are outside it.
- A synthetic bundle was uploaded, verified and recalled through the dedicated
  volume. A disposable Paper client test passed. This measures a local test
  client and leaves real-player latency unverified.
- The isolated runtime now discovers new regions under writer guards and stops
  scheduling when guard handling is uncertain. The Go race suite, vet and both
  hosted checks passed for the latest draft by 09:48.
- Production offload and eviction remain disabled. The live server still needs
  the reviewed Paper build, a safe world-layout migration and a verified
  recovery plan before a monitored pilot. No live world files were moved.
- At 09:45, the game, proxy and both queue services were active with zero
  recorded systemd restarts. The backup checkpoint at 07:18 was published;
  independent full-archive integrity and restore validation remain open.

## Safety and route recheck — 2026-12-18 02:43–02:54 IST

- A Java protocol client completed login and game → queue → game on both
  routes. The test accounts and their generated files were removed. This
  does not measure a player's network latency or verify Bedrock gameplay.
- The Paper marker and admission fixtures, Go race tests and vet passed.
  A disposable Paper/FUSE and loopback SFTP test passed with a simulated
  outage. Its loopback client received the restored target chunk 5.2 seconds
  after login. The full isolated runtime recall also passed.
- Production world offload and eviction remain disabled. Chunky reported no
  active tasks and its admission hold remained active. The shared host has no
  verified enforceable Fiesta quota. The prototype requires an approved,
  enforceable allocation before any offload.


## Queue admission — 2026-12-18 00:40 IST

- Both proxy edges and the coordinator loaded the queue update. The game and
  waiting backend were left running. Java login and reconnect passed on both
  routes, and server-side logs confirmed game → queue → game on both.
- A delayed-response capacity test and a real isolated Paper/Velocity test
  passed. The [Queue Bridge PR](https://github.com/open-fiestasmp/FiestaQueueBridge/pull/2)
  passed its four coordinator CI jobs. Real-player latency and Bedrock gameplay
  remain unverified. World-tier offload and eviction remain disabled.

## Bedrock support recheck — 2026-12-17 10:43–11:00 IST

- Five external TCP checks reached Java on the main route. All five timed out
  on its Bedrock signaling port, while five reached the secondary route's
  signaling port. The main host has a listener and a matching host firewall
  rule. The effective cloud rules could not be read with the available access.
- At 11:02, a second sample reached Java from five locations. Four returned
  signaling timeouts and one result was unavailable. A short host observation
  saw Java connection attempts and no signaling attempts during that sample.
- Geyser's external checker reported a successful status ping for both routes
  near 11:00. That check covers status, not authenticated NetherNet gameplay.
  A local NAT response can also come from a different address, so the included
  checker now reports that case separately. Full Bedrock joins remain unverified.
- The reported client could not join any server. Testing the current unmodified
  Bedrock client on another network can help narrow it down. No matching
  username appeared in the inspected logs, and the built-in ban lists were
  empty with the whitelist disabled. The player's network and account state
  remain unknown.
- All four local game and queue services were active with zero recorded
  restarts at 10:57. No live settings were changed during these checks.

## Guarded storage and Bedrock follow-up — 2026-12-17 10:05–10:24 IST

- The isolated Paper and tier runtime passed a disposable guarded move and
  recall using a loopback SFTP server and a 30 GB test quota. The test also
  confirmed a busy Chunky guard refused the move before staging. The new
  scheduler is opt-in, limited to one 64 MiB bundle per interval, and stops on
  uncertain transfers. Production eviction and offload remain disabled.
- At 10:13, three external Java TCP checks passed and three primary Bedrock
  signaling TCP checks timed out. Both Bedrock RakNet status endpoints
  responded with version 26.70, protocol 2259. Status replies do not verify
  gameplay. Synthetic signaling offers received HTTP 401 locally and through
  the public route, so they did not establish an authenticated session.
  External checks varied by sample. At 10:19–10:22 some Java checks also
  timed out, including checks from the secondary host. A separate 10:21
  sample reached Java 3/3 while signaling timed out 3/3. A short host capture
  saw Java SYNs and no signaling SYNs during its sample. These observations
  do not establish a universal outage or its cause.
- An authorized cloud administrator still needs to verify the primary
  signaling ingress. The local listener and host firewall were present at
  the earlier 09:20 check. Full Bedrock gameplay and player latency remain
  unverified. No live network settings were changed for these checks.
- At 10:10, the game, proxy, queue and global queue were active with zero
  recorded systemd restarts. These are point-in-time service checks.

## Network and chat recheck — 2026-12-17 09:06–09:33 IST

- Public Java TCP checks passed from three external locations. Bedrock status
  responded on both routes, but the primary Bedrock signaling TCP port timed
  out from three external locations. The secondary signaling route passed
  three checks. No incoming signaling SYNs were observed during the primary
  check. The host listener and firewall rule are present. Cloud ingress still
  needs an authorized owner-side check.
- Bedrock status is a RakNet ping. A full authenticated Bedrock session and
  real-player latency remain unverified. A standalone WebRTC attempt did not
  establish a session on either route.
- The chat notice plugin is loaded on the game and queue. It describes public
  chat review and possible MOTD use. Private chat is excluded from its archive
  and is not end-to-end encrypted. A disposable Paper test confirmed public
  capture and private-message exclusion. The live archive had no entries at
  this check, so live public-message capture was not confirmed.
- A separate loopback test confirmed that ordinary offline Java connections
  did not negotiate a client cipher. Private-chat encryption remains open.
- A repeat signaling check at 09:20 IST had zero successful external TCP
  connections out of three and observed no incoming connection attempts on
  the host. The cloud ingress configuration could not be read with the current
  account. An authorized cloud administrator needs to check the attached
  network rules.
- The game, proxy, queue and global queue were active with zero recorded
  systemd restarts. Backup and Chunky guard timers were active. Production
  world offload and eviction remain disabled.

## Queue and Bedrock follow-up — 2026-12-17 07:10–07:38 IST

- Public and Luna Java probes completed game → queue → game. The temporary
  accounts and their generated player files were removed. The dedicated Luna
  control tunnel stayed healthy during a 60-second sample, with 31 heartbeat
  observations per edge and no observed age above 2.5 seconds.
- Independent TCP checks reached Java on both routes. Oracle's Bedrock signaling
  port timed out from three external check locations, while Luna's signaling
  port passed three checks. A short host capture saw the external Java attempts
  and no matching Bedrock TCP attempts. Oracle's local signaling listener and
  host firewall rules were present. Cloud ingress still needs an owner-side
  check. A RakNet UDP status response does not verify NetherNet gameplay.
- Full Bedrock gameplay and real-player latency remain unverified. No game,
  proxy, queue or world-tier settings were changed during these network checks.

## Recheck — 2026-12-17 07:10–07:16 IST

- Java clients completed the game → queue → game handoff through both the
  public and Luna routes. The Luna check also recorded the proxy connecting
  back to the game backend. Temporary accounts and their generated player
  files were removed afterward.
- A shared SSH connection had intermittently delayed queue heartbeats. Luna
  now uses a separate supervised control tunnel. The initial 17 signed
  coordinator checks succeeded, and the tunnel and proxy were active with
  zero recorded restarts at the follow-up check. The older tunnel remains
  available for rollback.
- The game, proxy, queue and coordinator were active with zero recorded
  restarts. Production world offload and eviction remain disabled. Full
  Bedrock gameplay and real-player latency are still unverified. The earlier
  external Oracle Bedrock signaling checks timed out, while the local
  listeners and host firewall rules were present.
- Queue Bridge PR #2 passed all four coordinator CI jobs. The private Luna
  vault has a draft update for the live tunnel configuration.

## Recheck — 2026-12-17 06:10 IST

- Java login and reconnect passed through the public route and on the Luna
  route. A Java client entered the waiting backend, but the live probe did
  not verify a return to the game. The isolated capacity regression is
  still the evidence for admission. Temporary test accounts were removed.
- Independent checks reached Java on both routes. Luna's Bedrock signaling
  port passed 3/3 checks. Oracle's signaling port timed out 3/3. A short
  host-side capture saw Java connection attempts and no Bedrock signaling
  attempts from those checks. The local Bedrock listener and host firewall
  rules are present. Cloud ingress needs an owner-side check. Full Bedrock
  gameplay and real-player latency remain unverified.
- The game, proxy and queue services remain active with zero recorded
  restarts at this check. No production world offload or eviction was enabled.
- The proposed shared storage ceiling in the draft daemon is now 80 GB with
  a 75 GB high-water mark and a 15 GiB filesystem reserve. The race suite,
  vet, and isolated Paper/SFTP recovery tests passed. The draft's CI passed.
  The host owner's quota approval and provisioning remain outstanding.
  These local tests do not establish live remote storage capacity.

## Recheck — 2026-12-17 05:35–05:40 IST

- The game, proxy and queue services were running. Spark reported 20 TPS and a 0.4 ms one-minute 95th-percentile tick duration in this low-load sample. Chunky reported no active tasks.
- Independent TCP checks reached Java on both hosts and reached Bedrock signaling on the Luna host. Three checks to Oracle’s Bedrock signaling port timed out. Geyser answered status probes on both hosts. Full Bedrock gameplay remains unverified. Check the Oracle cloud ingress rule for TCP 19132.
- Production world-tier offload remains disabled. The Paper marker, admission and Chunky guard fixtures passed. The daemon race suite and vet passed. The Paper safety PR remains open and in draft. The shared-host quota and real-client latency checks remain outstanding.
- The game and Oracle queue now have FiestaChatArchive 2.0.0. The game has FiestaPhysicalMarket 0.3.1. See the plugin inventory for the checked hashes.

## Earlier check — 2026-12-15

Checked 15 December 2026, 20:06 IST. Public Java status checked at 20:02 IST.

## Live server

- The game, proxy and waiting services are running. The main server has 20 slots and the waiting server has 100. The public listing hides the maximum.
- Public Java status showed one player at 20:02. The waiting server last
  showed zero at 17:50. Counts can change.
- Spark reported 20 TPS at 17:41. The one-minute 95th-percentile tick time was 30.8 ms. This was a low-occupancy sample.
- A Java client completed a queue-to-game round trip at 17:20. Both Bedrock status endpoints responded at 17:44. Full Bedrock gameplay remains unverified.

## Storage and backups

- World offload and eviction are disabled. A read-only check at 19:59 confirmed
  that the shared host still has no enforced Fiesta quota. The prototype uses a
  30 GB cap, with a 28 GB high-water mark, and rejects transfers without quota
  evidence.
- The refreshed inventory at 19:24 found existing Fiesta storage on the host
  already exceeds the proposed cap. Most of it is existing backups. A storage
  plan and the host owner's approval are needed before a small pilot. No live
  chunks were transferred and no backups were deleted.
- Chunky reported no active tasks at 17:41. No chunks were trimmed or offloaded during these checks.
- All four public world repositories list the 13 December snapshot. The next scheduled backup is 20 December. Only two of eight historical full ZIP integrity checks have retained passing results. The latest snapshot has no full integrity check.

## Development

- Isolated tests passed for remote-only file handling, Chunky locking, Paper
  admission, OpenSSH transfer and Btrfs quota checks. A combined disposable
  Paper/FUSE, SFTP and real 30 GB Btrfs quota test passed with an outage and
  six concurrent reads after recovery. A loopback client received the restored chunk 3.758
  seconds after login. This is a local test and excludes internet latency.
  The prototype now indexes
  existing regions offline and requires continuous Paper access tracking before
  eviction. The Go race suite, vet, Java fixtures and disposable Paper/FUSE
  tests passed. A loopback client received a moved and restored chunk 3.899
  seconds after login in a local test. This excludes Luna and internet latency.
  Both hosted daemon checks and both Paper checks passed by 19:22.
- The storage prototype now verifies the pinned SSH host-key type as well as its fingerprint. A read-only check reached the host but could not verify a dedicated quota. No live transfer was started.
- The WorldTier, Paper safety and storage-daemon changes remain in open pull requests. They are not deployed for production eviction.
- The last routing check found Luna forwarding gameplay to the main server.
  Host-to-host status checks do not measure a player's gameplay latency. Remote
  cold-load and real-client route latency checks remain open.

## Current service check

At 19:59 IST the game, proxy and both queue services were active, with systemd restart counters of 1, 0, 0 and 0. The backup and Chunky guard timers were active. The next scheduled world backup is 20 December. Root had 26 GiB available. No live offload was started.
