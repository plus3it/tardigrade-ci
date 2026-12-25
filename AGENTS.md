# Agent Instructions for tardigrade-ci

## Overview

tardigrade-ci is a shared tooling project that provides a Docker image and Makefile targets
to standardize development workflows. Consumer projects include salt formulas, Terraform
modules, and tardigrade deployment repos. This file documents how to develop tardigrade-ci
itself. Changes here affect every consumer, so keep them generic and backward compatible.

## Before you finish

Before reporting your work as complete:

1. Run `make lint` to catch formatting and style issues
2. If you modified Makefile targets, run `make bats/test` to verify the changes
3. For user-visible changes:
    - Add an entry to `CHANGELOG.md` following [Keep a Changelog](http://keepachangelog.com/) format, linking each change to the pull request that implemented it
    - Commit your changes, including the CHANGELOG.md entry
    - Run `make bumpversion/patch` (or `minor` or `major`), which creates its own commit
    - Both commits go in the same pull request, and its description includes a comparison link to the last release
4. In your final report, list what a person must do: push the branch, open a pull request, and anything you could not verify

## Tool Version Pinning

Tool versions are pinned in multiple locations. The Makefile extracts versions using the
`match_pattern_in_file` macro (greps a pattern from a file).

### Dockerfile.tools

Container-based tools (terraform, packer, shellcheck, yq, moto, localstack, ec, terraform-docs,
rclone, bats, pwsh) are pinned as `FROM` statements. Dependabot updates these via the `docker`
package ecosystem. The Makefile reads versions from this file.

### mise.toml

Tools installed from GitHub releases or package galleries (jq, psscriptanalyzer, terragrunt, uv) are pinned here. The Makefile
reads versions from this file. `.github/dependabot.yml` has no ecosystem configured for
`mise.toml`, so these pins are not updated automatically; bump them by hand.

### requirements.txt

Python packages (black, bump2version, cfn-lint, pydocstyle, pylint, yamllint) are pinned here.
Dependabot updates these via the `pip` package ecosystem. Keep alphabetical with blank lines
between entries.

### .github/workflows/dependabot_hack.yml

This workflow file is never executed (triggers on `never-trigger-this-dependabot-hack-workflow`).
Listing a GitHub project as an action step in it lets Dependabot (`github-actions` ecosystem)
open PRs when that project releases. Tool pins moved from this file to `mise.toml`, and it
currently lists no tools; the Makefile reads versions from `mise.toml`.

This approach is a last resort: GitHub prevents Mergify from auto-merging PRs that modify
`.github/workflows`, so these updates require manual merge. Only add tools here if there's
no other option for pinning the version.

## Make Targets

### Documentation Convention

Each target is documented with a `## ` comment on the line immediately before the target
definition. `make help` extracts these comments.

### Naming Conventions

- `<tool>/install` — install a tool
- `<lang>/lint` — lint files
- `<lang>/format` — format files
- `guard/program/<tool>` — ensure a program is installed
- `guard/python_pkg/<package>` — ensure a Python package is installed
- `guard/ps_module/<module>` — ensure a PowerShell module is installed
- `guard/env/<VAR>` — ensure an environment variable is set

Guard targets enforce prerequisites. A target declares guards as order-only dependencies:

```make
terraform/install: | $(BIN_DIR) guard/program/jq
```

## Bootstrap Mechanism

Consumer repos include `bootstrap/Makefile.bootstrap` to access tardigrade-ci targets. The
bootstrap Makefile detects the tardigrade-ci version from the consumer's Dockerfile (greps
`FROM plus3it/tardigrade-ci:<version>`), clones tardigrade-ci at that version, and includes
its Makefile. The consumer's include line downloads `bootstrap/Makefile.bootstrap` from the
`master` branch into a gitignored `.tardigrade-ci` file only when that file is missing (a fresh
clone, a CI run, or after `make clean`), so changes to the bootstrap file reach consumers then,
regardless of their pinned version. Changes to the Makefile reach consumers when they bump the
pinned version; the bootstrap re-clones tardigrade-ci when the local clone does not match it.

