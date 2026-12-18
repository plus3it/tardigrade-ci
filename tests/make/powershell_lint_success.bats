#!/usr/bin/env bats

TEST_DIR="$(pwd)/powershell_lint_success"

function setup() {
  rm -rf "$TEST_DIR"
  working_dirs=("$TEST_DIR" "$TEST_DIR/nested")
  for working_dir in "${working_dirs[@]}"
  do
    mkdir -p "$working_dir"
    echo 'Write-Output "Hello, world!"' > "$working_dir/test.ps1"
    cat <<'EOF' > "$working_dir/test.psm1"
function Get-Greeting {
  Write-Output "Hello"
}
EOF
    cat <<'EOF' > "$working_dir/test.psd1"
@{
  ModuleVersion = '1.0.0'
}
EOF
  done
}

@test "powershell/lint: success" {
  run make powershell/lint
  [[ "$status" -eq 0 ]]
}

function teardown() {
  rm -rf "$TEST_DIR"
}
