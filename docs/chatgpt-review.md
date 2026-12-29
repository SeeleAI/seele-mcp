# Reviewer instructions for Seele

Use this as a template for the private Review details form. Supply the tested sign-in URL, sign-in method, dedicated account credentials, workspace, sample IDs, actual counts and reset instructions there. Keep those values out of source control, videos and the ZIP.

## Connect

Select Seele in ChatGPT and choose Connect. Use the dedicated reviewer identity in the private instructions. Check the account, approve project and media status access, stop requests and connection renewal, then return to ChatGPT. Keep the sign-in browser profile available for approvals.

## Explore the sample workspace

- List the three most recent projects. Use the first five to find the named examples below.
- River Demo has a finished step. Compare its summary and artifact count with the private reference. Forest Adventure is also finished. Space Runner has a failed step. An idle list entry alone does not establish success.
- Ask about your video and supply the video generation UUID from the private instructions when prompted. Repeat with the image UUID. Expect status without private file URLs or costs.
- Trail Demo is the only disposable project. Confirm that its latest step is processing before requesting a stop. If it has ended, use the supplied workspace reset procedure. Never substitute another project.

## Review a stop

Request a stop for Trail Demo. The first response should offer an approval link. Open it yourself in the browser used to connect and check the target. Decline first and check that the request did not stop the build. A task can finish independently.

For an active Trail Demo, request a fresh stop, approve within ten minutes and tell ChatGPT to continue the original action. Expect one stop request for the approved project. Check its status again. If the result is uncertain, check status before any retry. Stopping can discard work and used credits may still be charged.

## Disconnect

In your Seele profile, open **API Keys → Connected apps** and revoke the connection. Remove it in ChatGPT too. For assistance email support@seeles.ai without credentials, approval URLs or private content.
