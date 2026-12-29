# Intent Flow

Turn a project goal into a checkable decision. Use these six skills to agree on success criteria, spot missing cases and decide what to investigate when a feature ships but its outcome is uncertain.

## Try a decision

Ask Intent Next: “Our captions must lag by at most 250 ms. We measured 600 ms. Only total time is logged. Capture and rendering each normally take 100 ms. Either can stall by 400 ms. We have an hour in a simulator. What should we do next?”

Look for a comparison of both stalls and normal playback. Total latency alone cannot identify the slower stage.

## Pick a skill

- Intent Flow explains the method and routes a request.
- Intent Grill Me interviews you about outcomes, tradeoffs and evidence.
- Intent Scout proposes overlooked risks for an approved goal.
- Intent Map connects requirements to delivered work and proof.
- Intent Check reviews evidence against a use case and records objections. If an independent review is unavailable, use a fresh conversation or explicitly request a labelled self-check.
- Intent Next recommends one bounded task with an acceptance check.

## Data and permissions

The skills use the project material you supply or authorize the host to read. Provide a short redacted brief if file access is unavailable. The host can draft or update project documents with your permission. You decide what to approve. The directory edition includes instructions and templates only. It has no executable code, telemetry, external services, account requirements, background execution or persistent task tracker. Host processing and retention still apply. Avoid sharing confidential information in public support requests.

Free under the MIT license. [Project](https://github.com/Raider2000/intent-flow) · [Support](https://github.com/Raider2000/intent-flow/issues) · [Privacy](https://github.com/Raider2000/intent-flow/blob/main/docs/privacy-directory.md)

In Claude Code, start with `/intent-flow:intent-next` and your project question.
