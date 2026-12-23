# World snapshot verification

This checks a GitHub source ZIP as it streams from GitHub. It compares each
file with the tagged Git tree, checks CRCs and ZIP directory records, and
rejects missing, duplicate, unsafe or unsupported entries. It does not extract
the archive or modify the server.

Install Python 3.10 or newer, `curl` and the GitHub CLI. Authenticate `gh` if
the API requires it, then run from this directory.

```sh
python3 -B check.py open-fiestasmp/world snapshot-2026-12-18-1 --rate-mib 8
python3 -B -m unittest -v
```

The rate is in MiB/s and defaults to 8. Large worlds can take a long time to
download. Run one at a time and use `nice` and `ionice` on Linux if the host is
busy. The command prints the resolved commit, file count and archive size only
after a complete successful check. It fails if the tag changes during the
check. GitHub ZIPs with data descriptors or unsupported compression are
rejected.

This proves the downloaded ZIP matches the tagged Git objects. It does not
prove that a snapshot contains every live-world change, that Minecraft can
load every chunk, or that an entire restore was rehearsed. Test restoration in
a separate server directory before relying on a snapshot for recovery.

When restoring the maintenance world, check its enabled datapacks in
`level.dat`. A pack used by that world may be stored in the matching Overworld
snapshot. Restore the required pack into the maintenance world's `datapacks`
directory and check the startup log for missing-pack warnings.

For unstable connections, add `--reconnect` to the full check. The reader
reconnects with bounded retries, pins the response ETag and verifies the SHA-256
of the already-read prefix before continuing. GitHub may ignore range requests,
so a reconnect can download the entire prefix again. The rate limit also applies
to replayed bytes. A changed response or prefix stops verification. This only
recovers within the running process. Restarting the command begins a new check.
The stream reader also accepts an optional resource-check callback when used
from Python. A pause leaves the connection open, so it does not force another
prefix replay. A network timeout still reconnects and verifies the prefix.

```sh
python3 -B check.py open-fiestasmp/world snapshot-2026-12-18-1 --rate-mib 4 --reconnect
```

## Check a later snapshot's changed files

Once a base snapshot has passed a full archive and Git-tree check, use its
recorded commit to verify changed Git blobs without downloading the whole
world again.

```sh
python3 -B check_delta.py open-fiestasmp/world BASE_TAG NEW_TAG --base-commit BASE_COMMIT
python3 -B check_delta.py open-fiestasmp/world BASE_TAG NEW_TAG --base-commit BASE_COMMIT --checkpoint progress.json --rate-mib 8
```

The tool checks both tags again after downloading the changed blobs. Keep the
base verification result and its commit. This checks Git content, including
which files were removed, and does not verify the new ZIP's CRC or prove that
the snapshot can be restored.

The optional checkpoint lets an interrupted run resume. Keep it in a trusted
local directory because completed hashes are reused. It is bound to both
resolved commits and tags. The rate limits aggregate download throughput
across workers. Stop the check if live server load makes it unsafe.
