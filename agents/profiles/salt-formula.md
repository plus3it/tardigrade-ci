# Salt Formula Profile

## Layout

Salt formulas typically have:
- `<formula-name>/` — Main formula directory with states (`init.sls` and others) and `map.jinja`; some formulas have more subdirectories and helper templates
- `_modules/` — Custom Salt execution modules (if present)
- `_states/` — Custom Salt state modules (if present)
- `pillar.example` — Example pillar data showing required and optional keys (some formulas name it `pillar.example.yml`)
- `tests/pillar/<name>/` — Test pillar data (`top.sls` plus the pillar files); some formulas have several test pillars, and some have no test data yet
- `README.md` — Documentation
- Other `README*.md` files or `docs/` — Detailed documentation, for example `README_PillarContents.md` (if present)

## Parameters

These rules apply when `<formula-name>/libmapstack.jinja` exists, which means the formula follows the saltstack-formulas template-formula layout.

- `map.jinja` builds `mapdata` from layered sources. From lowest to highest priority, they are `parameters/defaults.yaml`, the parameter files for the `osarch`, `os_family`, `os`, and `osfinger` grains, the `<formula-name>:lookup` pillar, the `<formula-name>` pillar, and the parameter file for the minion `id`. Parameter files are read from `salt://parameters/` and `salt://<formula-name>/parameters/`, so users can add or override them in their own file roots without changing the formula. A `map_jinja.yaml` file in those directories can change the list of sources. Read `map.jinja` for the exact sources.
- States import `mapdata` from `map.jinja` and read settings from it. Do not read the formula's settings with `salt['pillar.get']` in a state, because that skips the parameter files and the `lookup` pillar, so users cannot override the setting there.
- Put the default for a new setting in `parameters/defaults.yaml`, and put OS-specific values in the matching file under `parameters/`. Do not hardcode values in states.

## Testing

- `.github/workflows/test.yml` calls the reusable `test-salt-linux.yml` workflow from plus3it/actions-workflows (and `test-salt-windows.yml` for formulas that support Windows; Windows-only formulas call only that one). Linux jobs run in AlmaLinux containers; Windows jobs run on Windows runners.
- Each job uses `salt-call --local` with a test pillar directory such as `tests/pillar/<name>`. It syncs custom modules and states (`saltutil.sync_all`), renders the state (`state.show_sls`), and runs it with `mock=True`, so the states make no changes. Passing tests show that the states render with the test pillar. They do not show that the states work on the target OS. Do not treat passing tests as proof that a package, service, or path exists there.
- Before the Linux job runs the states, it installs OS packages with `yum` from the files in the workflow's `salt-requirements-files` input. By default these are `tests/requirements.txt` and `tests/requirements-el<N>.txt`, where `<N>` is the OS version from the matrix. The job continues when a file is missing. These files list OS package names, such as `salt-minion`, not Python packages. When a state needs an OS package before it runs, add the package to these files. Do not delete them as unused.
- Python packages that custom modules need go in the files named by the `salt-python-requirements-files` input, which both workflows install with `salt-pip`. This input is empty by default.
- The state names, OS versions, and pillar directories are matrix values in `test.yml`. When you add a state or a test pillar, add it to the matrix too.
- When you add or change states or pillar keys, update the test pillar data in `tests/pillar/` and `pillar.example` to match.
- Some formulas add their own jobs to `test.yml`, such as Kitchen verification or PowerShell linting. Read `test.yml` and mirror the existing jobs.
- `.github/workflows/integration.yml`, when present, runs terrafirm integration tests. It starts on demand (`workflow_dispatch`) or when a pull request review body contains `/build`; a person starts it.
- Keep the workflow names. The `name:` in `test.yml` must be exactly `Run salt tests`, and in `integration.yml` exactly `Run terrafirm integration tests` (both case-sensitive). The Windows jobs and the terrafirm integration tests run on AWS CodeBuild runners, which a GitHub webhook starts only for workflows with these names. With any other name, those jobs wait in the queue and never start. Use these names when you add either workflow.

## CI/CD

Pull requests run `lint.yml` and `test.yml`. The `Makefile` includes the tardigrade-ci bootstrap, so `make lint` works. Check the repository's `.github/workflows/` for the exact workflows and their inputs before describing them.

## Releases

Salt formulas are not versioned or released. Do not add a `CHANGELOG.md` entry and do not run `make bumpversion/*`, and skip step 3 of "Before you finish", even when the repository has `.bumpversion.cfg` or `CHANGELOG.md` (they are leftovers).

A merged change reaches watchmaker when watchmaker's Dependabot `gitsubmodule` entry updates the formula's commit SHA there. To see which formulas watchmaker includes, check `.gitmodules` in plus3it/watchmaker. A formula that watchmaker does not include is not versioned or released either.

## Documentation

Salt formulas should document:
- Purpose and security controls applied
- Required and optional pillar keys in `pillar.example`
- Any custom modules or states
- Platform support (OS versions)
