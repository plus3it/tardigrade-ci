#!/usr/bin/env bats

TEST_DIR="$(pwd)/powershell_lint_failure"

function setup() {
  rm -rf "$TEST_DIR"
  working_dirs=("$TEST_DIR" "$TEST_DIR/nested")
  for working_dir in "${working_dirs[@]}"
  do
    mkdir -p "$working_dir"
    echo 'gci' > "$working_dir/test.ps1"
  done
}

@test "powershell/lint: failure" {
  run make powershell/lint
  [[ "$status" -eq 2 ]]
}

function teardown() {
  rm -rf "$TEST_DIR"
}
