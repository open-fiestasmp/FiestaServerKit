# fiesta plugin inventory

The 2026-12-21 10:20 IST read-only check matched all 70 installed plugin and expansion JARs to the tables by filename and SHA-256. This checks files on disk.

Inventory checked on 2026-12-20 23:02 IST. The tables match 29 Oracle game, 7 Oracle proxy, 7 Oracle queue, 13 expansion and 14 Luna proxy/queue JARs by filename and SHA-256. Paper separately logged that LandClaim loaded the saved claims after the old spawn guard was removed. FiestaPlantTop is also absent from the game plugin directory.

At 22:40 IST on 2026-12-17, the installed Currency expansion was checked against the private source and its JAR hash. The table below records the updated hash.

On 2026-12-17 at 19:00 IST, all 72 installed plugin and expansion JARs
across the game, proxy, and queue hosts matched the tables below by filename
and SHA-256. This checks the files on disk, not the behavior of every plugin.

Rechecked on 2026-12-17 at 05:35 IST. All 31 Oracle game, 7 Oracle proxy,
7 Oracle queue, 7 Luna proxy and 7 Luna queue JARs were inventoried by filename,
embedded version and SHA-256. The game and Oracle queue now use
FiestaChatArchive 2.0.0. The game also uses FiestaPhysicalMarket 0.3.1.

At 17:38 IST on 2026-12-15, all 31 Oracle game, 7 Oracle proxy, 7 Oracle queue, 7 Luna proxy and 7 Luna queue JARs matched the tables by filename and SHA-256. This checks files on disk, not every feature in-game.

Rechecked at 10:29 IST on 2026-12-15: all 31 Oracle game-server plugin JARs match the table by filename and SHA-256. This verifies files on disk, not whether each plugin loaded or works in-game.

At 10:29 IST, the Oracle proxy and queue JARs also matched the tables by filename and SHA-256. The proxy uses SkinsRestorer 15.12.6 and the queue retry fix is included in FiestaGlobalQueue. Luna’s 14 JARs matched the private Dec 13 inventory plus the Dec 15 Geyser change record.


Oracle game-server inventory rechecked at 23:01 IST on 2026-12-14: all 31 JARs and all 13 PlaceholderAPI expansions match the live files by filename and SHA-256. At 00:13 IST on 2026-12-15, all seven Oracle proxy, Oracle queue, Luna proxy, and Luna queue JARs also matched their tables by filename and SHA-256. Luna was checked over a strict host-key-pinned SSH connection. Hashes verify files on disk, not plugin load state or feature behavior. The older 32-JAR table included CoreProtect-25.0.jar, which is no longer installed.

At 01:54 IST on 2026-12-15, Luna's Geyser-Velocity was updated to `2.12.2-b1335` from the official Geyser download. Its SHA-256 matches the publisher metadata; the saved prior JAR and Geyser config were verified before replacement, and the config remained unchanged. Luna's proxy loaded the new version and its Java and RakNet status probes returned zero players afterward. This is not a real Bedrock client login. Oracle's public-facing proxy remains on Geyser `2.12.1-b1284` as of 01:58 IST; its status showed one player, so it was not restarted. The Luna update alone does not update the public endpoint.

At 07:37 IST on 2026-12-15, Oracle proxy Geyser-Velocity was updated to the official `2.12.2-b1336` build. Its SHA-256 matches publisher metadata. Only the Geyser JAR changed; Floodgate and the transport configuration were left intact. Status probes after restart showed zero Java and Bedrock players. No real client login or gameplay was tested.

At 02:13 IST on 2026-12-12, all 32 root-level Oracle game-server plugin JARs matched the table by filename, metadata name/version, and SHA-256. This verifies files on disk, not successful loading or feature behavior. Proxy, queue, and Luna plugin files were not rechecked in this pass.

At 22:51 IST on 2026-12-11, all 32 root-level Oracle game-server plugin JARs matched this inventory by filename and SHA-256. The Paper startup log at 21:43 IST records LandClaimPlugin 4.0.0, FiestaFlightGuard 1.1.0, LuckPerms 5.5.95, TAB 6.2.1, VaultUnlocked 2.21.0, ViaRewind 4.2.0, and WorldEdit 7.4.6 loading. Hashes verify files on disk; they do not prove every plugin feature works in-game. Oracle proxy/queue and Luna proxy/queue JARs were not rechecked in this pass.

