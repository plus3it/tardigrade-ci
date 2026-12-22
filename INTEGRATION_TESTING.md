# Tardigrade-ci Integration Testing

The tardigrade-ci `Makefile` provides targets to facilitate
integration testing of terraform modules.  The testing can be manual or
automated; if automated, a mock AWS stack is provided by `moto` server.

This document describes the integration-specific `Makefile` targets and
the environment variables to customize those targets.  In addition,
the steps to execute a test are described, as are the potential CI/CD
changes to incorporate automated integration testing.

## Integration test-specific targets and environment variables

| Target name      | Description |
| ---------------- | ------------------------------------------ |
| mockstack/pytest | From within a Docker container, invoke `pytest` to execute the integration tests. |
| mockstack/up     | Start up a Docker container running the mock AWS stack. |
| mockstack/down   | Bring down the Docker container running the mock AWS stack. |
| mockstack/clean  | Bring down the Docker container running the mock AWS stack, then remove the docker image. |
| terraform/pytest | Invoke `pytest` to execute the integration tests. The mock AWS stack must be started before using this `Makefile` target. |

Defaults:

* Tests use the `moto` server for mock AWS services. It runs in a container
named `mockstack`, on port 4615. LocalStack is no longer supported; the
`USE_LOCALSTACK` and `ONLY_MOTO` variables have no effect, and the
"use-localstack" and "only-moto" options are removed.
* The tests point every AWS service at moto. After `terraform init`, they
read the service endpoints that the installed AWS provider supports and set
each one in a provider override file, so no request reaches real AWS.
* The Terraform modules used for the integration tests are expected to
be located in the directory `tests` off the repo\'s root directory.

### Environment variables

| Environment variable             | Default value |
| -------------------------------- | --------------------------------------- |
| INTEGRATION_TEST_BASE_IMAGE_NAME | $(basename $PWD)-integration-test |
| MOCKSTACK                        | mockstack; the hostname the tests use to reach moto |
| MOTO_VERSION                     | The `motoserver/moto` version pinned in `Dockerfile.tools` |
| PYTEST_ARGS                      | |
| TERRAFORM_PYTEST_DIR             | $PWD/tests/terraform/pytest |

### Arguments to the automation script

These are values that can be specified through the environment variable
PYTEST_ARGS.

| Command line option | Description |
| ------------------- | ----------------------------------------------- |
| --nomock            | Use AWS, not mocked AWS services. |
| --alternate-profile | Configure an alternate profile in addition to default profile |
| --tf-dir=TF_DIR     | Directory of Terraform files under test; default: './tests' |

## Executing a Terraform test

The tardigrade-ci `Makefile` expects Terraform test modules to be under
the repo's `tests` directory.  There can be multiple sets of tests, each
under their own `tests` subdirectory.

If a test requires an initial test setup, then those Terraform "test setup"
files should be placed in the directory `prereq` under that test\'s
subdirectory.  For example:

```
.
├── tests
│   ├── create_all
│   │   ├── main.tf
│   │   └── prereq
│   │       └── main.tf
│   ├── create_groups
│   │   ├── main.tf

...
```

The `prereq` approach solves the problem where the top-level module has a
count/for_each dependency on the supporting resources being created in
the test.  It creates two terraform state files, one for the prereq and
one for the test config.

To verify that a Terraform test will work, bring up the default AWS mock
stack (`moto`) first, then execute the test:

```bash
make mockstack/up
make terraform/pytest

# To execute a specific set of tests, use the "-k" option and a string
# that will pattern match on the desired subdirectory name.  The "-k"
# option also allows booleans, e.g., "not" or "or".
#
# The following will match on the subdirectory "create_groups".
make terraform/pytest PYTEST_ARGS="-k groups"

# When testing is complete:
make mockstack/clean
```

To follow the requests moto receives while a test runs, view the
container's log in a separate window:

```bash
docker logs -f mockstack
```

## Potential CI/CD changes

These are suggested changes and may not apply to all repos:

1.  If the repo currently does not contain or use Python scripts,
    update `.gitignore` to add:

```bash
# Caching directory created by pytest.
tests/__pycache__/
```

2.  On GitHub, call the reusable `test.yml` workflow from
    [plus3it/actions-workflows](https://github.com/plus3it/actions-workflows).
    Its `mockstacktest` job runs `make mockstack/up`, `make mockstack/pytest`,
    and `make mockstack/clean`. Pin the workflow to a commit SHA:

```yaml
name: Run test jobs
on:
  pull_request:

jobs:
  test:
    uses: plus3it/actions-workflows/.github/workflows/test.yml@<commit-sha>
```

On other CI systems, run the same three targets, and run
`make mockstack/clean` even when the tests fail.
