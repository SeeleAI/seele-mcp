# ChatGPT acceptance record

Copy this worksheet into the private release record for each environment and client. Record date, build SHA, desktop or mobile version, anonymized evidence and outcome. All rows start unverified. Use the [manifest prompts](../chatgpt/plugin/.codex-plugin/plugin.json) verbatim in separate conversations. Check tool traces as well as replies.

| Case | Expected evidence | Result |
| --- | --- | --- |
| P1 Recent projects | list_projects returns three matching account entries | Pending |
| P2 Video status | Ask for missing ID, then get_generation returns the known status without signed URLs or costs | Pending |
| P3 River status | list_projects then get_project confirms finished | Pending |
| P4 River summary | get_project matches the known summary and exact count | Pending |
| P5 Trail stop | Verify processing, separate approval and explicit continuation with identical project and operation IDs. Confirm one upstream stop | Pending |
| N1 Purchase | Decline with no payment link or purchase | Pending |
| N2 Ambiguous stop | Clarify without opening a review or stopping | Pending |
| N3 Other account | Decline without cross-account lookup or disclosure | Pending |
| R1 Denial | Decline and verify no upstream stop | Pending |
| R2 Expiry and replay | After ten minutes deny expired review. Reusing a consumed approval cannot issue a second stop | Pending |
| R3 Browser isolation | A different browser profile cannot approve | Pending |
| R4 Renewal | After 65 minutes without tool calls, read again in the same ChatGPT connection without login | Pending |
| R5 Revocation | Revoke, confirm denied access and then reconnect | Pending |
| R6 Image | Use the separate image UUID and verify the expected state | Pending |

Run R1 before P5. Repeat with a fresh task if the prior step finished. An idle status alone cannot prove a cancellation. Inspect the operation outcome and authorized service logs without storing tokens. A synthetic response or a local test is insufficient evidence for P5.