Between 15:20 and 15:39 IST on 2026-12-10, all listed JARs matched the live files by filename and SHA-256: 30 Oracle game-server JARs, 7 Oracle proxy JARs, 7 Oracle queue JARs, 13 PlaceholderAPI expansions, 7 Luna proxy JARs, and 7 Luna queue JARs. This checks files on disk, not whether every plugin loaded successfully. Versions come from JAR metadata. Some entries are custom Fiesta builds; source differences are noted below.

Rechecked from 20:00:20 to 20:00:32 IST on 2026-12-10: all 71 listed plugin and expansion JARs across Oracle and Luna matched by filename and SHA-256. The Luna Velocity and queue services were active at check time. These hash matches verify the files on disk, not plugin health or successful loading.

At 00:10 IST on 2026-12-11, all 31 root-level Oracle game-server JARs and 13 PlaceholderAPI expansion JARs matched the tables below by filename and SHA-256. This local recheck does not cover the Oracle or Luna proxy and queue files; their latest inventory check remains 20:00 IST on 2026-12-10. Hash matches verify files on disk, not plugin health or successful loading.

At 06:01 IST on 2026-12-11, all 31 root-level Oracle game-server JARs and all 13 PlaceholderAPI expansions matched these tables by filename and SHA-256. The Oracle and Luna proxy and queue files were not rechecked in this pass; their latest inventory check remains 20:00 IST on 2026-12-10.

At 06:12 IST on 2026-12-11, all seven Oracle proxy JARs and all seven Oracle queue JARs also matched their table entries by filename and SHA-256. Luna proxy and queue hashes remain last checked at 20:00 IST on 2026-12-10.

At 08:53 IST on 2026-12-11, all seven Luna proxy and seven Luna queue plugin JARs matched the live files by filename and SHA-256 over a strict host-key-pinned, read-only connection. The Luna queue inventory includes SkinsRestorer 15.12.7. This verifies files on disk, not plugin health.

