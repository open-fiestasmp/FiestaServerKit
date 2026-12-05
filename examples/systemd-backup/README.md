# systemd world-backup units

These units run a backup script once a week. They do not include the script, a server console integration, or credentials.

The service runs as `minecraft-backup` in a read-only world-access group. Give that account read access to the world folders without granting the server's write group. `StateDirectory` holds its private state and credential-helper data; `PrivateTmp` gives the job its own temporary directory. `ProtectSystem=strict` keeps the system tree read-only.

The sample sets `NoNewPrivileges=yes`. The backup script must not rely on `sudo`. Give it a narrowly scoped way to request a save, such as a protected local console socket, and test that interface separately. Do not put a token or password in the unit file.

Change the account, read-only group, script path, working directory, and service name to match your host. Make sure the script writes only under `/var/lib/minecraft-backup` and its private temporary directory. If it needs another writable path, add that path explicitly and keep the world directories read-only.

The script should wait for players to leave, flush world saves, capture a consistent snapshot, and re-enable automatic saving if capture fails. The unit cannot provide those guarantees by itself. Set a disk limit in the script or filesystem, and leave room for normal world saves and recovery copies.

Copy both example files into `/etc/systemd/system` after editing them, then run `sudo systemctl daemon-reload` and enable the timer. Check the next run with `systemctl list-timers minecraft-world-backup.timer` and review the service journal after it completes.
