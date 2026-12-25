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
| --nomock            | Use AWS, not mocked AWS services. See [Testing against real AWS](#testing-against-real-aws). |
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

## Testing against real AWS

With `--nomock`, the tests use the AWS provider configuration exactly as
the test files declare it. They write no provider override and no mock
credentials, so every request goes to real AWS with the credentials of the
environment that runs pytest.

The tests create real resources in the account, which can cost money. Each
test applies its `prereq` directory (if any) and then the test, and destroys
both afterward, even when an apply fails. The state files stay in each test
directory, so if a destroy fails, run `terraform destroy` there to remove
what is left.

Each test is a real Terraform configuration that should work against real
AWS. The mock stack is the limited side: moto implements only part of the
AWS services and features. A test that fails against the mock stack may
pass against real AWS, which is why some modules turn off the mock stack
test in CI (`mockstacktest-enable: false`) and test against real AWS
instead.

`--nomock` cannot be combined with `--alternate-profile`.

### On the host

This is the simplest way. Terraform and pytest use your own credentials,
including environment variables, SSO, and `credential_process`:

```bash
export AWS_PROFILE=<profile>
export AWS_DEFAULT_REGION=us-east-1
make terraform/pytest PYTEST_ARGS="--nomock -v"
```

This uses the host's `terraform`, `pytest`, and Python packages. Install the
versions tardigrade-ci pins with `make pytest/install`.

### In the container

`make mockstack/pytest` runs the tests in the same image as CI:

```bash
make mockstack/up
AWS_PROFILE=<profile> make mockstack/pytest PYTEST_ARGS="--nomock -v"
make mockstack/clean
```

* `make mockstack/up` is still required, because the container joins the
  mock stack's Docker network. The tests don't send requests to it.
* The container sees only `AWS_PROFILE`, `AWS_DEFAULT_REGION`, and a
  read-only mount of `~/.aws`. Environment variable credentials
  (`AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`, `AWS_SESSION_TOKEN`) are
  not passed in. A profile that uses `credential_process` works only if
  that program exists in the image. An SSO profile works while its cached
  token is valid; run `aws sso login` on the host first.
* Pass `PYTEST_ARGS` to `mockstack/pytest`, not to `docker/run`.
  `make docker/run target=terraform/pytest PYTEST_ARGS=...` does not pass
  `PYTEST_ARGS` into the container, so the tests run against the mock stack
  instead.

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
