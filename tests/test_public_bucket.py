from types import SimpleNamespace
from unittest.mock import patch

import botocore
import pytest

from snakemake_storage_plugin_s3 import StorageProvider, StorageProviderSettings


@pytest.mark.parametrize(
    "version,expected",
    [
        ("unsigned", botocore.UNSIGNED),
        ("s3v4", "s3v4"),
        (None, None),
    ],
)
def test_signature_version(version, expected):
    settings = StorageProviderSettings(signature_version=version)
    with patch("boto3.resource") as resource:
        StorageProvider.__post_init__(SimpleNamespace(settings=settings))
    assert resource.call_args.kwargs["config"].signature_version == expected


def test_explicit_unsigned_uses_plain_public_object_url():

    provider = SimpleNamespace(
        settings=StorageProviderSettings(
            signature_version="unsigned",
            endpoint_url="https://s3.example.org",
            region="us-east-1",
            access_key="test-key",
            secret_key="test-secret",
        )
    )
    StorageProvider.__post_init__(provider)
    client = provider.s3c.meta.client
    url = client.generate_presigned_url(
        "get_object", Params={"Bucket": "training-data", "Key": "dataset.csv"}
    )
    assert "dataset.csv" in url
    assert "?" not in url
