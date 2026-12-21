#!/usr/bin/env bats

TEST_DIR="$(pwd)/entrypoint_git_failure"
ENTRYPOINT="$(cd ../.. && pwd)/entrypoint.sh"

# Create a project whose .git file points to a git directory that does not
# exist, as in a worktree whose git directory is not mounted.
function setup() {
rm -rf "$TEST_DIR"
mkdir -p "$TEST_DIR"
printf 'gitdir: %s\n' "$TEST_DIR/missing/.git/worktrees/project" > "$TEST_DIR/.git"
printf 'ok:\n\t@echo ok\n' > "$TEST_DIR/Makefile"
}

@test "entrypoint.sh: fails when git cannot read the repository" {
  cd "$TEST_DIR"

  run "$ENTRYPOINT" ok
  [ "$status" -ne 0 ]
  [[ "$output" == *"git cannot read the repository"* ]]
}

@test "entrypoint.sh: runs make in a directory that is not a git repository" {
  rm "$TEST_DIR/.git"
  cd "$TEST_DIR"

  run "$ENTRYPOINT" ok
  [ "$status" -eq 0 ]
  [[ "$output" == *"ok"* ]]
}

function teardown() {
  cd "$BATS_TEST_DIRNAME"
  rm -rf "$TEST_DIR"
}
