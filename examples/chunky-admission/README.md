# Chunky task-admission hold

This helper manages the optional `task-admission-hold-file` setting in Fiesta's Chunky lifecycle fork. It prevents new Chunky generation and trim tasks while an operator or maintenance job holds a marker. It does not pause or stop a task that is already running, and it does not evict or restore world data.

This is a Fiesta-only setting. Stock Chunky builds do not honor it. Verify
that your installed JAR contains the Fiesta admission gate before using this
setting. Chunky reads it at startup, so changing the setting requires a
restart. Holding admission does not stop a task that is already running.

Point the setting at a state file writable by the same account that runs Paper and this helper:

```yaml
task-admission-hold-file: /var/lib/chunky-admission/state
```

Use the helper as that account, with the exact same absolute path:

```sh
python3 fiesta-chunky-admission.py hold /var/lib/chunky-admission/state --reason "world maintenance"
python3 fiesta-chunky-admission.py status /var/lib/chunky-admission/state
python3 fiesta-chunky-admission.py release /var/lib/chunky-admission/state
```

The helper and Chunky serialize marker changes through the adjacent `state.lock` file. Do not delete or replace that lock file while either process is running. Run the helper as the same account as Paper so both can write the lock file. If the lock path is inaccessible or unsafe, Chunky fails closed and declines new tasks.

Paper's world-offload integration also acquires Chunky's separate `plugins/Chunky/tasks/active-task.lock` for the full offload operation. The admission marker alone is not a substitute for that shared task lock.

Run the small Java/Python file-lock interop check with:

```sh
./test-lock-interoperability.sh
```

This checks the shared file-lock protocol only. It is not a Paper/Chunky server integration test and does not authorize enabling production world eviction.
