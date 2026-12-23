## tardigrade-ci Change Log

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](http://keepachangelog.com/) and this project adheres to [Semantic Versioning](http://semver.org/).

### [0.36.0](https://github.com/plus3it/tardigrade-ci/releases/tag/0.36.0)

**Released**: 2026.12.23

**Summary**:

* Removes LocalStack. The mock stack now runs the `motoserver/moto` image, at the version pinned in `Dockerfile.tools`, in a container named `mockstack` on port 4615. It no longer installs moto into a LocalStack container at startup. Port 4566 is no longer published, and the compose file is now `docker-compose-mockstack.yml`, so a repository that sets `TERRAFORM_PYTEST_DIR` to its own directory must provide that file ([#1629](https://github.com/plus3it/tardigrade-ci/pull/1629))
* Removes the `--use-localstack` pytest option and the `USE_LOCALSTACK` make variable. Passing `--use-localstack` in `PYTEST_ARGS` now fails as an unrecognized argument, and `USE_LOCALSTACK` has no effect ([#1629](https://github.com/plus3it/tardigrade-ci/pull/1629))
* Points every service the installed AWS provider supports at the mock stack. After `terraform init`, the tests read the endpoint keys from `terraform providers schema -json`, replacing a fixed list of 188 services that left services such as bedrock, s3tables, and vpclattice unmocked ([#1629](https://github.com/plus3it/tardigrade-ci/pull/1629))
* Documents moto server as the only mock stack in `INTEGRATION_TESTING.md`, `AGENTS.md`, and the `terraform-module` profile. The profile now tells agents to remove `USE_LOCALSTACK` and `ONLY_MOTO` from Makefiles ([#1629](https://github.com/plus3it/tardigrade-ci/pull/1629))
* Adds a "Testing against real AWS" section to `INTEGRATION_TESTING.md` for `--nomock`, covering cleanup and which credentials reach the container, and replaces its Travis example with the actions-workflows `test.yml` call ([#1629](https://github.com/plus3it/tardigrade-ci/pull/1629))

### [0.35.0](https://github.com/plus3it/tardigrade-ci/releases/tag/0.35.0)

**Released**: 2026.12.21

**Summary**:

* Fixes `make docker/run` in a git worktree. A worktree's git directory is outside the project directory, so git failed in the container and lint targets checked every file instead of the files git tracks. `docker/run` now mounts that git directory at the same path ([#1628](https://github.com/plus3it/tardigrade-ci/pull/1628))
* Makes the container's `entrypoint.sh` fail with an error when the project has a `.git` that git cannot read, instead of running the target with empty file lists. Running `make docker/run` from a submodule, or from a worktree created with relative paths, now fails with this error ([#1628](https://github.com/plus3it/tardigrade-ci/pull/1628))
* Adds a Worktrees section to the shared agent instructions: do each task in its own git worktree (including subagents or parallel workers that edit files), create it outside the clone, and the limits of `make docker/run`, the mock stack, and the `tardigrade-ci/` clone in worktrees ([#1628](https://github.com/plus3it/tardigrade-ci/pull/1628))
* Adds the required workflow names to the `salt-formula` profile: `Run salt tests` for `test.yml` and `Run terrafirm integration tests` for `integration.yml`, because the CodeBuild webhooks start the Windows and terrafirm jobs only for those names ([#1628](https://github.com/plus3it/tardigrade-ci/pull/1628))
* Updates tool versions:
    * black 26.12.0 ([#1622](https://github.com/plus3it/tardigrade-ci/pull/1622))
    * cfn-lint 1.63.0 ([#1624](https://github.com/plus3it/tardigrade-ci/pull/1624))
    * moto 5.2.7 ([#1621](https://github.com/plus3it/tardigrade-ci/pull/1621))
    * pylint 4.2.0 ([#1623](https://github.com/plus3it/tardigrade-ci/pull/1623))
    * rclone 1.76.1 ([#1625](https://github.com/plus3it/tardigrade-ci/pull/1625))
    * shellcheck 0.12.0 ([#1620](https://github.com/plus3it/tardigrade-ci/pull/1620))
    * terraform 1.17.3 ([#1619](https://github.com/plus3it/tardigrade-ci/pull/1619))
    * yq 4.55.1 ([#1626](https://github.com/plus3it/tardigrade-ci/pull/1626))

### [0.34.0](https://github.com/plus3it/tardigrade-ci/releases/tag/0.34.0)

**Released**: 2026.12.04

**Summary**:

* Corrects the `salt-formula` profile, which said the test jobs apply states. The jobs render each state and run it with `mock=True`, so passing tests do not show that a state works on the target OS ([#1616](https://github.com/plus3it/tardigrade-ci/pull/1616))
* Explains the test requirements files in the `salt-formula` profile: `tests/requirements.txt` and `tests/requirements-el<N>.txt` list OS packages that the Linux job installs with `yum`, and `salt-python-requirements-files` lists files of Python packages installed with `salt-pip` ([#1616](https://github.com/plus3it/tardigrade-ci/pull/1616))
* Adds a Parameters section to the `salt-formula` profile for template-formula layouts: how `map.jinja` layers `mapdata`, reading settings from `mapdata` instead of `salt['pillar.get']`, and putting defaults in `parameters/defaults.yaml` ([#1616](https://github.com/plus3it/tardigrade-ci/pull/1616))
* Changes the table delimiter rows that `make docs/generate` writes, because terraform-docs 0.25.1 adds spaces (`| ---- |`). `make docs/lint` fails on READMEs generated by terraform-docs 0.20.0 until `make docs/generate` updates them ([#1601](https://github.com/plus3it/tardigrade-ci/pull/1601))
* Updates tool versions:
    * cfn-lint 1.61.0 ([#1612](https://github.com/plus3it/tardigrade-ci/pull/1612))
    * moto 5.2.6 ([#1609](https://github.com/plus3it/tardigrade-ci/pull/1609))
    * packer 1.16.3 ([#1617](https://github.com/plus3it/tardigrade-ci/pull/1617))
    * pylint 4.1.5 ([#1618](https://github.com/plus3it/tardigrade-ci/pull/1618))
    * terraform 1.17.2 ([#1608](https://github.com/plus3it/tardigrade-ci/pull/1608))
    * terraform-docs 0.25.1 ([#1601](https://github.com/plus3it/tardigrade-ci/pull/1601))
    * tftest 2.0.0 ([#1611](https://github.com/plus3it/tardigrade-ci/pull/1611))

### [0.33.2](https://github.com/plus3it/tardigrade-ci/releases/tag/0.33.2)

**Released**: 2026.11.12

**Summary**:

* Pins pytest in one place, the root `requirements.txt`, and uses it as a constraint for `make pytest/install` and `make pylint-pytest/install`, so `python/lint` no longer installs pytest 9.2.0 alongside pylint-pytest 1.1.9.post1, which crashes pylint with `'FixtureManager' object has no attribute '_arg2fixturedefs'` ([#1595](https://github.com/plus3it/tardigrade-ci/pull/1595))

### [0.33.1](https://github.com/plus3it/tardigrade-ci/releases/tag/0.33.1)

**Released**: 2026.11.12

**Summary**:

* Stops `make docker/run` from putting the value of `GITHUB_ACCESS_TOKEN` on the `docker run` command line, where any local process could read it from the process list and `docker inspect` showed it. The variable is now passed by name only, and docker or podman read it from the environment ([#1597](https://github.com/plus3it/tardigrade-ci/pull/1597))

### [0.33.0](https://github.com/plus3it/tardigrade-ci/releases/tag/0.33.0)

**Released**: 2026.11.10

**Summary**:

* Expands the `terraform-module` profile with input and output design: one input object with `optional()` attributes named for the module's subject, cross-cutting inputs inside it, secrets in a separate `<subject>_secrets` input passed to write-only arguments, plural inputs keyed by `name`, `for_each` and `count` rules, whole-object outputs, `git::https://` module sources pinned to a tag, and the changes that need a major version bump ([#1596](https://github.com/plus3it/tardigrade-ci/pull/1596))
* Tells agents in the shared "Before you finish" step to put the CHANGELOG entry under a heading for the new version, copy the previous entry's date format, and write `PR link pending` instead of guessing a pull request number ([#1596](https://github.com/plus3it/tardigrade-ci/pull/1596))
* Lists in the tardigrade-ci `AGENTS.md` the public Terraform skill sources reviewed for the `terraform-module` profile ([#1596](https://github.com/plus3it/tardigrade-ci/pull/1596))

### [0.32.1](https://github.com/plus3it/tardigrade-ci/releases/tag/0.32.1)

**Released**: 2026.11.10

**Summary**:

* Tells agents not to change git configuration or choose a commit identity themselves, and to ask the user when a commit fails for lack of one, in the shared instructions ([#1590](https://github.com/plus3it/tardigrade-ci/pull/1590))
* Updates tool versions:
    * cfn-lint 1.59.0 ([#1592](https://github.com/plus3it/tardigrade-ci/pull/1592))
    * moto 5.2.5 ([#1593](https://github.com/plus3it/tardigrade-ci/pull/1593))
    * packer 1.16.2 ([#1588](https://github.com/plus3it/tardigrade-ci/pull/1588))
    * terraform 1.17.1 ([#1591](https://github.com/plus3it/tardigrade-ci/pull/1591))

### [0.32.0](https://github.com/plus3it/tardigrade-ci/releases/tag/0.32.0)

**Released**: 2026.10.29

**Summary**:

* Installs Python packages from `requirements-lint.txt` in the consumer repository, when the file exists, before `make python/lint` runs pylint. Set `PYTHON_LINT_REQUIREMENTS` to use a different path. This lets a consumer provide the third-party packages its Python files import, such as `boto3`, which was previously present only as a transitive dependency of cfn-lint ([#1585](https://github.com/plus3it/tardigrade-ci/pull/1585))

### [0.31.1](https://github.com/plus3it/tardigrade-ci/releases/tag/0.31.1)

**Released**: 2026.10.29

**Summary**:

* Tells agents to run `make init` to update the local `tardigrade-ci/` clone to the version pinned in the `Dockerfile`, and explains that a `tardigrade-ci` directory in a parent directory is used on purpose when developing tardigrade-ci, in both the shared instructions and the tardigrade-ci `AGENTS.md` ([#1584](https://github.com/plus3it/tardigrade-ci/pull/1584))

### [0.31.0](https://github.com/plus3it/tardigrade-ci/releases/tag/0.31.0)

**Released**: 2026.10.26

**Summary**:

* Extends `make agents/sync` for tardigrade deployments: when `AGENTS_PROFILE=tardigrade-deployment` and the file named by `TARDIGRADE_REF_FILE` (default `.github/workflows/dependabot_hack.yml`) contains `<project>@<tag>`, the sync also writes the template's `agents/procedures/*.md` from that tag to `.agents/plus3it/tardigrade/`; `TARDIGRADE_PATH` uses a local checkout and `TARDIGRADE_GIT_URL` overrides the clone URL and names the `<project>` to look for in the pin (its path without `.git`, for example `plus3it/tardigrade`), so the template can be hosted at a mirror ([#1583](https://github.com/plus3it/tardigrade-ci/pull/1583))
* `make agents/sync` fails before writing anything when the pinned tag cannot be downloaded or has no `agents/procedures/` ([#1583](https://github.com/plus3it/tardigrade-ci/pull/1583))
* Updates the `tardigrade-deployment` profile to point to the procedures ([#1583](https://github.com/plus3it/tardigrade-ci/pull/1583))
* Tells agents that Salt formulas are not versioned or released (and lets the shared "Before you finish" version-bump step defer to a profile that says so), and corrects the `salt-formula` profile against `ash-linux-formula`, `scap-formula`, `ash-windows-formula`, and `cribl-edge-formula` (test pillar paths, Windows-only formulas, `pillar.example.yml`, and how the integration workflow starts) ([#1583](https://github.com/plus3it/tardigrade-ci/pull/1583))
* Updates the shared agent instructions for repositories whose `.bumpversion.cfg` or `release.yml` differs from the usual setup, and tells agents that `.tardigrade-ci` and `tardigrade-ci/` are bootstrap files to leave alone and that `make help` lists custom targets ([#1583](https://github.com/plus3it/tardigrade-ci/pull/1583))
* Tells agents to report to the user when the instructions don't match the repository, and where the fix belongs ([#1583](https://github.com/plus3it/tardigrade-ci/pull/1583))
* Updates the `terraform-module` profile: Terraform and provider versions belong only in `versions.tf`, `moved` blocks belong only in `migrations.tf`, and modules may have Python tests or disable the mock stack ([#1583](https://github.com/plus3it/tardigrade-ci/pull/1583))
* Updates the `salt-formula` profile: some formulas add their own jobs to `test.yml` ([#1583](https://github.com/plus3it/tardigrade-ci/pull/1583))

### [0.30.0](https://github.com/plus3it/tardigrade-ci/releases/tag/0.30.0)

**Released**: 2026.10.26

**Summary**:

* Adds `agents/` with shared agent instructions and per-repository-type profiles (terraform-module, tardigrade-deployment, salt-formula) ([#1581](https://github.com/plus3it/tardigrade-ci/pull/1581))
* Adds `make agents/sync`, which writes `.agents/plus3it/AGENTS.md` from the pinned tardigrade-ci version; consumers choose a profile with `AGENTS_PROFILE` ([#1581](https://github.com/plus3it/tardigrade-ci/pull/1581))
* Adds `AGENTS.md` with instructions for developing tardigrade-ci ([#1581](https://github.com/plus3it/tardigrade-ci/pull/1581))
* Documents moto as the default mock AWS stack in `INTEGRATION_TESTING.md` (`USE_LOCALSTACK` replaces the obsolete `ONLY_MOTO`) ([#1581](https://github.com/plus3it/tardigrade-ci/pull/1581))
* Updates the semver pattern to match an optional `.post` release marker, needed for pylint-pytest 1.1.9.post1 ([#1573](https://github.com/plus3it/tardigrade-ci/pull/1573))
* Adjusts `ec/install` for the new editorconfig-checker image and build packaging ([#1554](https://github.com/plus3it/tardigrade-ci/pull/1554))
* Updates tool versions:
    * bats 1.14.0 ([#1530](https://github.com/plus3it/tardigrade-ci/pull/1530))
    * black 26.10.1 ([#1578](https://github.com/plus3it/tardigrade-ci/pull/1578))
    * cfn-lint 1.57.2 ([#1580](https://github.com/plus3it/tardigrade-ci/pull/1580))
    * editorconfig-checker 4.0.1 ([#1554](https://github.com/plus3it/tardigrade-ci/pull/1554))
    * golang 1.27 ([#1546](https://github.com/plus3it/tardigrade-ci/pull/1546))
    * moto 5.2.4 ([#1576](https://github.com/plus3it/tardigrade-ci/pull/1576))
    * packer 1.16.1 ([#1563](https://github.com/plus3it/tardigrade-ci/pull/1563))
    * pylint 4.1.3 ([#1579](https://github.com/plus3it/tardigrade-ci/pull/1579))
    * pylint-pytest 1.1.9.post1 ([#1573](https://github.com/plus3it/tardigrade-ci/pull/1573))
    * pytest 9.1.1 ([#1513](https://github.com/plus3it/tardigrade-ci/pull/1513))
    * python-hcl2 8.1.4 ([#1562](https://github.com/plus3it/tardigrade-ci/pull/1562))
    * rclone 1.75.2 ([#1577](https://github.com/plus3it/tardigrade-ci/pull/1577))
    * terraform 1.16.6 ([#1582](https://github.com/plus3it/tardigrade-ci/pull/1582))
    * tftest 1.8.8 ([#1521](https://github.com/plus3it/tardigrade-ci/pull/1521))
    * yq 4.54.1 ([#1567](https://github.com/plus3it/tardigrade-ci/pull/1567))

### [0.29.6](https://github.com/plus3it/tardigrade-ci/releases/tag/0.29.6)

**Released**: 2026.05.12

**Summary**:

* Adjusts hcl2 usage to restore map keys for indexing and lookups

### [0.29.5](https://github.com/plus3it/tardigrade-ci/releases/tag/0.29.5)

**Released**: 2026.05.11

**Summary**:

* Merge mock aws provider config into all discovered aws provider
* Map podman userns to container user 1001
* Updates tool versions:
    * cfn-lint 1.50.1
    * moto 5.2.0
    * packer 1.15.3
    * python-hcl2 8.1.2
    * rclone 1.74.0
    * terraform 1.15.2
    * yq 4.53.2


### [0.29.4](https://github.com/plus3it/tardigrade-ci/releases/tag/0.29.4)

**Released**: 2026.04.15

**Summary**:

* Uses metadata embedded in uv release to get latest available python versions
* Updates tool versions:
    * pytest 9.0.3
    * python-hcl2 8.1.1
    * rclone 1.73.4

### [0.29.3](https://github.com/plus3it/tardigrade-ci/releases/tag/0.29.3)

**Released**: 2026.04.07

**Summary**:

* Reads tool versions from mise.toml instead of dependabot hack
* Updates tool versions:
    * cfn-lint 1.48.1
    * tftest 1.8.7
    * uv 0.11.3

### [0.29.2](https://github.com/plus3it/tardigrade-ci/releases/tag/0.29.2)

**Released**: 2026.04.03

**Summary**:

* Uses the same UID as the GHA runner, which fixes permissions issues when running
  in GitHub Actions. Ideally, GHA would use userns-remap, but it does not, and
  reconfiguring it for every project and every action is not viable.

### [0.29.1](https://github.com/plus3it/tardigrade-ci/releases/tag/0.29.1)

**Released**: 2026.04.01

**Summary**:

* Pulls or builds image if not present in docker local storage

### [0.29.0](https://github.com/plus3it/tardigrade-ci/releases/tag/0.29.0)

**Released**: 2026.03.30

**Summary**:

* Uses uv to provide python versions
* Removes fixuid from entrypoint
* Relies on docker userns-remap to manage permissions for bindmount (or use podman)
* Removes pyenv and its dev dependencies, reducing image size significantly
* Updates tool versions:
    * black 26.3.1
    * cfn-lint 1.47.1
    * localstack 4.14.0
    * moto 5.1.22
    * packer 1.15.1
    * pylint 4.0.5
    * python 3.12.13
    * python 3.13.12 (global default)
    * python 3.14.3
    * rclone 1.73.3
    * terragrunt 0.99.5
    * uv 0.11.2
    * yq 4.52.5

### [0.28.7](https://github.com/plus3it/tardigrade-ci/releases/tag/0.28.7)

**Released**: 2026.02.24

**Summary**:

* Updates mockstack/clean with explicit format for docker/podman compatiblity
* Updates tool versions:
    * black 26.1.0
    * cfn-lint 1.44.0
    * editorconfig-checker 3.6.1
    * golang 1.26.0
    * localstack 4.13.1
    * moto 5.1.21
    * packer 1.15.0
    * python 3.13.12
    * rclone 1.73.1
    * terraform 1.14.5
    * terragrunt 0.99.4
    * yamllint 1.38.0
    * yq 4.52.4

### [0.28.6](https://github.com/plus3it/tardigrade-ci/releases/tag/0.28.6)

**Released**: 2026.01.05

**Summary**:

* Updates tool versions:
    * moto 5.1.19
    * terragrunt 0.97.0

### [0.28.5](https://github.com/plus3it/tardigrade-ci/releases/tag/0.28.5)

**Released**: 2025.12.24

**Summary**:

* Reverts python to 3.13.11 for compatibility with cfn-lint and implicit dependency
  on serverless-application-model, see https://github.com/aws/serverless-application-model/issues/3831
* Updates tool versions:
    * black 25.12.0
    * cfn-lint 1.43.1
    * editorconfig-checker 3.6.0
    * golang 1.25.5
    * localstack 4.12.0
    * moto 5.1.18
    * packer 1.14.3
    * pylint 4.0.4
    * pytest 9.0.2
    * python 3.13.11
    * rclone 1.72.0
    * terraform 1.14.3
    * terragrunt 0.96.1
    * yq 4.50.1

### [0.28.4](https://github.com/plus3it/tardigrade-ci/releases/tag/0.28.4)

**Released**: 2025.11.21

**Summary**:

* Adds support for any Dockerfile hosts in version logic
* Updates tool versions:
    * bats 1.13.0
    * black 25.11.0
    * cfn-lint 1.40.4
    * golang 1.25.4
    * localstack 4.10.0
    * moto 5.1.16
    * pylint 4.0.3
    * pytest 9.0.0
    * rclone 1.71.2
    * terraform 1.13.5
    * terragrunt 0.93.10
    * yq 4.48.2

### [0.28.3](https://github.com/plus3it/tardigrade-ci/releases/tag/0.28.3)

**Released**: 2025.10.24

**Summary**:

* Removes deprecated pylint config option

### [0.28.2](https://github.com/plus3it/tardigrade-ci/releases/tag/0.28.2)

**Released**: 2025.10.24

**Summary**:

* Enables tf plugin cache inside docker image to reduce disk usage

### [0.28.1](https://github.com/plus3it/tardigrade-ci/releases/tag/0.28.1)

**Released**: 2025.10.22

**Summary**:

* Updates tool versions:
    * black 25.9.0
    * cfn-lint 1.40.2
    * editorconfig-checker 3.4.1
    * golang 1.25.3
    * localstack 4.9.2
    * moto 5.1.15
    * packer 1.14.2
    * pylint 4.0.1
    * pytest 8.4.2
    * python 3.12.12
    * python 3.14.0
    * rclone 1.71.1
    * shellcheck 0.11.0
    * terraform 1.13.4
    * terragrunt 0.91.2
    * yq 4.48.1

### [0.28.0](https://github.com/plus3it/tardigrade-ci/releases/tag/0.28.0)

**Released**: 2025.07.28

**Summary**:

* Prefers moto server instead of localstack. May continue to use localstack via
  the USE_LOCALSTACK env in the Makefile

* Updates tool versions:
    * moto 5.1.9
    * python-hcl2 7.3.1
    * yq 4.47.1

### [0.27.1](https://github.com/plus3it/tardigrade-ci/releases/tag/0.27.1)

**Released**: 2025.07.23

**Summary**:

* Removes aws service endpoints to match v6 of aws provider

* Updates tool versions:
    * bats 1.12.0
    * cfn-lint 1.38.0
    * golang 1.24.5
    * localstack 4.6.0
    * moto 5.1.8
    * packer 1.13.1
    * pytest 8.4.1
    * python 3.12.11
    * python 3.13.5
    * python-hcl2 7.2.1
    * rclone 1.70.3
    * terragrunt 0.83.2
    * terraform 1.12.2
    * yq 4.46.1

### [0.27.0](https://github.com/plus3it/tardigrade-ci/releases/tag/0.27.0)

**Released**: 2025.05.14

**Summary**:

* Uses github actions instead of travis-ci
* Publishes container image to both dockerhub and ghcr.io
* Uses docker secret instead of build-arg to set GITHUB_ACCESS_TOKEN

* Updates tool versions:
    * cfn-lint 1.35.1
    * editorconfig-checker 3.3.0
    * golang 1.24.3
    * localstack 4.4.0
    * terragrunt 0.78.2
    * yq 4.45.4

### [0.26.2](https://github.com/plus3it/tardigrade-ci/releases/tag/0.26.2)

**Released**: 2025.05.05

**Summary**:

* Prefers virtual env binaries if VIRTUAL_ENV is set

* Updates tool versions:
    * cfn-lint 1.34.2
    * editorconfig-checker 3.2.1
    * localstack 4.3.0
    * golang 1.24.2
    * moto 5.1.4
    * pylint 3.3.7
    * pytest 8.3.5
    * python 3.13.3
    * python-hcl2 7.2.0
    * rclone 1.69.2
    * terraform 1.11.4
    * terragrunt 0.78.0
    * terraform-docs 0.20.0
    * yamllint 1.37.1
    * yq 4.45.2

### [0.26.1](https://github.com/plus3it/tardigrade-ci/releases/tag/0.26.1)

**Released**: 2025.02.18

**Summary**:

* Pins version of moto server, with option for caller to override pin

* Updates tool versions:
    * black 25.1.0
    * cfn-lint 1.25.1
    * editorconfig-checker 3.2.0
    * golang 1.24.0
    * localstack 4.1.1
    * packer 1.12.0
    * pylint 3.3.4
    * python 3.13.2
    * python-hcl2 6.1.1
    * rclone 1.69.1
    * terraform 1.10.5
    * terragrunt 0.73.6
    * yq 4.45.1

### [0.26.0](https://github.com/plus3it/tardigrade-ci/releases/tag/0.26.0)

**Released**: 2024.12.30

**Summary**:

* Adds targets to manage python3.12
* Install python3.12 in tardigrade-ci image
* Deprecates and removes python3.8 support

* Updates tool versions:
    * bats 1.11.1
    * black 24.10.0
    * cfn-lint 1.22.2
    * golang 1.23.4
    * localstack 4.0.3
    * pylint 3.3.2
    * pytest 8.3.4
    * python 3.12.8
    * python 3.13.1
    * python-hcl2 5.1.1
    * rclone 1.68.2
    * terraform 1.10.3
    * terraform-docs 0.19.0
    * terragrunt 0.69.13
    * yq 4.44.6

### [0.25.3](https://github.com/plus3it/tardigrade-ci/releases/tag/0.25.3)

**Released**: 2024.08.07

**Summary**:

* Restores docker.sock volume for docker-in-docker support

### [0.25.2](https://github.com/plus3it/tardigrade-ci/releases/tag/0.25.2)

**Released**: 2024.08.06

**Summary**:

* Corrects pip syntax for installing moto server

### [0.25.1](https://github.com/plus3it/tardigrade-ci/releases/tag/0.25.1)

**Released**: 2024.08.06

**Summary**:

* Ensures moto 5 and its dependencies are installed in localstack container

* Updates tool versions:
    * black 24.8.0
    * cfn-lint 1.9.5
    * editorconfig-checker 3.0.3
    * golang 1.22.5
    * localstack 3.6.0
    * packer 1.11.2
    * pylint 3.2.6
    * pytest 8.3.2
    * python 3.12.4
    * terraform 1.9.3
    * terragrunt 0.66.1

### [0.25.0](https://github.com/plus3it/tardigrade-ci/releases/tag/0.25.0)

**Released**: 2024.07.02

**Summary**:

* Adds `retry` macro
* Provides new target for installing python dependencies from requirements file,
  `install/pip_requirements/<path-to-requirements-file>`
* Uses `.terraform-doc.yml` to configure terraform-docs, and provides a default
  config file. Uses `TFDOCS_CONFIG` to supply a non-default config.
* Updates base image from buster to bookworm

* Updates tool versions:
    * bats 1.11.0
    * black 24.4.2
    * cfn-lint 1.4.2
    * editorconfig-checker 3.0.1
    * golang 1.20.14
    * jq 1.7.1
    * localstack 3.5.0
    * packer 1.11.0
    * pylint 3.2.5
    * pylint-pytest 1.1.8
    * pytest 8.2.2
    * python 3.8.19
    * python 3.11.8
    * python-hcl2 4.3.4
    * rclone 1.67.0
    * shellcheck 0.10.0
    * terraform 1.9.0
    * terraform-docs 0.18.0
    * terragrunt 0.59.6
    * yamllint 1.35.1
    * yq 4.44.2

### [0.24.15](https://github.com/plus3it/tardigrade-ci/releases/tag/0.24.15)

**Released**: 2023.12.1

**Summary**:

* Removes unused terratest configs and dependencies

* Updates tool versions:
    * black 23.11.0
    * localstack 3.0.1
    * pylint-pytest 1.1.6
    * rclone 1.65.0
    * terraform 1.6.4
    * terragrunt 0.53.6
    * yamllint 1.33.0
    * yq 4.40.3

### [0.24.14](https://github.com/plus3it/tardigrade-ci/releases/tag/0.24.14)

**Released**: 2023.11.09

**Summary**:

* Add `docker/run/%` target

* Updates tool versions:
    * black 23.10.1
    * cfn-lint 0.82.2
    * editorconfig 2.7.2
    * jq 1.7
    * localstack 2.3.2
    * pylint 3.0.2
    * pylint-pytest 1.1.3
    * pytest 7.4.3
    * rclone 1.64.2
    * terragrunt 0.53.2
    * terraform 1.6.3
    * terratest 0.46.6
    * tftest 1.8.5

### [0.24.13](https://github.com/plus3it/tardigrade-ci/releases/tag/0.24.13)

**Released**: 2023.09.07

**Summary**:

* Updates method to start moto server, also ensuring script exits on failure

### [0.24.12](https://github.com/plus3it/tardigrade-ci/releases/tag/0.24.12)

**Released**: 2023.09.06

**Summary**:

* Selects/enables global and python38 versions in docker image
* Adds `pr` target that is an alias for the `pullrequest` target

* Updates tool versions:
    * cfn-lint 0.79.8
    * editorconfig 2.7.1
    * pytest 7.4.1
    * python 3.8.18
    * terragrunt 0.50.12
    * terraform 1.5.6

### [0.24.11](https://github.com/plus3it/tardigrade-ci/releases/tag/0.24.11)

**Released**: 2023.08.22

**Summary**:

* Removes deprecated custom endpoints used in tests

* Updates tool versions:
    * cfn-lint 0.79.7
    * fixuid v0.6.0
    * terragrunt v0.50.4
    * packer 1.9.4

### [0.24.10](https://github.com/plus3it/tardigrade-ci/releases/tag/0.24.9)

**Released**: 2023.08.17

**Summary**:

* Add new makefile target 'pullrequest' to run formatters, lint and documentation in one call

* Updates tool versions:
    * cfn-lint 0.79.6
    * pylint 2.17.5
    * terraform 1.5.5
    * terragrunt v0.49.1
    * terratest v0.43.12
    * yq 4.35.1


### [0.24.9](https://github.com/plus3it/tardigrade-ci/releases/tag/0.24.9)

**Released**: 2023.07.21

**Summary**:

* Adds dedicated target for selecting python version, removes global python selection
  from python install

### [0.24.8](https://github.com/plus3it/tardigrade-ci/releases/tag/0.24.8)

**Released**: 2023.07.21

**Summary**:

* Removed docker-compose v1 the project, replacing with `docker compose` v2
* Python version is being restored to the latest stable version, 3.11.4

* Updates tool versions:
    * bats v1.10.0
    * black 23.7.0
    * cfn-lint 0.78.1
    * golang 1.20.5-buster
    * pytest 7.4.0
    * python 3.8.17
    * python 3.11.4-buster
    * rclone 1.63.0
    * terraform 1.5.3
    * terragrunt v0.48.1
    * terratest v0.43.8
    * yq 4.34.2


### [0.24.7](https://github.com/plus3it/tardigrade-ci/releases/tag/0.24.7)

**Released**: 2023.06.06

**Summary**:

* Adds general target for installing any python version using pyenv, `install/pyenv/%`
* Adds `yamllint` to container image and lints yaml as part of `lint` target

* Updates tool versions:
    * black 23.3.0
    * cfn-lint 0.77.6
    * golang 1.20.4
    * localstack 2.1.0
    * packer 1.9.1
    * pylint 2.17.4
    * pytest 7.3.1
    * python 3.12.0b1
    * python-hcl2 4.3.2
    * rclone 1.62.2
    * terraform 1.4.6
    * terragrunt 0.46.1
    * terratest 0.43.0
    * tftest 1.8.4
    * yamllint 1.32.0
    * yq 4.34.1

### [0.24.6](https://github.com/plus3it/tardigrade-ci/releases/tag/0.24.6)

**Released**: 2023.02.15

**Summary**:

* Updates .pylintrc to specify module name for overgeneral-exceptions

* Updates tool versions:
    * bats 1.9.0
    * cfn-lint 0.73.2
    * editorconfig-checker 2.7.0
    * golang 1.20.1
    * localstack 1.4.0
    * packer 1.8.6
    * pylint 2.16.2
    * python 3.12.0a5
    * terraform 1.3.9
    * terratest 0.41.11
    * tftest==1.8.2
    * yq 4.31.1

### [0.24.5](https://github.com/plus3it/tardigrade-ci/releases/tag/0.24.5)

**Released**: 2023.02.10

**Summary**:

* Updates shebang in mockstack startup script so moto server is started properly,
  and listening for connections

* Updates tool versions:
    * black 23.1.0
    * golang 1.20.0
    * pylint 2.16.1
    * terragrunt 0.43.2
    * terratest 0.41.10

### 0.24.4

**Released**: 2023.02.02

**Commit Delta**: [Change from 0.24.3 release](https://github.com/plus3it/tardigrade-ci/compare/0.24.3..0.24.4)

**Summary**:

* Adds tftest target to makefile for dependency support

* Updates tool versions:
    * cfn-lint 0.72.10
    * golang 1.19.5
    * pydocstyle 6.3.0
    * pylint 2.15.10
    * pytest 7.2.1
    * python 3.12.0a4
    * python-hcl2 4.3.0
    * terragrunt 0.43.0
    * terratest 0.41.9
    * yamllint 1.29.0
    * yq 4.30.8

### 0.24.3

**Released**: 2023.01.12

**Commit Delta**: [Change from 0.24.2 release](https://github.com/plus3it/tardigrade-ci/compare/0.24.2..0.24.3)

**Summary**:

* Updates mockstack tf provider config with endpoints for all aws services
* Defaults to pytest verbose output so tf stdout is displayed in tests
* Addresses deprecation warnings in mock provider config
* Uses localstack 1.3 location for init scripts

* Updates tool versions:
    * black 22.12.0
    * cfn-lint 0.72.6
    * golang 1.19.4
    * localstack 1.3.1
    * packer 1.8.5
    * pydocstyle 6.2.3
    * pylint 2.15.9
    * python 3.8.16
    * python 3.12.0a3
    * python-hcl2 4.2.0
    * rclone 1.61.1
    * shellcheck 0.9.0
    * terraform 1.3.7
    * terragrunt 0.42.7
    * terratest 0.41.7
    * tftest 1.8.1
    * yq 4.30.6

### 0.24.2

**Released**: 2022.10.31

**Commit Delta**: [Change from 0.24.1 release](https://github.com/plus3it/tardigrade-ci/compare/0.24.1..0.24.2)

**Summary**:

* Adds github auth header to bats/install target

* Updates tool versions:
    * bats 1.8.2
    * cfn-lint 0.69.1
    * packer 1.8.4
    * pytest 7.2.0
    * python 3.12.0a1
    * terraform 1.3.3
    * terragrunt 0.39.2
    * yq 4.29.2

### 0.24.1

**Released**: 2022.10.18

**Commit Delta**: [Change from 0.24.0 release](https://github.com/plus3it/tardigrade-ci/compare/0.24.0..0.24.1)

**Summary**:

* Creates targets for installing python 3.8 and returning the expected version

* Updates tool versions:
    * python 3.11.0rc2

### 0.24.0

**Released**: 2022.10.17

**Commit Delta**: [Change from 0.23.2 release](https://github.com/plus3it/tardigrade-ci/compare/0.23.2..0.24.0)

**Summary**:

* Provides make target to install pyenv, and adds pyenv to docker image
* Uses pyenv to install Python 3.8 to the docker image
* Eliminates check whether to rebuild image, relying on docker change detection
* Uses specs bundled with cfn-lint

* Updates tool versions:
    * bats 1.8.0
    * black 22.10.0
    * cfn-lint 0.66.1
    * golang 1.19.2
    * localstack 1.2.0
    * pyenv (master)
    * pylint 2.15.3
    * python 3.8.15
    * rclone 1.59.2
    * terraform 1.3.2
    * terragrunt 0.39.1
    * tftest 1.7.4
    * yamllint 1.28.0
    * yq 4.28.1

### 0.23.2

**Released**: 2022.09.12

**Commit Delta**: [Change from 0.23.1 release](https://github.com/plus3it/tardigrade-ci/compare/0.23.1..0.23.2)

**Summary**:

* Creates target for each file in scope for docs lint and generate

* Updates tool versions:
    * black 22.8.0
    * cfn-lint 0.64.1
    * golang 1.19.1
    * pylint 2.15.2
    * pytest 7.1.3
    * python 3.10.7
    * terraform 1.2.9
    * terragrunt 0.38.9
    * terratest 0.40.22
    * yq 4.27.5

### 0.23.1

**Released**: 2022.09.09

**Commit Delta**: [Change from 0.23.0 release](https://github.com/plus3it/tardigrade-ci/compare/0.23.0..0.23.1)

**Summary**:

* Adds a newline to all makedown files if one does not exist.  Runs terraform-docs on all Terraform files in the root and modules directories.  This fixes a bug with the previous version that would not run terraform-docs on modules directories if a Terraform files did not exist at the root level.

### 0.23.0

**Released**: 2022.09.07

**Commit Delta**: [Change from 0.22.0 release](https://github.com/plus3it/tardigrade-ci/compare/0.22.0..0.23.0)

**Summary**:

* Adds a newline to the end of a README.md file if one does not exist.

* Updates tool versions:
    * cfn-lint 0.61.5
    * localstack 1.1.0
    * terragrunt 0.38.7
    * terratest 0.40.21
    * yq 4.27.3

### 0.22.0

**Released**: 2022.08.23

**Commit Delta**: [Change from 0.21.9 release](https://github.com/plus3it/tardigrade-ci/compare/0.21.9..0.22.0)

**Summary**:

* Replaces all "find" logic with `git ls-files` to honor `.gitignore` by default
    * Patterns for FIND_EXCLUDES will now need to be based on the git pathspec (e.g. `':!:*/.terraform/*'`), instead of `find`. See also, <https://git-scm.com/docs/gitglossary#Documentation/gitglossary.txt-aiddefpathspecapathspec>
    * ECLINT_FILES now takes the command that returns the files, and not the list of files
    * All FIND_* variables can now be overriden by providing the command that returns the files

* Updates tool versions:
    * cfn-lint 0.61.5
    * golang 1.19.0
    * localstack 1.0.4
    * packer 1.8.3
    * pylint 2.14.5
    * python 3.10.6
    * rclone 1.59.1
    * terraform 1.2.7
    * terragrunt 0.38.7
    * terratest 0.40.19
    * tftest 1.7.1
    * yq 4.27.2

### 0.21.9

**Released**: 2022.07.14

**Commit Delta**: [Change from 0.21.8 release](https://github.com/plus3it/tardigrade-ci/compare/0.21.8..0.21.9)

**Summary**:

* Exports all variables that support overrides using `?=`
* Marks make macros as unexported, fixing .EXPORT_ALL_VARIABLES

* Updates tool versions:
    * black 22.6.0
    * cfn-lint 0.61.2
    * localstack 0.14.5
    * pylint 2.14.4
    * rclone 1.59.0
    * terraform 1.2.4
    * terragrunt 0.38.4
    * yamllint 1.27.1

### 0.21.8

**Released**: 2022.06.28

**Commit Delta**: [Change from 0.21.7 release](https://github.com/plus3it/tardigrade-ci/compare/0.21.7..0.21.8)

**Summary**:

* Avoids warnings about deleted pylint checks
* Defaults to node/install to version 16

* Updates tool versions:
    * cfn-lint 0.61.1
    * localstack 0.14.4
    * packer 1.8.2
    * terragrunt 0.38.1
    * yq 4.25.3

### 0.21.7

**Released**: 2022.06.22

**Commit Delta**: [Change from 0.21.6 release](https://github.com/plus3it/tardigrade-ci/compare/0.21.6..0.21.7)

**Summary**:

* Ensures root Makefile targets are available even to "guard" targets

* Updates tool versions:
    * cfn-lint 0.61.0
    * golang 1.18.3
    * localstack 0.14.3
    * packer 1.8.1
    * pylint 2.14.3
    * python 3.10.5
    * terraform 1.2.3
    * terragrunt 0.38.0
    * terratest 0.40.17
    * yq 4.25.2

### 0.21.6

**Released**: 2022.05.18

**Commit Delta**: [Change from 0.21.5 release](https://github.com/plus3it/tardigrade-ci/compare/0.21.5..0.21.6)

**Summary**:

* Updates cfn-lint specs with each tardigrade-ci release

* Updates tool versions:
    * bats 1.7.0
    * cfn-lint 0.60.0
    * golang 1.18.2
    * pylint 2.13.9
    * pytest 7.1.2
    * rclone 1.58.1
    * terraform 1.1.9
    * terragrunt 0.37.1
    * terratest 0.40.8
    * tftest 1.6.5
    * yq 4.25.1

### 0.21.5

**Released**: 2022.04.13

**Commit Delta**: [Change from 0.21.4 release](https://github.com/plus3it/tardigrade-ci/compare/0.21.4..0.21.5)

**Summary**:

* Updates tool versions:
    * black 22.3
    * cfn-lint 0.58.4
    * golang 1.17.8
    * hcl2 3.0.5
    * localstack 0.14.2
    * packer 1.8.0
    * pylint 2.13.5
    * pytest 7.1.0
    * python 3.10.4
    * rclone 1.58.0
    * terraform 1.1.8
    * terragrunt 0.36.3
    * terratest 0.40.6
    * yq 4.24.2

### 0.21.4

**Released**: 2022.02.15

**Commit Delta**: [Change from 0.21.3 release](https://github.com/plus3it/tardigrade-ci/compare/0.21.3..0.21.4)

**Summary**:

* Detects python files to determine whether to format/lint.

* Updates tool versions:
    * bats 1.6.0
    * cfn-lint 0.58.2
    * hcl2 3.0.4
    * terraform 1.1.6
    * terragrunt 0.36.2
    * terratest 0.40.4
    * yq 4.21.1

### 0.21.3

**Released**: 2022.02.15

**Commit Delta**: [Change from 0.21.2 release](https://github.com/plus3it/tardigrade-ci/compare/0.21.2..0.21.3)

**Summary**:

* Detects README.md and terrraform or packer files to detect whether to generate and/or lint docs.

* Updates tool versions:
    * cfn-lint 0.58.0
    * black 22.1.0
    * localstack 0.14.0
    * packer 1.7.10
    * pytest 7.0.1
    * terraform 1.1.5
    * terragrunt 0.36.1
    * terratest 0.40.1
    * tftest 1.6.4
    * yq 4.19.1
    * Docker now using golang 1.17.7-buster

### 0.21.2

**Released**: 2022.01.26

**Commit Delta**: [Change from 0.20.1 release](https://github.com/plus3it/tardigrade-ci/compare/0.20.1..0.21.2)

**Summary**:

* Allows callers to use any name for the Makefile, set with `make -f`.

### 0.21.1

**Released**: 2022.01.20

**Commit Delta**: [Change from 0.20.0 release](https://github.com/plus3it/tardigrade-ci/compare/0.20.0..0.21.1)

**Summary**:

* Uses built-in features of terraform-docs to inject content into readme files.

### 0.21.0

**Released**: 2022.01.06

**Commit Delta**: [Change from 0.19.7 release](https://github.com/plus3it/tardigrade-ci/compare/0.19.7..0.21.0)

**Summary**:

* Uses override file to inject mockstack config for aws provider. Allows test configs
  to manage their aws provider config entirely, including any argument supported
  by the aws provider. Test configs should now always work without modification
  for the "--nomock" use case, running against real aws endpoints. For more,
  see [PR #372](https://github.com/plus3it/tardigrade-ci/pull/372).
* Removes pytest argument `--alias`.
* Skips tftest cleanup on exit, so the tfstate remains intact. This is useful if
  there were errors when tftest ran the destroy action, as it allows us to manually
  inspect the state and re-run `terraform destroy`.

* Updates tool versions:
    * tftest 1.6.3

### 0.19.7

**Released**: 2022.01.03

**Commit Delta**: [Change from 0.19.6 release](https://github.com/plus3it/tardigrade-ci/compare/0.19.6..0.19.7)

**Summary**:

* Updates tool versions:
    * localstack 0.13.2

### 0.19.6

**Released**: 2021.12.27

**Commit Delta**: [Change from 0.19.5 release](https://github.com/plus3it/tardigrade-ci/compare/0.19.5..0.19.6)

**Summary**:

* Pins localstack version, with updates managed by dependabot. This helps stabilize
  the mockstack usage of tardigrade-ci in other projects.

* Updates tool versions:
    * editorconfig-checker 2.4.0
    * localstack 0.12.20
    * tftest 1.6.2
    * yq 4.16.2

### 0.19.5

**Released**: 2021.12.21

**Commit Delta**: [Change from 0.19.4 release](https://github.com/plus3it/tardigrade-ci/compare/0.19.4..0.19.5)

**Summary**:

* Patch release primarily to include terraform 1.1.2, as 1.1.0 had regressions
  that did not work with modules that specify refs. See: https://github.com/hashicorp/terraform/issues/30119

* Updates tool versions:
    * terraform 1.1.2
    * terragrunt 0.35.16
    * terratest 0.38.8

### 0.19.4

**Released**: 2021.12.13

**Commit Delta**: [Change from 0.19.3 release](https://github.com/plus3it/tardigrade-ci/compare/0.19.3..0.19.4)

**Summary**:

*   Adds the environment variable MOTO_DOCKER_NETWORK_NAME to the docker
    compose file used for LocalStack and moto.  This environment variable
    is used by moto_server to determine the IP address for the docker
    container.

* Updates tool versions:
    * black 21.12b0
    * cfn-lint 0.56.3
    * golang 1.17.5-buster
    * pylint 2.12.2
    * python 3.10.1-buster
    * shellcheck 0.8.0
    * terraform 1.1.0
    * terragrunt 0.35.14
    * terratest 0.38.6
    * tftest 1.6.1
    * yq 4.16.1

### 0.19.3

**Released**: 2021.11.04

**Commit Delta**: [Change from 0.19.2 release](https://github.com/plus3it/tardigrade-ci/compare/0.19.2..0.19.3)

**Summary**:

*   If ONLY_MOTO is set to true in a Makefile and a integration test is run
    against AWS itself (versus a mock AWS), instead of failing due to the
    conflicting command line options, a warning will be printed.

### 0.19.2

**Released**: 2021.11.03

**Commit Delta**: [Change from 0.19.1 release](https://github.com/plus3it/tardigrade-ci/compare/0.19.1..0.19.2)

**Summary**:

*   Adds new Makefile targets for the purpose of installing packer and rclone

*   Adds install targets for the tools:
    * packer 1.7.8
    * rclone 1.57.0

### 0.19.1

**Released**: 2021.11.01

**Commit Delta**: [Change from 0.19.0 release](https://github.com/plus3it/tardigrade-ci/compare/0.19.0..0.19.1)

**Summary**:

*   Added moto-only services to mockstack.tf:  Cloudtrail, Directory Service,
    Route53 and Route53 Resolver.

* Updates tool versions:
    * black 21.10b0
    * cfn-lint 0.54.4
    * terraform 1.0.10
    * yq 4.14.1
    * terragrunt 0.35.5

### 0.19.0

**Released**: 2021.10.25

**Commit Delta**: [Change from 0.18.0 release](https://github.com/plus3it/tardigrade-ci/compare/0.18.0..0.19.0)

**Summary**:

*   The new environment variable "ONLY_MOTO" can be used to specify that
    moto should be used for mock AWS services, and not LocalStack or some
    combination of moto and LocalStack.

* Updates tool versions:
    * bats 1.50
    * cfn-lint 0.54.3
    * terraform 1.0.9
    * terraform-docs 1.16.0
    * terragrunt 0.35.4
    * terratest 0.38.2
    * yq 4.13.5
    * Docker now using golang:1.17.2-buster
    * Docker now using python:3.10.0-buster

### 0.18.0

**Released**: 2021.09.13

**Commit Delta**: [Change from 0.17.1 release](https://github.com/plus3it/tardigrade-ci/compare/0.17.1..0.18.0)

**Summary**:

*   The new environment variable "PROVIDER_ALIAS" can be used to specify the
    name of a Terraform provider alias.  Used as a value for the new "--alias"
    command line option, it instructs the automated integration test tool
    to create the aliased provider information in preparation for a test run.

*   When running Terraform tests, the Firehose service will now be provided
    by moto and not LocalStack.

*   Updates tool versions:
    * black 21.9b0
    * cfn-lint 0.54.1
    * pylint 2.11.1
    * pytest 6.2.5
    * terraform 1.0.7
    * terraform-docs 1.15.0
    * terragrunt 0.31.10
    * terratest 0.37.8
    * yamllint 1.26.3
    * yq 4.13.2
    * Docker now using golang:1.17.1-buster
    * Docker now using python:3.9.7-buster

### 0.17.1

**Released**: 2021.07.30

**Commit Delta**: [Change from 0.17.0 release](https://github.com/plus3it/tardigrade-ci/compare/0.17.0..0.17.1)

**Summary**:

*   Uses fixuid in entrypoint to fix permissions issues with bindmounts.
    The user that builds the tardigrade-ci container and the user that runs
    the tardigrade-ci container (or containers built from it) must have the
    same UID, or permissions issues will occur. Fixuid checks the user running
    the container and chowns any file or directory owned by a specified user/group
    in its configuration. This ensures the user has permissions to those files
    and directories.

### 0.17.0

**Released**: 2021.07.29

**Commit Delta**: [Change from 0.16.1 release](https://github.com/plus3it/tardigrade-ci/compare/0.16.1..0.17.0)

**Summary**:

*   Creates a non-root user in docker image and passes user context when
    building the image. This ensures that files created in volumes mounted to
    the docker container are owned by the user running the container.
*   Mounts the `.aws` directory as read-only in the docker container.

### 0.16.1

**Released**: 2021.07.22

**Commit Delta**: [Change from 0.16.0 release](https://github.com/plus3it/tardigrade-ci/compare/0.16.0..0.16.1)

**Summary**:

*   Modifies Travis workflow to run lint generically, not just ec and a shell check.

*   Corrects various lint errors.

*   No changes to tool versions.

### 0.16.0

**Released**: 2021.07.22

**Commit Delta**: [Change from 0.15.0 release](https://github.com/plus3it/tardigrade-ci/compare/0.15.0..0.16.0)

**Summary**:

*   Adds the target "pytest/%" for Python unit testing.

*   Replaces the environment variable TERRAFORM_PYTEST_ARGS with PYTEST_ARGS.

*   Corrects an error with the integration test utility that occurs when
    Terraform fails during the apply.

*   No changes to tool versions.

### 0.15.0

**Released**: 2021.07.15

**Commit Delta**: [Change from 0.14.1 release](https://github.com/plus3it/tardigrade-ci/compare/0.14.1..0.15.0)

**Summary**:

*   Adds new Makefile targets for the purpose of testing Terraform modules
    using Terraform and the mock AWS stacks LocalStack and/or moto.  The new
    readme file `INTEGRATION_TESTING.md` describes the expected testing
    environment and the associated Makefile targets.

*   Updates tool versions:
    * docker-compose 1.29.2

*   Adds install targets for the tools:
    * pytest-compose 6.2.4
    * tftest 1.6.0

### 0.14.1

**Released**: 2021.07.9

**Commit Delta**: [Change from 0.14.0 release](https://github.com/plus3it/tardigrade-ci/compare/0.14.0..0.14.1)

**Summary**:

*   Updates language versions:
    * python 3.9.6
*   Updates tool versions:
    * black 21.6b0
    * cfn-lint 0.52.0
    * pylint 2.9.3
    * terraform 1.0.2
    * terraform-docs 0.14.1
    * terragrunt 0.31.0
    * terratest 0.36.5
    * yq 4.9.8

### 0.14.0

**Released**: 2021.05.28

**Commit Delta**: [Change from 0.13.1 release](https://github.com/plus3it/tardigrade-ci/compare/0.13.1..0.14.0)

**Summary**:

*   Modifies "install" targets to install the version pinned in a file managed
    by Dependabot. Depending on the tool and how it is packaged/hosted, the version
    may be pinned in `Dockerfile.tools`, `requirements.txt`, or `.github/workflows/dependabot_hack.yml`.
*   Uses "install" targets in Dockerfile, to ensure the targets are all tested
    when building the image in Ci.

### 0.13.1

**Released**: 2021.05.07

**Commit Delta**: [Change from 0.13.0 release](https://github.com/plus3it/tardigrade-ci/compare/0.13.0..0.13.1)

**Summary**:

*   Provides a target for installing terragrunt, `terragrunt/install`, and adds
    terragrunt to the docker container.

### 0.13.0

**Released**: 2021.05.06

**Commit Delta**: [Change from 0.12.4 release](https://github.com/plus3it/tardigrade-ci/compare/0.12.4..0.13.0)

**Summary**:

*   Update terraform-docs version to v0.13.0

### 0.12.4

**Released**: 2021.05.05

**Commit Delta**: [Change from 0.12.3 release](https://github.com/plus3it/tardigrade-ci/compare/0.12.3..0.12.4)

**Summary**:

*   Uses `pip` pyenv shim when available
*   Adds `PYTHONUSERBASE` bin directory to PATH

### 0.12.3

**Released**: 2021.05.04

**Commit Delta**: [Change from 0.12.2 release](https://github.com/plus3it/tardigrade-ci/compare/0.12.2..0.12.3)

**Summary**:

*   Updates version of black. Modifies pydocstyle unit test to accommodate change for the new version of black.

### 0.12.2

**Released**: 2021.05.03

**Commit Delta**: [Change from 0.12.1 release](https://github.com/plus3it/tardigrade-ci/compare/0.12.1..0.12.2)

**Summary**:

*   Provides a macro "stream_github_release" that supports piping a GitHub Release
    artifact to another tool (like `tar`). The target "stream/gh-release/%" is
    deprecated in favor of this macro, to avoid an unnecessary recursive `$(MAKE)`.
*   Updates the `terraform-docs/install` target to extract the binary from the
    tar.gz archive hosted by GitHub Releases, as the binary is no longer available
    as a separate artifact.

### 0.12.1

**Released**: 2021.05.3

**Commit Delta**: [Change from 0.12.0 release](https://github.com/plus3it/tardigrade-ci/compare/0.12.0..0.12.1)

**Summary**:

*   Remove the "--user" option from the "python -m pip install" commands.

### 0.12.0

**Released**: 2021.04.23

**Commit Delta**: [Change from 0.11.0 release](https://github.com/plus3it/tardigrade-ci/compare/0.11.0..0.12.0)

**Summary**:

*   Pins terraform-docs version using multi-stage docker build
*   Pins terraform version using multi-stage docker build
*   Pins shellcheck version using multi-stage docker build
*   Pins bats version using multi-stage docker build
*   Pins editorconfig-checker (ec) version using multi-stage docker build
*   Pins yq version using multi-stage docker build
*   Pins black version using requirements.txt and multi-stage docker build
*   Pins pylint version using requirements.txt and multi-stage docker build
*   Pins pylint-pytest version using requirements.txt and multi-stage docker build
*   Pins pydocstyle version using requirements.txt and multi-stage docker build
*   Pins yamllint version using requirements.txt and multi-stage docker build
*   Pins cfn-lint version using requirements.txt and multi-stage docker build
*   Pins bumpversion version using requirements.txt and multi-stage docker build

### 0.11.0

**Released**: 2021.03.19

**Commit Delta**: [Change from 0.10.0 release](https://github.com/plus3it/tardigrade-ci/compare/0.10.0...0.11.0)

**Summary**:

*   Adds env TARDIGRADE_CI_AUTO_INIT that controls whether auto-init is enabled
    (defaults to true).
*   Suppresses the duplicative output from the auto-init logic in recursive calls
    to $(MAKE).

### 0.10.0

**Released**: 2021.03.18

**Commit Delta**: [Change from 0.9.2 release](https://github.com/plus3it/tardigrade-ci/compare/0.9.2...0.10.0)

**Summary**:

*   No longer requires a docker file with the fixed name of `Dockerfile`.
    The environment variable `TARDIGRADE_CI_DOCKERFILE` can be used to
    specify an alternative docker filename for the `docker/build`
    target or for the file used for the bootstrap.
*   Corrects misspelling of the module name for terratest golang test.

### 0.9.2

**Released**: 2021.02.19

**Commit Delta**: [Change from 0.9.1 release](https://github.com/plus3it/tardigrade-ci/compare/0.9.1...0.9.2)

**Summary**:

*   Restores terraform-docs version to latest (currently v0.11.1), suppressing
    the `modules` and `resources` sections. Also, the newline behavior of `docs/generate`
    is managed explicitly so it is no longer subject to future changes in the
    terminating newline behavior of `terraform-docs`. See [PR #143](https://github.com/plus3it/tardigrade-ci/pull/143)

### 0.9.1

**Released**: 2021.02.18

**Commit Delta**: [Change from 0.9.0 release](https://github.com/plus3it/tardigrade-ci/compare/0.9.0...0.9.1)

**Summary**:

*   Skips setting AWS_PROFILE when the env is not available

### 0.9.0

**Released**: 2021.02.18

**Commit Delta**: [Change from 0.8.1 release](https://github.com/plus3it/tardigrade-ci/compare/0.8.1...0.9.0)

**Summary**:

*   PYLINT_RCFILE defines location of the .pylintrc used by pylint
*   Loadable-plugin added to .pylintrc file to support pytest linting

### 0.8.1

**Released**: 2021.01.13

**Commit Delta**: [Change from 0.8.0 release](https://github.com/plus3it/tardigrade-ci/compare/0.8.0...0.8.1)

**Summary**:

*   Runs auto-init in non-`tardigrade-ci` containers, so the make targets are available
*   Ensures `$PWD` is always set, including when invoking the container directly
    with `docker run`

### 0.8.0

**Released**: 2021.01.12

**Commit Delta**: [Change from 0.7.0 release](https://github.com/plus3it/tardigrade-ci/compare/0.7.0...0.8.0)

**Summary**:

*   Provides auto-init functionality that removes requirement to run `make init`
    before calling other `make` targets
*   Documents the operational differences between **user mode** and **developer mode**
*   Documents software tools and versions required to use the Makefile operational
    modes
*   Improves safeties around `make clean` by restricting its operation to the tardigrade-ci
    subdirectory (relevant to **user mode**)
*   Removes `{project}/.tardigrade-ci` when calling `make clean`
*   Recommends the calling project `include` test for the `.tardigrade-ci` file
    to avoid unnecessary network I/O
*   Updates docker image to place the tardigrade-ci contents at `/tardigrade-ci`
*   Sets `docker/run` WORKDIR to `/workdir` and mounts calling project to `/workdir`
*   Exposes the env `entrypoint` to the `docker/run` target, keeping backwards
    compatibility by setting the default to `make`
*   Authenticates to GitHub API with GITHUB_ACCESS_TOKEN only if present

### 0.7.0

**Released**: 2021.01.06

**Commit Delta**: [Change from 0.6.2 release](https://github.com/plus3it/tardigrade-ci/compare/0.6.2...0.7.0)

**Summary**:

*   Provides `bumpversion` utility and targets to manage version update workflows
*   Exposes env `PKG_VERSION_CMD` so the target `install/pip/%` can tailor the
    version check per utility

### 0.6.2

**Released**: 2021.01.04

**Commit Delta**: [Change from 0.6.1 release](https://github.com/plus3it/tardigrade-ci/compare/0.6.1...0.6.2)

**Summary**:

*   Updates `docker/run` to grant the container access to the tardigrade-ci repo
    when the repo is outside the project directory

### 0.6.1

**Released**: 2020.12.29

**Commit Delta**: [Change from 0.6.0 release](https://github.com/plus3it/tardigrade-ci/compare/0.6.0...0.6.1)

**Summary**:

*   Disables the `detachedHead` warning when bootstrapping tardigrade-ci repo
*   Retrieves version from Dockerfile when bootstrapping the tardigrade-ci repo
    With the change to how the container is mounted in v0.6.0, projects would
    _always_ retrieve the latest Makefile even when pinning an earlier version
    of the docker container. This could cause unexpected CI failures in work unrelated
    to an update of the container

### 0.6.0

**Released**: 2020.12.23

**Commit Delta**: [Change from 0.5.0 release](https://github.com/plus3it/tardigrade-ci/compare/0.5.0...0.6.0)

**Summary**:

*   Uses the calling project's directory as the docker WORKDIR (`/ci-harness`)
    for the `docker/run` target. This removes a layer of abstraction, where before
    the tardigrade-ci directory was the `/ci-harness` WORKDIR, and the project's
    directory was mounted at `/ci-harness/{project}`. The prior approach meant all
    commands needed to change to the `{project}` directory to function properly.
    Now, commands operate the same as if they were being run outside the docker
    container

### 0.5.0

**Released**: 2020.12.18

**Commit Delta**: [Change from 0.4.0 release](https://github.com/plus3it/tardigrade-ci/compare/0.4.0...0.5.0)

**Summary**:

*   Uses `pydocstyle` to lint python docstrings in `python/lint` target

### 0.4.0

**Released**: 2020.12.17

**Commit Delta**: [Change from 0.3.1 release](https://github.com/plus3it/tardigrade-ci/compare/0.3.1...0.4.0)

**Summary**:

*   Replaces `eclint` with `editorconfig-checker`
*   Improves friendliness of `ec/lint` tests by avoiding changes to the git working area

### 0.3.1

**Released**: 2020.12.11

**Commit Delta**: [Change from 0.3.0 release](https://github.com/plus3it/tardigrade-ci/compare/0.3.0...0.3.1)

**Summary**:

*   Corrects `ec/lint` behavior when there are no matching files

### 0.3.0

**Released**: 2020.12.10

**Commit Delta**: [Change from 0.2.0 release](https://github.com/plus3it/tardigrade-ci/compare/0.2.0...0.3.0)

**Summary**:

*   Modifies the envs `ECLINT_FILES` and `PYTHON_FILES` to be lists of files, instead
    of commands that return the files
*   Passes the `PROJECT_ROOT` env to `git ls-files` so `ECLINT_FILES` and `PYTHON_FILES`
    return the correct set of files

### 0.2.0

**Released**: 2020.12.03

**Commit Delta**: [Change from 0.1.0 release](https://github.com/plus3it/tardigrade-ci/compare/0.1.0...0.2.0)

**Summary**:

*   Updates `python/lint` to lint python files with `pylint`

### 0.1.0

**Released**: 2020.08.20

**Commit Delta**: [Change from 0.0.18 release](https://github.com/plus3it/tardigrade-ci/compare/0.0.18...0.1.0)

**Summary**:

*   Adds support for terraform 0.13
*   Updates `docker/%` target to support building docker image locally on Ubuntu

### 0.0.18

**Released**: 2020.06.10

**Commit Delta**: [Change from 0.0.17 release](https://github.com/plus3it/tardigrade-ci/compare/0.0.17...0.0.18)

**Summary**:

*   Excludes cache directories from `make docs/%` targets

### 0.0.17

**Released**: 2020.04.08

**Commit Delta**: [Change from 0.0.16 release](https://github.com/plus3it/tardigrade-ci/compare/0.0.16...0.0.17)

**Summary**:

*   Exposes `TIMEOUT` env to customize the terratest timeout in the `make test`
    target

### 0.0.16

**Released**: 2020.04.08

**Commit Delta**: [Change from 0.0.15 release](https://github.com/plus3it/tardigrade-ci/compare/0.0.15...0.0.16)

**Summary**:

*   Updates hcl/format and hcl/lint targets

### 0.0.3

**Released**: 2020.1.28

**Commit Delta**: [Change from 0.0.0 release](https://github.com/plus3it/tardigrade-ci/compare/0.0.2...0.0.3)

**Summary**:

*   Adds black and eclint make targets

### 0.0.2

**Released**: 2020.1.27

**Commit Delta**: [Change from 0.0.0 release](https://github.com/plus3it/tardigrade-ci/compare/0.0.1...0.0.2)

**Summary**:

*   Adds remote Makefile functionality

### 0.0.1

**Released**: 2020.1.23

**Commit Delta**: [Change from 0.0.0 release](https://github.com/plus3it/tardigrade-ci/compare/0.0.0...0.0.1)

**Summary**:

*   Updates terraform-docs make targets and associated tests

### 0.0.0

**Commit Delta**: N/A

**Released**: 2020.01.16

**Summary**:

*   Initial release!
