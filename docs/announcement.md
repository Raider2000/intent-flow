# What should your coding agent do after the tests pass?

In a recent project, we deliberately interrupted a daily workflow. The process reported the failure and recovered when we restored it. One question was still open. Did the person relying on it actually see the warning?

That distinction changes the next task. You can spend another afternoon improving error handling or run one end-to-end check at the screen where the warning needs to appear.

I built **Intent Flow** to help coding agents make that choice. Before implementation, you describe who needs what and agree on the evidence that would convince you it works.

The new `/intent-next` command reads that agreement alongside the specs, implementation and recorded observations. It recommends one next action, explains why it comes first and tells you how to check the result. A project can ask for that recommendation automatically after each milestone. You decide what gets done.

The failure test is an example from early use of the method. The new selector still needs field testing.

Try it on a spec you shipped last week. What did your agent suggest, and would you have picked the same task?

[Intent Flow on GitHub](https://github.com/Raider2000/intent-flow) · [Worked example](https://github.com/Raider2000/intent-flow/blob/HEAD/examples/tool-library/next.md)
