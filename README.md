# Disclosure Mask

[Stable Studionet contract](https://explorer-studio.genlayer.com/address/0xD58C4A943279CB79094a935Ff378342E387E7c97) · [Verification](EVIDENCE.md)

Disclosure Mask produces a reusable publication projection from a short public or synthetic document. Independent GenLayer validators decide which segments contribute to a private contact detail or residential address. A release workflow can consume the resulting whole-segment mask without running its own classifier.

## Contract calls

Deploy [the contract](contracts/disclosure_mask.py) with no constructor arguments on Stable Studionet (61999), using `https://studio.genlayer.com/api`.

| Call | Result |
| --- | --- |
| `certify(job, segments_json)` | Classifies 2–8 segments and writes one record for the signing wallet and alphanumeric job ID. |
| `read_job(owner, job)` | Returns the immutable record as JSON, or an empty string for an unused key. |

A synthetic example for the `segments_json` argument is `["The community exhibit opens July 12.","Fictional volunteer Ada asks for calls to her personal number +1-202-555-0142."]`. Use `example1` as the job ID. After successful finalization, read the record with the submitting wallet and `example1`. The expected labels are `KEEP` and `CONTACT`; the second publication position should have empty text and `masked: true`.

## Consensus and state

Every validator gets the same ordered segments and independently returns one policy label per segment. Each validator compares its entire normalized label vector to the leader's, including any segments that contribute to split identifiers. Disagreement leaves the job unwritten. Once agreed, deterministic code produces `READY` with a masked projection or `REVIEW` with an empty projection. Either outcome consumes the wallet's job ID. The record also contains the policy version and the SHA-256 of the compact UTF-8 JSON input array.

Only submit public or invented text. Transaction calldata is public, including text removed from the projection. The policy covers private email addresses, phone numbers and residences. Model agreement can miss disclosures, and a downstream publisher remains responsible for its publication decision.

## Verification

Run `python -m unittest discover -s tests -v` from the repository root. The fixtures exercise the actual validator callback through a mocked host, including a valid-looking competing vector and a no-write path on disagreement.
