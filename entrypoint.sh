#!/bin/bash
set -eu -o pipefail

if [[ -e .git ]] && ! git rev-parse --git-dir > /dev/null; then
    echo "[entrypoint.sh]: ERROR: git cannot read the repository in $(pwd). For a git worktree, mount its git directory at the same path. Submodules, and worktrees created with relative paths, are not supported." >&2
    exit 1
fi

echo "[entrypoint.sh]: Running make ${*}"
make "$@"
