#!/usr/bin/env bats

TEST_DIR="$(pwd)/docker_run_git_mount_success"
MAKEFILE="$(cd ../.. && pwd)/Makefile"

# Put a fake docker on the PATH that records its arguments, and create a git
# repository with a worktree.
function setup() {
rm -rf "$TEST_DIR"
mkdir -p "$TEST_DIR/bin"

cat > "$TEST_DIR/bin/docker" <<"EOF"
#!/bin/bash
case "$1" in
  --version) echo "Docker version 0.0.0" ;;
  image) ;;
  run) printf '%s\n' "$@" > "$DOCKER_ARGS_FILE" ;;
esac
EOF
chmod +x "$TEST_DIR/bin/docker"

git init -q "$TEST_DIR/repo"
git -C "$TEST_DIR/repo" -c user.name=bats -c user.email=bats@example.invalid commit -q --allow-empty -m init
git -C "$TEST_DIR/repo" worktree add -q "$TEST_DIR/worktree"
}

@test "docker/run: mounts the git directory of a worktree at the same path" {
  export PATH="$TEST_DIR/bin:$PATH"
  export DOCKER_ARGS_FILE="$TEST_DIR/args"
  common_dir="$(git -C "$TEST_DIR/worktree" rev-parse --path-format=absolute --git-common-dir)"

  run make -C "$TEST_DIR/worktree" -f "$MAKEFILE" docker/run target=help
  [ "$status" -eq 0 ]

  grep -qx -- "$common_dir/:$common_dir/" "$DOCKER_ARGS_FILE"
}

@test "docker/run: adds no git mount in a plain clone" {
  export PATH="$TEST_DIR/bin:$PATH"
  export DOCKER_ARGS_FILE="$TEST_DIR/args"

  run make -C "$TEST_DIR/repo" -f "$MAKEFILE" docker/run target=help
  [ "$status" -eq 0 ]

  ! grep -q -- "\.git/:" "$DOCKER_ARGS_FILE"
}

function teardown() {
  rm -rf "$TEST_DIR"
}
