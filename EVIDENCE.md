# Stable Studionet evidence

The deployment reached `FINALIZED` and its leader receipt reports `SUCCESS`.
Three of five vote entries were `agree`. The deployed source matched the source in this repository byte for byte.

- [Deployment transaction](https://explorer-studio.genlayer.com/transactions/0x46f3c8ff8bd188ff4f405feb98d74e55c8e32051353fff85a206c608d351da89)
- [Deployment receipt](evidence/deploy-receipt.json)
- [Deployed source digest](evidence/deployed-source.json)

The earlier legacy envelope was rejected with `FeesDistributionMissing` before consensus. The [rejection receipt](evidence/legacy-deploy-receipt.json) records that attempt. The successful deployment used the live fee policy through `genlayer-js@2.2.0`. The deposit used faucet test tokens.

The first certification envelope proposed a phase limit outside the allowed range of 30–600. The [rejection receipt](evidence/certify-rejected-receipt.json) records the pre-consensus failure.

## Certification transaction

The [example1 certification](https://explorer-studio.genlayer.com/transactions/0xbabdcf3d7f2b4bfc7379afa573664e9e08889b5d1ffb6a10a5ac31d3786d5134) reached `FINALIZED / SUCCESS`. Three of five vote entries were `agree`. The [finalized readback](evidence/certify-readback.json) is `READY`. It preserves the public event announcement and masks the segment with the fictional personal phone number.

[Certification receipt](evidence/certify-receipt.json) · [Finalized-state observation](evidence/certify-status.json)
