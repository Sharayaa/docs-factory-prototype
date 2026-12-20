# Docs factory prototype

A prototype that takes a documentation request from ticket to reviewed draft. It uses Claude Code skills, GitHub Issues and the public AppsFlyer Knowledge Base. A person approves every change before anything is written.

**Status:** in progress. This README is a skeleton and is filled in as each step is built.

## What is real and what is dummy

- **Real:** the public AppsFlyer Knowledge Base at support.appsflyer.com, which the agent reads through its `llms.txt` index and `.md` article files.
- **Dummy:** every ticket in this repo's Issues is invented for the demo, including the partner "Tarinsash".
- This is an independent prototype built for a job application. It is not an AppsFlyer product and is not affiliated with AppsFlyer.

## The workflow

| # | Stage | Status |
|---|---|---|
| 1 | Intake: read the ticket; work out the type and audience | In progress |
| 2 | Source check: check each claim against the live KB; give a verdict | In progress |
| 3 | Write: draft the change or new article from confirmed claims only | In progress |
| 4 | Agentic review: dry run against style and terminology rules | Reused: [Doc Review Agent](https://github.com/Sharayaa/doc-review-agent) |
| 5 | Human review: the writer approves changes by number | Ends here |
| 6 | Ship: branch, preview, pull request, merge | Future |

A diagram and run instructions will be added here.
