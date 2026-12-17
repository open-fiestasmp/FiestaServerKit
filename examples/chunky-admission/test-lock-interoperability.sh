#!/usr/bin/env bash
set -euo pipefail

example_dir=$(cd -- "$(dirname -- "$0")" && pwd)
tmp=$(mktemp -d)
java_pid=
cleanup() {
  if [[ -n "$java_pid" ]]; then
    kill "$java_pid" 2>/dev/null || true
    wait "$java_pid" 2>/dev/null || true
  fi
  rm -rf -- "$tmp"
}
trap cleanup EXIT

state="$tmp/state"
classes="$tmp/classes"
mkdir -p "$classes"
javac -d "$classes" "$example_dir/AdmissionLockProbe.java"

python3 "$example_dir/fiesta-chunky-admission.py" hold "$state" --reason test
[[ $(java -cp "$classes" AdmissionLockProbe check "$state") == held ]]
python3 "$example_dir/fiesta-chunky-admission.py" release "$state"
[[ $(java -cp "$classes" AdmissionLockProbe check "$state") == released ]]

ready="$tmp/ready"
release="$tmp/release"
java -cp "$classes" AdmissionLockProbe hold "$state" "$ready" "$release" &
java_pid=$!
for _ in $(seq 1 100); do
  [[ -f "$ready" ]] && break
  sleep 0.02
done
[[ -f "$ready" ]]
set +e
timeout --signal=KILL 0.25s python3 "$example_dir/fiesta-chunky-admission.py" hold "$state" --reason reverse-test
helper_status=$?
set -e
[[ "$helper_status" -eq 124 ]]
[[ ! -e "$state" ]]
touch "$release"
wait "$java_pid"
java_pid=
python3 "$example_dir/fiesta-chunky-admission.py" hold "$state" --reason reverse-test
[[ $(java -cp "$classes" AdmissionLockProbe check "$state") == held ]]

python3 "$example_dir/fiesta-chunky-admission.py" release "$state"
echo "Python fcntl and Java FileChannel serialize gate updates in both directions."
