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

## Check a later snapshot's changed files

Once a base snapshot has passed the full ZIP check, use its recorded commit
to verify the changed Git blobs in a later snapshot without downloading the
whole world again.

```sh
python3 -B check_delta.py open-fiestasmp/world BASE_TAG NEW_TAG --base-commit BASE_COMMIT
```

The tool checks both tags again after downloading the changed blobs. Keep the
base verification result and its commit. This checks Git content, including
which files were removed, and does not verify the new ZIP's CRC or prove that
the snapshot can be restored.