The clone lives in `tardigrade-ci/` in the consumer's directory, and `make init` removes it and
clones the pinned version again. The bootstrap uses the nearest `tardigrade-ci` directory it finds,
starting in the consumer's directory and then searching its parent directories. A local clone is
the nearest when it exists.

If there is no local clone and a parent directory has a `tardigrade-ci` directory (for example, a
checkout next to the consumer), the bootstrap uses that one. It prints
`Using external tardigrade-ci, skipping auto-init` and does not check its version or re-clone it.
Changes made there take effect in the consumer immediately, regardless of the consumer's Dockerfile
pin. This is intended for developing tardigrade-ci features: delete the consumer's local clone, edit
the checkout, and run the consumer's make targets. To go back to the pinned version, run `make init`
in the consumer. The new local clone takes precedence.

## Agent Instruction Files

The `agents/` directory contains shared agent instruction content for consumer repositories:

- `agents/shared.md` — Conventions shared across all Plus3 IT repositories (make targets, releases, dependency automation, the "Before you finish" checklist)
- `agents/profiles/terraform-module.md` — Conventions for Terraform modules (layout, input and output design, testing, interface changes, CI/CD)
- `agents/profiles/tardigrade-deployment.md` — Conventions for tardigrade deployments (safety rules, plan-only operations, validation)
- `agents/profiles/salt-formula.md` — Conventions for Salt formulas (layout, parameters, testing, documentation)

Consumer repositories run `make agents/sync` to write `.agents/plus3it/AGENTS.md`, which combines `shared.md` with an optional profile. The sync reads from the tardigrade-ci version the consumer pins in its Dockerfile. The output directory `.agents/plus3it/` includes a `.gitignore` containing `*`, so it ignores itself and requires no `.gitignore` change in the consumer.

### Using agents/sync in a Consumer Repository

Set `AGENTS_PROFILE` in the consumer's Makefile to include profile content:

```make
export AGENTS_PROFILE ?= terraform-module
```

Then run `make agents/sync` to generate `.agents/plus3it/AGENTS.md`. The consumer's committed `AGENTS.md` imports this file (via an `@.agents/plus3it/AGENTS.md` line) and adds repository-specific content in a `## Repository-specific` section.

### Template Procedures (tardigrade deployments)

With `AGENTS_PROFILE` set to `tardigrade-deployment`, `make agents/sync` can also write the procedures from the tardigrade template (`github.com/plus3it/tardigrade` by default) to `.agents/plus3it/tardigrade/`. A deployment opts in by pinning a template tag, with a `uses: <project>@<tag>` line in the file named by `TARDIGRADE_REF_FILE`. The `<project>` is derived from `TARDIGRADE_GIT_URL`, so a deployment that hosts the template at a mirror uses the mirror's path (see below). Other profiles ignore the pin. Tags have no `v` prefix (for example `0.1.0`) and match `SEMVER_PATTERN`. The variables:

- `TARDIGRADE_REF_FILE` (default `.github/workflows/dependabot_hack.yml`): the file to search for the pin, relative to the directory where `make` runs. A missing file, or a file with no `<project>@<semver>`, means the deployment has not opted in, and the sync behaves as without this feature. If a file has several pins, the first is used.
- `TARDIGRADE_PATH` (unset by default): a local checkout of the template. When set and a pin is found, the sync copies `agents/procedures/*.md` from this checkout and does not download. The pin still names the tag in the header. Tests and the template itself use this.
- `TARDIGRADE_GIT_URL` (default `https://github.com/plus3it/tardigrade.git`): the repository cloned (`git clone --depth=1 -b <tag>`) when a pin is found and `TARDIGRADE_PATH` is unset. It also names the project to look for in the pin file: the sync removes a trailing `/` and `.git`, then the scheme and host (`https://github.com/`, `ssh://git@host:2222/`) or the `user@host:` of an scp-style URL, and a leading `/`, and uses the rest. `https://github.com/plus3it/tardigrade.git` gives `plus3it/tardigrade`, `git@git.example.com:mirrors/tardigrade.git` gives `mirrors/tardigrade`, and `https://git.example.com:8443/group/sub/tardigrade` gives `group/sub/tardigrade`. Dots in the project match literally. A URL with no path (for example `https://git.example.com/`) fails with an error when the pin file exists. Tests point the URL at a local git repository.

