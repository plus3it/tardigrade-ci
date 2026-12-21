"""Run Terraform plan/apply against each set of Terraform test files."""

import copy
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

MOCKSTACK_TF_PROVIDER_OVERRIDE = "tardigrade_ci_provider_override.tf.json"


@pytest.fixture(scope="function")
def tf_test_object(is_mock, tf_dir, tmp_path, aws_provider_override):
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

    def write_file(path, content):
        """Write content to path."""
        path.write_text(content)
        return str(path)

    def make_tf_test(tf_module):
        """Return a TerraformTest object for given module."""
        tf_test = tftest.TerraformTest(tf_module, basedir=str(tf_dir), env=None)
        extra_files = []

        # Create an override file that contain endpoints for all the services in use
        if is_mock:
            # Get the terraform objects from the test module
            tf_objects = parse_tf_module(tf_dir / tf_module)

            mock_provider = copy.deepcopy(aws_provider_override)
            mock_aws_provider = mock_provider["provider"]["aws"][0]

            # Get the aws providers from the terraform objects
            aws_providers = []
            for tf_object in tf_objects:
                aws_providers.extend(tf_aws_providers(tf_object))

            # Merge mock config into each discovered aws provider block so that
            # any attributes present in the original (e.g. alias, region) are
            # preserved while mock settings take precedence.
            mock_provider["provider"]["aws"].extend(
                {**provider, **mock_aws_provider} for provider in aws_providers
            )

            tf_provider_path = Path(tmp_path / MOCKSTACK_TF_PROVIDER_OVERRIDE)
            extra_files.append(
                write_file(tf_provider_path, json.dumps(mock_provider, indent=4))
            )
        tf_test.setup(extra_files=extra_files, upgrade=True, cleanup_on_exit=False)
        return tf_test

    return make_tf_test


