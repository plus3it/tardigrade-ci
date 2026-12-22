"""Run Terraform plan/apply against each set of Terraform test files."""

import glob
import json
import os
from pathlib import Path

import hcl2
import pytest
import tftest

AWS_DEFAULT_REGION = os.getenv("AWS_DEFAULT_REGION", default="us-east-1")
MOCKSTACK_HOST = os.getenv("MOCKSTACK_HOST", default="localhost")
MOTO_PORT = "4615"
MOCKSTACK_ENDPOINT = f"http://{MOCKSTACK_HOST}:{MOTO_PORT}"

MOCKSTACK_TF_PROVIDER_OVERRIDE = "tardigrade_ci_provider_override.tf.json"

# Settings for every aws provider block when testing against the mock stack.
# The endpoints are added after "terraform init"; see mock_endpoints().
MOCK_AWS_PROVIDER = {
    "skip_credentials_validation": True,
    "skip_metadata_api_check": True,
    "skip_region_validation": True,
    "skip_requesting_account_id": True,
    "s3_use_path_style": True,
}


@pytest.fixture(scope="function")
def tf_test_object(is_mock, tf_dir, tmp_path):
    """Return function that will create tf_test object using given subdir."""

    def parse_tf_module(tf_module):
        """Parse all tf files in directory."""
        tf_objects = []
        for file in glob.glob(f"{tf_module}/*.tf"):
            with open(file, "r", encoding="utf8") as handle:
                tf_objects.append(
                    hcl2.load(
                        handle,
                        serialization_options=hcl2.SerializationOptions(
                            strip_string_quotes=True
                        ),
                    )
                )
        return tf_objects

    def tf_aws_providers(tf_object):
        """Return list of aws provider configs."""
        aws_providers = []
        for provider in tf_object.get("provider", []):
            if "aws" in provider:
                aws_providers.append(provider["aws"])
        return aws_providers

    def make_tf_test(tf_module):
        """Return a TerraformTest object for given module."""
        tf_test = tftest.TerraformTest(tf_module, basedir=str(tf_dir), env=None)

        if not is_mock:
            tf_test.setup(upgrade=True, cleanup_on_exit=False)
            return tf_test

        # Get the aws providers from the terraform objects in the test module
        aws_providers = []
        for tf_object in parse_tf_module(tf_dir / tf_module):
            aws_providers.extend(tf_aws_providers(tf_object))

        # Merge mock config into each discovered aws provider block so that
        # any attributes present in the original (e.g. alias, region) are
        # preserved while mock settings take precedence.
        mock_providers = [MOCK_AWS_PROVIDER] + [
            {**provider, **MOCK_AWS_PROVIDER} for provider in aws_providers
        ]
        tf_provider_path = Path(tmp_path / MOCKSTACK_TF_PROVIDER_OVERRIDE)

        # The endpoints block only accepts the services the installed aws
        # provider knows, so init with the mock config first, then point
        # every service the provider supports at the mock stack.
        tf_test.setup(
            extra_files=[write_override(tf_provider_path, mock_providers)],
            upgrade=True,
            cleanup_on_exit=False,
        )
        endpoints = mock_endpoints(tf_test)
        write_override(
            tf_provider_path,
            [{**provider, "endpoints": endpoints} for provider in mock_providers],
        )
        return tf_test

    return make_tf_test


def write_override(path, aws_providers):
    """Write the aws provider override file to path."""
    path.write_text(json.dumps({"provider": {"aws": aws_providers}}, indent=4))
    return str(path)


def mock_endpoints(tf_test):
    """Return an endpoint for every service the installed aws provider supports."""
    schema = json.loads(tf_test.execute_command("providers", "schema", "-json").out)
    aws_schema = next(
        provider_schema
        for source, provider_schema in schema["provider_schemas"].items()
        if source.endswith("/hashicorp/aws")
    )
    services = aws_schema["provider"]["block"]["block_types"]["endpoints"]["block"][
        "attributes"
    ]
    return {service: MOCKSTACK_ENDPOINT for service in services}


def test_modules(subdir, monkeypatch, tf_test_object):
    """Run plan/apply against a Terraform module found in tests subdir."""
    monkeypatch.setenv("AWS_DEFAULT_REGION", AWS_DEFAULT_REGION)

    tf_test = None
    prereq_tf_test = None
    try:
        # Run the Terraform module in "prereq" before executing the test
        # itself.
        if Path(subdir / "prereq").exists():
            prereq_tf_test = tf_test_object(str(subdir / "prereq"))
            prereq_tf_test.apply()

        # Apply the plan for the module under test.
        tf_test = tf_test_object(str(subdir))
        tf_test.apply()
    except tftest.TerraformTestError as exc:
        pytest.exit(
            reason=f"catastropic error running Terraform 'apply': {exc}",
            returncode=1,
        )
    finally:
        # Destroy the resources for the module under test, then destroy the
        # "prereq" resources, if a "prereq" subdirectory exists.
        if tf_test:
            tf_test.destroy()
        if prereq_tf_test:
            prereq_tf_test.destroy()
