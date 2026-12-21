# Snakemake storage plugin: s3

A Snakemake storage plugin for S3 API storage (AWS S3, MinIO, etc.).
For documentation and usage instructions, see the [Snakemake plugin catalog](https://snakemake.github.io/snakemake-plugin-catalog/plugins/storage/s3.html).

To read objects that a bucket owner has made public without sending AWS
credentials, pass `--storage-s3-signature-version unsigned`. By default,
requests continue to use boto3's usual signing and credential resolution.