@pytest.fixture(scope="function")
def aws_provider_override():
    """Return override config for mock aws provider."""
    endpoint = f"http://{MOCKSTACK_HOST}:{MOTO_PORT}"
    return {
        "provider": {
            "aws": [
                {
                    "skip_credentials_validation": True,
                    "skip_metadata_api_check": True,
                    "skip_region_validation": True,
                    "skip_requesting_account_id": True,
                    "s3_use_path_style": True,
                    "endpoints": {
                        "accessanalyzer": endpoint,
                        "account": endpoint,
                        "acm": endpoint,
                        "acmpca": endpoint,
                        "amp": endpoint,
                        "amplify": endpoint,
                        "apigateway": endpoint,
                        "apigatewayv2": endpoint,
                        "appautoscaling": endpoint,
                        "appconfig": endpoint,
                        "appflow": endpoint,
                        "appintegrations": endpoint,
                        "applicationinsights": endpoint,
                        "appmesh": endpoint,
                        "apprunner": endpoint,
                        "appstream": endpoint,
                        "appsync": endpoint,
                        "athena": endpoint,
                        "auditmanager": endpoint,
                        "autoscaling": endpoint,
                        "autoscalingplans": endpoint,
                        "backup": endpoint,
                        "batch": endpoint,
                        "budgets": endpoint,
                        "ce": endpoint,
                        "chime": endpoint,
                        "cloud9": endpoint,
                        "cloudcontrol": endpoint,
                        "cloudformation": endpoint,
                        "cloudfront": endpoint,
                        "cloudhsmv2": endpoint,
                        "cloudsearch": endpoint,
                        "cloudtrail": endpoint,
                        "cloudwatch": endpoint,
                        "codeartifact": endpoint,
                        "codebuild": endpoint,
                        "codecommit": endpoint,
                        "codegurureviewer": endpoint,
                        "codepipeline": endpoint,
                        "codestarconnections": endpoint,
                        "codestarnotifications": endpoint,
                        "cognitoidentity": endpoint,
                        "cognitoidp": endpoint,
                        "comprehend": endpoint,
                        "computeoptimizer": endpoint,
                        "configservice": endpoint,
                        "connect": endpoint,
                        "controltower": endpoint,
                        "cur": endpoint,
                        "dataexchange": endpoint,
                        "datapipeline": endpoint,
                        "datasync": endpoint,
                        "dax": endpoint,
                        "deploy": endpoint,
                        "detective": endpoint,
                        "devicefarm": endpoint,
                        "directconnect": endpoint,
                        "dlm": endpoint,
                        "dms": endpoint,
                        "docdb": endpoint,
                        "ds": endpoint,
                        "dynamodb": endpoint,
                        "ec2": endpoint,
                        "ecr": endpoint,
                        "ecrpublic": endpoint,
                        "ecs": endpoint,
                        "efs": endpoint,
                        "eks": endpoint,
                        "elasticache": endpoint,
                        "elasticbeanstalk": endpoint,
                        "elasticsearch": endpoint,
                        "elastictranscoder": endpoint,
                        "elb": endpoint,
                        "elbv2": endpoint,
                        "emr": endpoint,
                        "emrcontainers": endpoint,
                        "emrserverless": endpoint,
                        "events": endpoint,
                        "evidently": endpoint,
                        "finspace": endpoint,
                        "firehose": endpoint,
                        "fis": endpoint,
                        "fms": endpoint,
                        "fsx": endpoint,
                        "gamelift": endpoint,
                        "glacier": endpoint,
                        "globalaccelerator": endpoint,
                        "glue": endpoint,
                        "grafana": endpoint,
                        "greengrass": endpoint,
                        "guardduty": endpoint,
                        "healthlake": endpoint,
                        "iam": endpoint,
                        "identitystore": endpoint,
                        "imagebuilder": endpoint,
                        "inspector": endpoint,
                        "inspector2": endpoint,
                        "iot": endpoint,
                        "ivs": endpoint,
                        "ivschat": endpoint,
                        "kafka": endpoint,
                        "kafkaconnect": endpoint,
                        "kendra": endpoint,
                        "keyspaces": endpoint,
                        "kinesis": endpoint,
                        "kinesisanalytics": endpoint,
                        "kinesisanalyticsv2": endpoint,
                        "kinesisvideo": endpoint,
                        "kms": endpoint,
                        "lakeformation": endpoint,
                        "lambda": endpoint,
                        "lexmodels": endpoint,
                        "licensemanager": endpoint,
                        "lightsail": endpoint,
                        "location": endpoint,
                        "logs": endpoint,
                        "macie2": endpoint,
                        "mediaconnect": endpoint,
                        "mediaconvert": endpoint,
                        "medialive": endpoint,
                        "mediapackage": endpoint,
                        "mediastore": endpoint,
                        "memorydb": endpoint,
                        "mq": endpoint,
                        "mwaa": endpoint,
                        "neptune": endpoint,
                        "networkfirewall": endpoint,
                        "networkmanager": endpoint,
                        "opensearch": endpoint,
                        "opensearchserverless": endpoint,
                        "organizations": endpoint,
                        "outposts": endpoint,
                        "pinpoint": endpoint,
                        "pipes": endpoint,
                        "pricing": endpoint,
                        "qldb": endpoint,
                        "quicksight": endpoint,
                        "ram": endpoint,
                        "rbin": endpoint,
                        "rds": endpoint,
                        "redshift": endpoint,
                        "redshiftdata": endpoint,
                        "redshiftserverless": endpoint,
                        "resourceexplorer2": endpoint,
                        "resourcegroups": endpoint,
                        "resourcegroupstaggingapi": endpoint,
                        "rolesanywhere": endpoint,
                        "route53": endpoint,
                        "route53domains": endpoint,
                        "route53recoverycontrolconfig": endpoint,
                        "route53recoveryreadiness": endpoint,
                        "route53resolver": endpoint,
                        "rum": endpoint,
                        "s3": endpoint,
                        "s3control": endpoint,
                        "s3outposts": endpoint,
                        "sagemaker": endpoint,
                        "scheduler": endpoint,
                        "schemas": endpoint,
                        "secretsmanager": endpoint,
                        "securityhub": endpoint,
                        "serverlessrepo": endpoint,
                        "servicecatalog": endpoint,
                        "servicediscovery": endpoint,
                        "servicequotas": endpoint,
                        "ses": endpoint,
                        "sesv2": endpoint,
                        "sfn": endpoint,
                        "shield": endpoint,
                        "signer": endpoint,
                        "sns": endpoint,
                        "sqs": endpoint,
                        "ssm": endpoint,
                        "ssmcontacts": endpoint,
                        "ssmincidents": endpoint,
                        "ssoadmin": endpoint,
                        "storagegateway": endpoint,
                        "sts": endpoint,
                        "swf": endpoint,
                        "synthetics": endpoint,
                        "timestreamwrite": endpoint,
                        "transcribe": endpoint,
                        "transfer": endpoint,
                        "waf": endpoint,
                        "wafregional": endpoint,
                        "wafv2": endpoint,
                        "workspaces": endpoint,
                        "xray": endpoint,
                    },
                }
            ]
        }
    }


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