The sync copies every `*.md` in the template's `agents/procedures/` into `.agents/plus3it/tardigrade/`, after removing the previous `tardigrade/` directory so procedures deleted from a newer tag do not linger. The generated `AGENTS.md` header also names the template tag. The sync validates everything before it writes: an unknown profile, a tag that cannot be downloaded, or a source without `agents/procedures/*.md` fails with an error and leaves `.agents/plus3it/` as it was. The directory is covered by the existing `.gitignore` containing `*`.

### Updating Shared Content

To change shared conventions or add a new profile:

1. Edit the appropriate file in `agents/` or `agents/profiles/`
2. Follow the standard release flow (CHANGELOG entry, commit, `make bumpversion`)
3. Consumer repositories receive the change when their tardigrade-ci pin is bumped (via Dependabot or Renovate)

Keep shared content generic and accurate for all consumer types. Conditional phrasing ("if present", "where available") covers features that vary by repository.

### Sources for the Terraform module profile

The Terraform module profile comes from Plus3 IT's own modules. These public sources were reviewed
for community practices that don't conflict with them. The text is reworded, not copied.

- [antonbabenko/terraform-skill](https://github.com/antonbabenko/terraform-skill) (Apache 2.0),
  reviewed at commit `9c1e92d962a5407c227e5566416e962a2f057240`. Took: resource block order,
  write-only arguments for secrets, and no list-index identity.
- [hashicorp/agent-skills](https://github.com/hashicorp/agent-skills) (MPL-2.0), reviewed at commit
  `5e30fa5c867ba6777c37e4206babfd08049c396f`. Took nothing specific to it, only practices it shares
  with the other source, such as `for_each` over `count` and `moved` blocks.
- [hashicorp/agent-skills `plugins/terraform`](https://github.com/hashicorp/agent-skills/tree/main/plugins/terraform),
  the Terraform bundle of the same repository, at the same commit. Skills read: `terraform-style-guide`,
  `terraform-test`, and `refactor-module`. Took nothing specific to it.

If you copy wording from any source, keep that project's license terms (Apache 2.0 needs the license
text, its copyright notice, a statement of changes, and any NOTICE content). Ask before adding
attribution elsewhere. When you review a source again, update its commit above.

## Testing

### BATS Unit Tests

BATS tests in `tests/make/*.bats` verify make targets. Run via CI:

```bash
make bats/test
```

CI runs BATS tests on every PR (see `.github/workflows/build.yml`).

### Integration Tests

`make test` (aliased to `terraform/pytest`) runs integration tests for terraform module
testing support. Tests use moto by default; set `USE_LOCALSTACK` to use LocalStack instead.
`ONLY_MOTO` is obsolete and has no effect. See INTEGRATION_TESTING.md for details:

- `make mockstack/pytest` — run pytest in a Docker container with mock AWS
- `make terraform/pytest` — run pytest (requires mock stack already running)
- `make mockstack/up` / `mockstack/down` — manage the mock stack

See TESTING.md for manual bootstrap testing procedures.

## Release Process

### Versioning

Version is managed by `bump2version` (`.bumpversion.cfg`). To bump the version:

```bash
make bumpversion/patch  # or minor, major
```

### Prepare the CHANGELOG entry

Releases bundle every change merged since the last release, including Dependabot tool bumps. Before writing the entry:

1. Make sure your branch is up to date with the plus3it/tardigrade-ci default branch (`master`), for example `git fetch upstream && git merge upstream/master`. Ask before rebasing a branch that is already pushed.
2. Find the last release tag with `git describe --tags --abbrev=0 upstream/master`, then compare the pinned versions against it:

    ```bash
    git diff <last-tag>..HEAD -- Dockerfile Dockerfile.tools mise.toml requirements.txt tests/terraform_pytest/requirements.txt .github/dependencies
    ```

3. In the new CHANGELOG.md section, list the functional changes since the last release (`git log --oneline <last-tag>..HEAD`), then an `* Updates tool versions:` list with the new version of each changed tool, in alphabetical order, matching earlier entries. List tools and base images such as golang; leave out image digests and GitHub Actions pins.
4. Link each entry to the pull request that implemented it, as `([#123](https://github.com/plus3it/tardigrade-ci/pull/123))` at the end of the line. Find the number of a merged change in `git log --merges --first-parent --format=%s <last-tag>..HEAD` (lines read `Merge pull request #N from ...`), or with `gh pr list --state merged --search <commit-sha> --json number,title`. For a tool version, link the pull request that set the version you list. For the changes in your own pull request, use its number (`gh pr list --head <branch> --json number --jq '.[0].number'`); if it isn't open yet, leave the link for the person who opens it and say so in your final report. If a change landed inside a pull request that is mainly about something else, link that pull request and say why in the entry, for example the semver pattern change that came with a pylint-pytest update.
5. Set `**Released**` to the date the GitHub release will be published, which is the day the pull request merges (past entries match their release dates). Use today's date when you prepare the entry, and tell the person to update it if the merge happens on a later day.
6. In the pull request description, include a comparison link to the last release, so reviewers can see everything the release contains: `https://github.com/plus3it/tardigrade-ci/compare/<last-tag>...<branch>`. For a branch in a fork, write `<owner>:<branch>` in place of `<branch>`.

### Release Flow

1. Create a PR with the CHANGELOG.md entry (linked to the pull requests, as above) and the comparison link in its description, commit the entry, then run `make bumpversion/patch` (or minor/major), which creates its own commit
2. Merge the PR to master
3. `.github/workflows/release.yml` triggers on push to master when `.bumpversion.cfg` changes
4. The release workflow uses `plus3it/actions-workflows/.github/workflows/release.yml`, which
  creates a GitHub Release and tag if `current_version` differs from the latest tag
5. `.github/workflows/build.yml` triggers on push to master and on `release: released`. Pushes
  to master publish the `latest` tag. Releases publish semver tags to Docker Hub
  (`plus3it/tardigrade-ci`) and GHCR (`ghcr.io/plus3it/tardigrade-ci`)

Consumers pin the image version in their Dockerfile (`FROM plus3it/tardigrade-ci:<version>`).
The bootstrap Makefile reads this version and clones the matching release.

## Repository Automation

### Dependabot

`.github/dependabot.yml` configures weekly PRs for:
- `pip` packages in `/` and `/tests/terraform_pytest`
- `docker` images in `Dockerfile.tools` and Python version pins
- `github-actions` workflows

### Mergify

`.mergify.yml` auto-approves and merges Dependabot PRs (requires 1 approval). No other
auto-merge rules are configured.

## Formatting

`.editorconfig` defines formatting rules. Run `make ec/lint` to check compliance. For
language-specific linting, see `make help`.

## Docker Image

The image (`Dockerfile`) is based on Debian (version pinned in Dockerfile) and includes all
pinned tools, Python runtimes managed by uv, and the Go toolchain. Build via `make docker/build`.

Consumers run targets via `make docker/run target=<target>`. This mounts the current directory
at `/workdir/`, the tardigrade-ci checkout at `/<project>/`, and `~/.aws/` (read-only). In a git
worktree, it also mounts the worktree's git directory at its host path, so git works in the
container. `entrypoint.sh` stops with an error when the directory has a `.git` that git can't
read, for example in a submodule, so targets never run with empty file lists.

## Adding a New Tool

1. Pin the version in `Dockerfile.tools` (container images) or `mise.toml` (GitHub releases)
2. Add a `<tool>/install` target in the Makefile using `match_pattern_in_file`
3. Add `guard/program/<tool>` dependencies to any target that needs the tool

## Adding a New Make Target

1. Write the target following naming conventions
2. Add a `## ` comment on the line before the target for `make help`
3. Declare prerequisites using `guard/` targets with `|` for order-only dependencies
4. Test in both the Docker image and via local include
5. Add a BATS test in `tests/make/` for core functionality
