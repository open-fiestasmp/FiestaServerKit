# Minecraft storage guard

The guard checks free space on a filesystem and requests a clean systemd stop
when it falls below the configured threshold. A separate start check prevents
the game from starting while space is still low. The guard never starts the game
automatically.

Install `check-space.py` in a root-owned directory, such as
`/opt/minecraft/backup`. Edit both example units to match the game service and
the filesystem containing the world. The sample checks `/`. If the world is
on another filesystem, use that mount point for `--path` in both files.

The guard runs as root so it can stop the game through systemd. Keep the script
and its parent directory unwritable by the game account. The stop command must
perform a clean world save. Test that behavior on a disposable server first.

Copy the service example to
`/etc/systemd/system/minecraft-storage-guard.service` and the start-check
example to `/etc/systemd/system/minecraft.service.d/storage-guard.conf`.
Then run

```sh
sudo systemctl daemon-reload
sudo systemctl enable --now minecraft-storage-guard.service
systemctl status minecraft-storage-guard.service
python3 -B -m unittest -v test_check_space.py
```

Choose thresholds for your disk and write rate. The defaults stop at 1.5 GiB
free and require more than 3 GiB to start. A sudden write burst can still fill
the disk before the next check. Restore sufficient space and review the logs
before restarting the game.
