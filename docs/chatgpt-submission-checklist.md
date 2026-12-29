# Seele directory release checklist

Follow the [submission guide](https://developers.openai.com/plugins/deploy/submission) and [plugin guidelines](https://developers.openai.com/plugins/plugin-guidelines). Keep test and production accounts separate.

## Prepare the workspace

- [ ] Provision a dedicated ordinary account without customer data, administrator privileges or a payment method. Test from a clean browser without relying on a staff member, magic link, OTP or MFA approval. If existing sign-in methods require intervention, resolve that with the identity provider before submission. Never add a login bypass.
- [ ] Use the normal Seele workspace to prepare the four [sample projects](chatgpt-review.md) in the first five results. Keep their names unique. Save a completed image and video UUID and the known River summary and count privately.
- [ ] Test the reset with a second reviewer. Use only the isolated, pre-funded Trail Demo workspace. If its task ended, start one authorized iteration from the Seele workspace, for example “Add a second forest path to this demo.” Check that it is processing. Do not schedule recurring builds. A new iteration may consume credits. Provide the tested self-service steps, budget limits and workspace link privately. If the reviewer cannot repeat this independently without payment, hold submission.
- [ ] Before each run, pipe a private JSON object from a secure credential source into `node chatgpt/reviewer.mjs --test` or `node chatgpt/reviewer.mjs --production` with Node 22. Fields are `token` (short-lived reviewer OAuth access token for that environment with read and stop scopes), `video` and `image` (distinct sample UUIDs), and `artifacts` (expected integer). Do not pass secrets on the command line or extract them from ChatGPT. Revoke the separate operator grant afterwards. The script only reads data. Verify media types and River text manually.
- [ ] Complete the [acceptance record](chatgpt-test-cases.md) on desktop and mobile. Recheck production after deployment. Record the [walkthrough](chatgpt-demo-script.md).

## Package and review

- [ ] Confirm the publisher identity, brand rights, organization, project, owner or Apps Management Write permission, supported countries and English listing. Review actual log retention, legal text and publication date with the privacy owner.
- [ ] Verify the public help page, support anchor and mailbox, terms and privacy links. Check that the generic MCP instructions remain separate.
- [ ] Run `python3 -m unittest discover -s tests`, `node --test tests/reviewer.test.mjs` and the [build and discovery checks](chatgpt.md). Inspect the three ZIP entries and their contents before uploading. Use the production package only.
- [ ] Upload at [Plugins](https://platform.openai.com/plugins). Check OAuth DCR settings and the challenge hostname. For the OpenAPI host, check the existing CODE4AGENT_CACHE key `openai-apps-challenge:openapi.seeles.ai` before setting the exact public proof. Never replace another active proof. Use the test hostname and test namespace only for rehearsal. Verify HTTPS GET at `/.well-known/openai-apps-challenge` returns the exact text without quotes or newlines. Missing configuration should return 404.
- [ ] Connect with the reviewer account. Inspect the four tool names, three read-only annotations and destructive stop flag. Resolve blocking findings and rescan. Confirm no purchase or generation actions.
- [ ] Enter [private instructions](chatgpt-review.md), credentials and the video URL separately. Check the imported five positive and three negative cases, commerce declaration and release notes. Verify the reviewer account will remain available for future checks. Obtain approval for the attestations and submission.