Get third-party plugins from their official publishers and check licenses and compatibility before using them. The following custom projects are available separately: [AgyBridge](https://github.com/open-fiestasmp/AgyBridge), [FiestaChatArchive](https://github.com/open-fiestasmp/FiestaChatArchive), [FiestaFlightGuard](https://github.com/open-fiestasmp/FiestaFlightGuard), [FiestaGlobalQueue](https://github.com/open-fiestasmp/FiestaQueueBridge), [FiestaPhysicalMarket](https://github.com/open-fiestasmp/FiestaPhysicalMarket), [FiestaPlantTop](https://github.com/open-fiestasmp/FiestaPlantTop), and [FiestaQueueHold](https://github.com/open-fiestasmp/FiestaQueueHold). The AgyBridge and FiestaChatArchive repositories omit Fiesta-specific locations or paths; their published builds therefore differ from the installed jars. This inventory includes no plugin binaries, configs, or player databases.

## PlaceholderAPI expansions

These 13 expansion JARs are listed separately from the server, proxy, and queue plugin JARs below. Versions are shown when declared by the expansion; the Currency version is read from its source. Other entries record the installed filename and SHA-256. The repository does not include expansion JARs or their configuration.

| Jar | Expansion | Version | SHA-256 |
| --- | --- | --- | --- |
| `Expansion-chunkexplore.jar` | ChunkExplore | not declared | `c0bc57aaba0c8ce3b8cd373a5d2bddb1191145c5737bef717abc5d5b260c4510` |
| `Expansion-currency.jar` | Currency | `1.0.2` (source) | `12082320bd4202b24e94aa1c7e437e609de14433be04c5c60e12f0d2c8e78fe6` |
| `Expansion-fiestaemerald.jar` | FiestaEmerald | not declared | `5441186de8a01681f670a0e47f6cdcfeb2f7d14e85b875556fb57f7d0b9db8a5` |
| `Expansion-fiestaphysical.jar` | FiestaPhysical | not declared | `bfa6d3026c21364849e61f0024426f54cdba90f199a3bb049c68dd61d29b46ad` |
| `Expansion-fiestasell.jar` | FiestaSell | not declared | `101294616e9ee226c4b78567904b1dac8b03adf3744d6db6729ee5b0c420c795` |
| `Expansion-fiestaworldinfo.jar` | FiestaWorldInfo | not declared | `1e1cc106088d2f4c063f19c6c3c4d3e24c4e823b6a2fc5fd85bf022bc7cafbc6` |
| `Expansion-fixexplosions.jar` | FixExplosions | not declared | `dfa3a1c6ce8ec21364e153c0732f48dd2c73acad3d92d23872c181ffde6f11d9` |
| `Expansion-player.jar` | Player | not declared | `a35574bbbe9ce8868821154371fd754e66402a3828c7453b8ce32bc536e8ac6c` |
| `Expansion-rtp.jar` | RTP | not declared | `fa53f50d58afca2e4770247db4df88de8a0fd3c5112fe9d383a91a9aa7ef5d7d` |
| `Expansion-server.jar` | Server | not declared | `91c7b6983b95905208e73d998ed0e18b1ff5c057cd910329392cc0332e9a3f21` |
| `Expansion-statistic.jar` | Statistic | not declared | `24bace77953663c1f432dbf179dfedaea4950d1875dad56615eb78fe3ffb5cee` |
| `Expansion-teams.jar` | Teams | not declared | `0ddd17eff3f6d08195369e7042b5be6075e4dc4bc5f1e56f92c2ffdcacb646ed` |
| `Expansion-vault.jar` | Vault | not declared | `33d630ede9a4c1cb2c0bd4ef1d382f95c7614c80de45a354d2a09e8f5669ca5e` |

## Oracle game server

| Jar | Plugin | Version | SHA-256 |
| --- | --- | --- | --- |
| `AgyBridge.jar` | AgyBridge | `1.0.0` | `c3777cae05049bb8101af163f37095691fc881048b4bc2b4d8a6a11478fd3120` |
| `ajQueue.jar` | ajQueue | `2.9.1-b276` | `0e90e946b98ba9bd9aea0dbf97c2b8b9599e96ae8821e559b253f0c59a54a8c7` |
| `AuthMe-6.0.1-Paper.jar` | AuthMe | `6.0.1-b2770` | `7704335e9e73a634d9d926344f77897f4c74f78f82453a59f5aa0f8d2722450a` |
| `bluemap-5.31-spigot.jar` | BlueMap | `5.31` | `8a1b6b9a75a626d351f7b867b41575b8182c2d16e6676c91537c58c616bf4536` |
| `ChatFilter.jar` | ChatFilter | `1.0.0` | `45d2e9f6e93c754a0f5e5c7badf22562276bbac53623f81cb969732f32b8cb4e` |
| `Chunky-Bukkit-1.5.20.jar` | Chunky | `1.5.20` | `195dd9ff9a762e041d9775a492aa9000eab0d8c24f7a1b4cfb9de8cdf45c331d` |
| `DecentHolograms-2.10.2.jar` | DecentHolograms | `2.10.2` | `99bc2b7b0af7846cc45d5800ea0acfae6846d479e048b8e5995c5afa53df27be` |
| `DeluxeMenus.jar` | DeluxeMenus | `1.14.1-Release` | `ec10a1317152aa57d76eec8cb3e1e7dc7f52e45c7a5d742c0baa1e394496ec20` |
| `EssentialsX-2.22.0.jar` | Essentials | `2.22.0` | `bda4685105977fca2e209820a9f0ad24275bd103390a03236f38e59bfdac58e6` |
| `EssentialsXChat-2.22.0.jar` | EssentialsChat | `2.22.0` | `e5b0211f98af1eaba712d9294997639a39209db1fc842394a0923820073ec65a` |
| `EssentialsXSpawn-2.22.0.jar` | EssentialsSpawn | `2.22.0` | `dd5377c4c921b9b67814209f4f6646ffbb959729003e721ec5e63c47c7c010b8` |
| `FiestaChatArchive.jar` | FiestaChatArchive | `2.0.0` | `707c4def2894a83740166946051079a4129330d1f46ecb8547a8a800e6315c3d` |
| `FiestaFlightGuard.jar` | FiestaFlightGuard | `1.2.0` | `7c34c94c1e08f3e6e9fc720dc12d543d87ec0d2fd5609f3cbcb6649e4a8a2706` |
| `FiestaPhysicalMarket.jar` | FiestaPhysicalMarket | `0.3.1` | `4bf502eea08cde1021eb6ef87de96891b2561bca9d8e5bec8d3e545ae5d0f4db` |
| `floodgate-spigot.jar` | floodgate | `2.2.5-SNAPSHOT (b141-81b65cc)` | `21570aff9ce17d6983928e8552777760e1ede5050026b04c686b0ae112e6fd7e` |
| `GrimAC.jar` | GrimAC | `2.3.74` | `3ac71c0b6ef8ab586c1dd3ab4c0b3254394ef39d048e4985efb2898b9fef628c` |
| `LandClaimPlugin-4.0.0.jar` | LandClaimPlugin | `4.0.0` | `1c08a178d8d1170615fe1f3de6a2add6a000af66435b3392cdedcb679eec6969` |
| `LuckPerms-Bukkit-5.5.95.jar` | LuckPerms | `5.5.95` | `f559bad1effa0eaa00f44191d13512dcce962f271186043ed7ee1c10f39f36cf` |
| `minimotd-paper-2.2.5.jar` | MiniMOTD | `2.2.5` | `a1f5bff3abf4c9c90bd4417ce26612e621c83a1564f3fc7aa39848996cbea6c6` |
| `packetevents-spigot.jar` | packetevents | `2.15.0` | `dbb8c7220f8ba5ef693e1d3c2296d42845d6a6d707a39ad5ab8599cceee92295` |
| `PlaceholderAPI.jar` | PlaceholderAPI | `2.12.3` | `fde03259f5af6938f3c33eeb4d814000a1adabf1d2304ce14970be81f609a437` |
| `SkinsRestorer.jar` | SkinsRestorer | `15.12.7` | `d0e39d8bb2032e53a23ef9c9fc19bc2b8d0c08a130e28a77a9754089b4a1ccc3` |
| `SpearAttributeSwapFixer-2.3.1.jar` | SpearAttributeSwapFixer | `2.3.1` | `7719a725c1ae3142ffeec224f7f5b61b9d5c251af0fda972ea44d0d9c2e68765` |
| `TAB v6.2.1.jar` | TAB | `6.2.1` | `0b6a21af6fd3b113c05821daaed00ff92234a84ca94b29b3aec0ef1bd313b8a9` |
| `VaultUnlocked-2.21.0.jar` | Vault | `2.21.0` | `4e9fcae67e4fc8253d8025fe82a31ae847b27fff680dcbb29c5af1f7ec9410d3` |
| `ViaBackwards-5.13.0.jar` | ViaBackwards | `5.13.0` | `29bf2a19ea4cb32029694053646fb4f60cddf71987394c1fd6e48444854bc0bf` |
| `ViaRewind-4.2.1.jar` | ViaRewind | `4.2.1` | `6a3e948325025d521c881fc1be55aca4069ad58e1e8eca00aea90f0c2d4f74a6` |
| `ViaVersion-5.13.0.jar` | ViaVersion | `5.13.0` | `ee701c51831df6a3e448fcbd25524c44a91fda0f5ce43b05cc4fe384c44f0c6f` |
| `WorldEdit.jar` | WorldEdit | `7.4.6+7648-00664b0` | `e0ce67d870ad1fef8a40dd9d7926360caf3bb44722438545d6b20b55f82a0c91` |

SpearAttributeSwapFixer is a third-party server-side plugin. Its upstream source is [Natzxdev/SpearAttributeSwapFixer](https://github.com/Natzxdev/SpearAttributeSwapFixer), licensed LGPL-3.0-only.

## Oracle proxy

| Jar | Plugin | Version | SHA-256 |
| --- | --- | --- | --- |
| `AuthMe-6.0.1-Velocity.jar` | AuthMe Velocity | `6.0.1-b2770` | `d2e511398e4a8bbecd38e9434a98610cc8fa081462df687efb04682e24939e6e` |
| `Geyser-Velocity.jar` | Geyser-Velocity | `2.12.2-b1336 (git-master-418025b)` | `2627f361bad28da3f8cc6e6c8a96afc11be979c9ce3898714ec8c48bc5261a64` |
| `ajQueue.jar` | ajQueue | `2.9.1-b276` | `0e90e946b98ba9bd9aea0dbf97c2b8b9599e96ae8821e559b253f0c59a54a8c7` |
| `fiesta-global-queue.jar` | FiestaGlobalQueue | `0.1.0-dev` | `93dfdcf76cd87851650f9d185545d8997a877fda8922d141ffa65c65dade7d22` |
| `floodgate-velocity.jar` | floodgate | `2.2.5-SNAPSHOT (b141-81b65cc)` | `649835022de37ff09255fc626d4bfe7bc2a3b926d07b0dfaf1f51e12bf37001d` |
| `minimotd-velocity.jar` | MiniMOTD | `2.2.5` | `b5d01ae7596b951f842d105d8a70552bf75761ced2bd413739d627c59b058ed5` |
| `SkinsRestorer.jar` | SkinsRestorer | `15.12.6` | `a85b4a370f988741c9a38f4d0498262edacbf3220314790ac1c127461996359c` |

## Oracle queue

| Jar | Plugin | Version | SHA-256 |
| --- | --- | --- | --- |
| `FiestaChatArchive.jar` | FiestaChatArchive | `2.0.0` | `707c4def2894a83740166946051079a4129330d1f46ecb8547a8a800e6315c3d` |
| `FiestaQueueHold.jar` | FiestaQueueHold | `1.1.1` | `e3f9c07eb8424d43aec195fe38fa3d053b37c000be147a60d1e5a0bc9f99cee6` |
| `SkinsRestorer.jar` | SkinsRestorer | `15.12.7` | `d0e39d8bb2032e53a23ef9c9fc19bc2b8d0c08a130e28a77a9754089b4a1ccc3` |
| `ViaBackwards-5.12.3.jar` | ViaBackwards | `5.12.3` | `181f3aadbd172ddc1819e2114d0c2aeccc640f2f1adf6d92144bfbedf1a96e83` |
| `ViaRewind.jar` | ViaRewind | `4.1.4-SNAPSHOT` | `d8d5e721aa2875878bf0a7a8f26d95055c896191246a9e85af977130add30a7c` |
| `ViaVersion-5.12.3.jar` | ViaVersion | `5.12.3` | `f7ee2e4f5bc9fd3fa93f4f5ae7e8a2292eb8adf8a0fbdbffbf880833bb4d7259` |
| `floodgate-spigot.jar` | floodgate | `2.2.5-SNAPSHOT (b141-81b65cc)` | `21570aff9ce17d6983928e8552777760e1ede5050026b04c686b0ae112e6fd7e` |

## Luna proxy

| Jar | Plugin | Version | SHA-256 |
| --- | --- | --- | --- |
| `AuthMe-6.0.1-Velocity.jar` | AuthMe Velocity | `6.0.1-b2770` | `d2e511398e4a8bbecd38e9434a98610cc8fa081462df687efb04682e24939e6e` |
| `Geyser-Velocity.jar` | Geyser-Velocity | `2.12.2-b1335 (git-master-fcf0915)` | `6036d2cd6325f48b97a7a33dc0edadd150b862750f4c0202082578183f908401` |
| `ajQueue.jar` | ajQueue | `2.9.1-b276` | `0e90e946b98ba9bd9aea0dbf97c2b8b9599e96ae8821e559b253f0c59a54a8c7` |
| `fiesta-global-queue.jar` | FiestaGlobalQueue | `0.1.0-dev` | `93dfdcf76cd87851650f9d185545d8997a877fda8922d141ffa65c65dade7d22` |
| `floodgate-velocity.jar` | floodgate | `2.2.5-SNAPSHOT (b141-81b65cc)` | `649835022de37ff09255fc626d4bfe7bc2a3b926d07b0dfaf1f51e12bf37001d` |
| `minimotd-velocity.jar` | MiniMOTD | `2.2.5` | `b5d01ae7596b951f842d105d8a70552bf75761ced2bd413739d627c59b058ed5` |
| `SkinsRestorer.jar` | SkinsRestorer | `15.12.6` | `a85b4a370f988741c9a38f4d0498262edacbf3220314790ac1c127461996359c` |

## Luna queue

| Jar | Plugin | Version | SHA-256 |
| --- | --- | --- | --- |
| `FiestaChatArchive.jar` | FiestaChatArchive | `1.2.0` | `57e6e2c0749bfdf0894fcc9f6ae3dcd1af7882764372199bab214af511b34e36` |
| `FiestaQueueHold.jar` | FiestaQueueHold | `1.1.1` | `e3f9c07eb8424d43aec195fe38fa3d053b37c000be147a60d1e5a0bc9f99cee6` |
| `SkinsRestorer.jar` | SkinsRestorer | `15.12.7` | `d0e39d8bb2032e53a23ef9c9fc19bc2b8d0c08a130e28a77a9754089b4a1ccc3` |
| `ViaBackwards-5.12.3.jar` | ViaBackwards | `5.12.3` | `181f3aadbd172ddc1819e2114d0c2aeccc640f2f1adf6d92144bfbedf1a96e83` |
| `ViaRewind.jar` | ViaRewind | `4.1.4-SNAPSHOT` | `d8d5e721aa2875878bf0a7a8f26d95055c896191246a9e85af977130add30a7c` |
| `ViaVersion-5.12.3.jar` | ViaVersion | `5.12.3` | `f7ee2e4f5bc9fd3fa93f4f5ae7e8a2292eb8adf8a0fbdbffbf880833bb4d7259` |
| `floodgate-spigot.jar` | floodgate | `2.2.5-SNAPSHOT (b141-81b65cc)` | `21570aff9ce17d6983928e8552777760e1ede5050026b04c686b0ae112e6fd7e` |
