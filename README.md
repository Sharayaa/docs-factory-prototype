# Docs factory prototype

A prototype that takes a documentation request from ticket to reviewed draft. It uses Claude Code skills, GitHub Issues and the public AppsFlyer Knowledge Base (KB). Every claim is checked against the live KB before anyone writes, and a person approves every change before it is applied.

This is an independent prototype built for a job application. It is not an AppsFlyer product and is not affiliated with AppsFlyer.

## What is real and what is dummy

- **Real:**
  - the public AppsFlyer KB at support.appsflyer.com, which the agent reads through its `llms.txt` index and the `.md` copy of each article;
  - the GitHub API calls (issues, comments, labels, branches) and the GitHub Pages previews.
- **Dummy:**
  - every ticket in this repo's Issues is invented for the demo, including the partner "Tarinsash";
  - replies "from the PM" on a ticket are written by the repo owner and marked as dummy replies.
- **Public stand-ins:** the rule files in `rules/` are paraphrased from the Google developer documentation style guide and from conventions visible on the public KB. In production, they would be replaced with the team's internal style guide. The skills don't change.

## The workflow

| # | Stage | Skill | Status |
|---|---|---|---|
| 1 | Intake: read the ticket; work out the type and audience | `docs-request-triage` | Built |
| 2 | Source check: check each claim against the live KB; give a verdict | `docs-request-triage` | Built |
| 3 | Write: draft the change or new article from confirmed claims only | `docs-write` | Built |
| 4 | Agentic review: dry run against the style and terminology rules; publish a preview | `doc-reviewer review` | Built, adapted from the [Doc Review Agent](https://github.com/Sharayaa/doc-review-agent) |
| 5 | Human review: a person approves fixes by number on the ticket | `doc-reviewer respond` | Built |
| 6 | Ship: pull request, ReadMe preview, merge | None | Future |

### Diagram

The diagram shows each skill call, each tool or script it calls, what it writes, and the label it sets. Labels are the hand-off: each skill checks for its label before doing anything.

```mermaid
%%{init: {"theme": "base", "themeVariables": {"background": "#ffffff", "primaryColor": "#ffffff", "primaryTextColor": "#000000", "primaryBorderColor": "#333333", "lineColor": "#8a8a8a", "textColor": "#000000", "clusterBkg": "#f6f8fa", "clusterBorder": "#8a8a8a", "titleColor": "#000000", "edgeLabelBackground": "#ffffff"}}}%%
flowchart TD
  %% ---------- Intake ----------
  subgraph INTAKE["Intake"]
    REQ(["Requester<br/>PM, developer, product marketing or support"]):::person
    ADAPT["Jira or Zendesk intake adapter"]:::future
    FORM[/"GitHub issue from the Docs request form<br/>type, audience, article link, request, claims, role"/]:::out
    REQ --> FORM
    ADAPT -.->|"future"| FORM
  end

  %% ---------- Steps 1-2 ----------
  subgraph TRIAGE["Steps 1-2: Intake and source check"]
    T0["Skill call<br/>/docs-request-triage N"]:::skill
    T1[["gh issue view N"]]:::tool
    KB[("Public AppsFlyer KB<br/>llms.txt index and .md articles")]:::ext
    T2[["fetch_kb.py search TERMS<br/>fetch_kb.py article URL"]]:::tool
    TF["Fetch failed<br/>post nothing and stop"]:::stop
    T3["Check each claim and quote the source<br/>Confirmed, Partly confirmed,<br/>Contradicted, Not in KB"]:::skill
    T5[/"Triage comment on the issue<br/>reports/issue-N-triage.md"/]:::out
    T4{"Verdict"}:::decision
    L_INFO(["label: triage: needs info"]):::label
    L_NOCH(["label: triage: no change"]):::label
    L_PROC(["label: triage: proceed"]):::label
    T0 --> T1 --> T2 --> T3 --> T5 --> T4
    KB -->|"live fetch"| T2
    T2 -->|"error"| TF
    T4 -->|"a claim is wrong,<br/>partly right or unsourced"| L_INFO
    T4 -->|"KB already covers it"| L_NOCH
    T4 -->|"every claim confirmed"| L_PROC
  end
  FORM --> T0
  L_INFO --> ASK(["Requester answers<br/>the one question"]):::person
  L_NOCH --> ANS(["Requester gets the answer<br/>or the existing article"]):::person
  ASK -.->|"re-triage"| T0

  %% ---------- Step 3 ----------
  subgraph WRITE["Step 3: Write"]
    W0["Skill call<br/>/docs-write N<br/>runs only on triage: proceed"]:::skill
    W2[["git checkout -b issue-N"]]:::tool
    W3[["fetch_kb.py article URL<br/>every cited source again"]]:::tool
    W4{"Change or<br/>new article?"}:::decision
    W5["Mode A: smallest change<br/>to the live article"]:::skill
    W6["Mode B: new article modelled<br/>on the closest live article"]:::skill
    W7[/"drafts/issue-N-slug.md<br/>reports/issue-N-draft.md<br/>NEEDS VERIFICATION markers kept"/]:::out
    W8[["git commit and git push<br/>branch issue-N"]]:::tool
    W9[/"Comment: Draft ready for review"/]:::out
    L_DRAFT(["label: draft: ready for review"]):::label
    W0 --> W2 --> W3 --> W4
    W4 -->|"change"| W5 --> W7
    W4 -->|"new"| W6 --> W7
    W7 --> W8 --> W9 --> L_DRAFT
  end
  L_PROC --> W0

  %% ---------- Step 4 ----------
  subgraph REVIEW["Step 4: Agentic review"]
    R0["Skill call<br/>/doc-reviewer review N<br/>runs only on draft: ready for review"]:::skill
    R1[["git checkout issue-N<br/>git merge origin/main"]]:::tool
    R2{"Change or<br/>new article?"}:::decision
    R3[["fetch_kb.py article URL<br/>live base: review changed lines only"]]:::tool
    RULES[("rules/style-guide.md<br/>rules/terminology.md")]:::ext
    R4["Dry run: numbered fixes,<br/>each cites a rule;<br/>MEANING tag if it could change meaning"]:::skill
    R5[/"reports/issue-N-review.md"/]:::out
    R6[["render_preview.py<br/>publish_preview.sh"]]:::tool
    PAGES[("GitHub Pages<br/>previews/issue-N/")]:::ext
    R7[/"Comment: verdict, preview link,<br/>top fixes, reply options"/]:::out
    L_AWAIT(["label: review: awaiting approval<br/>the agent stops here"]):::label
    R0 --> R1 --> R2
    R2 -->|"change"| R3 --> R4
    R2 -->|"new: every line"| R4
    RULES --> R4
    R4 --> R5 --> R6 --> R7 --> L_AWAIT
    R6 --> PAGES
  end
  L_DRAFT --> R0

  %% ---------- Step 5 ----------
  subgraph HUMAN["Step 5: Human review"]
    H0(["Writer with write access<br/>replies on the issue"]):::person
    H1["Skill call<br/>/doc-reviewer respond N<br/>runs only on review: awaiting approval"]:::skill
    H2{"Reply"}:::decision
    H3["Apply only the approved fixes<br/>bare APPROVE never applies a MEANING fix"]:::skill
    H4[/"git diff, commit and push<br/>preview published again<br/>comment: fixes applied and skipped"/]:::out
    L_APPR(["label: review: approved"]):::label
    H5[/"Comment: feedback received,<br/>back to drafting"/]:::out
    L_CHG(["labels: review: changes requested<br/>and triage: proceed"]):::label
    H6[["git push origin --delete issue-N<br/>gh issue close N"]]:::tool
    H7["Reply lists the accepted forms<br/>and stops"]:::stop
    H0 --> H1 --> H2
    H2 -->|"APPROVE or<br/>APPROVE 1 3"| H3 --> H4 --> L_APPR
    H2 -->|"CHANGES: text"| H5 --> L_CHG
    H2 -->|"DISCARD: reason"| H6
    H2 -->|"anything else"| H7
  end
  L_AWAIT --> H0
  L_CHG -.->|"revision mode, same branch"| W0

  %% ---------- Step 6 ----------
  subgraph SHIP["Step 6: Ship (future)"]
    S1["Open a pull request"]:::future
    S2["ReadMe preview"]:::future
    S3["Merge and publish"]:::future
    S1 --> S2 --> S3
  end
  L_APPR -.-> S1

  classDef person fill:#fff4d6,stroke:#b38600,color:#000
  classDef skill fill:#dbe9ff,stroke:#1f5fbf,color:#000
  classDef tool fill:#eeeeee,stroke:#555555,color:#000
  classDef out fill:#e3f5e1,stroke:#2e7d32,color:#000
  classDef label fill:#f1e4ff,stroke:#6a3fa0,color:#000
  classDef ext fill:#ffffff,stroke:#333333,color:#000
  classDef stop fill:#fde2e2,stroke:#b42318,color:#000
  classDef decision fill:#ffffff,stroke:#333333,color:#000
  classDef future fill:#ffffff,stroke:#999999,color:#666666,stroke-dasharray:5 5
```

**How to read the diagram:**

| Shape | Means |
|---|---|
| Yellow pill | Person |
| Blue box | Skill call, or a step inside a skill |
| Grey box with double sides | Tool or script call |
| Green slanted box | Output: a file or an issue comment |
| Purple pill | GitHub label: the hand-off to the next skill |
| White cylinder | External source or store |
| Diamond | Decision |
| Red box | Stop |
| Dashed box or arrow | Future work, or a loop back to an earlier step |

### Labels

| Label | Set by | Means |
|---|---|---|
| `audience: support` / `audience: developer` | Triage | Who reads the article. The prototype can only search the support KB. |
| `triage: needs info` | Triage | A claim is wrong, partly right or not in the KB. The requester gets one question. |
| `triage: no change` | Triage | The KB already answers the question or covers the topic. |
| `triage: proceed` | Triage, or `respond` after `CHANGES:` | Every claim is confirmed. Drafting can start. |
| `draft: ready for review` | Write | A draft is on branch `issue-N`. |
| `review: awaiting approval` | Review | The dry run is posted. The agent waits for a person. |
| `review: changes requested` | Respond | The writer asked for changes. The next `docs-write` run is a revision. |
| `review: approved` | Respond | The approved fixes are applied. Ready for Step 6. |

## The skills

Each skill is a `SKILL.md` file in `.claude/skills/`. Each one does one step, checks for its label first, and stops at a clear hand-off.

### `docs-request-triage N`: Steps 1–2

- **Reads:** the issue form and any comments since the last triage.
- **Does:**
  - classifies the request (new article, change or question) and the audience;
  - splits the request into separate claims;
  - checks each claim against the live KB and quotes the source sentence;
  - for a new article, checks whether an existing article already covers it.
- **Verdict rules, in order:**
  1. Any claim contradicted or partly confirmed: **Needs info.** Wrong claims always go back to the requester, even if an existing article covers the topic.
  2. Any claim not in the KB: **Needs info.** The requester's word alone isn't a source.
  3. The KB already covers it: **No change.**
  4. Every claim confirmed: **Proceed.**
- **Writes:** one triage comment, `reports/issue-N-triage.md` and the labels. It never drafts.

### `docs-write N`: Step 3

- **Gate:** the issue must have `triage: proceed`.
- **Does:** fetches every cited source again, then drafts on branch `issue-N`:
  - **Change:** the smallest change to the live article. Everything else is kept byte for byte.
  - **New article:** follows the structure of the closest live article and drafts only sections that have a source.
- Claims confirmed only by the requester carry `[NEEDS VERIFICATION]`. A missing detail becomes `[TO CONFIRM: ...]`.
- **Writes:** `drafts/issue-N-<slug>.md`, `reports/issue-N-draft.md` (one source row per sentence added), a 6-line comment and the label.
- **Revision mode:** if the issue has `review: changes requested`, it changes the existing draft only as the `CHANGES:` comment asks.

### `doc-reviewer review N`: Step 4

- **Gate:** the issue must have `draft: ready for review`.
- **Does:**
  - a dry run against `rules/style-guide.md` and `rules/terminology.md`; every fix is numbered and cites a rule;
  - tags a fix **[MEANING]** if it could change what the article says;
  - for a change, reviews only the lines the draft adds or changes;
  - never touches `[NEEDS VERIFICATION]` or `[TO CONFIRM]` markers: those are for the PM.
- **Writes:** `reports/issue-N-review.md`, a rendered preview on GitHub Pages, a short verdict comment and the label. Then it stops.

### `doc-reviewer respond N`: Step 5

- **Gate:** the issue must have `review: awaiting approval`.
- **Reads:** the first reply after the review from a person with write access to the repo. Comments from anyone else are ignored.

| Reply | What happens |
|---|---|
| `APPROVE` | Applies every wording fix, and no [MEANING] fix. If the review proposed no fixes, it only approves. |
| `APPROVE 1 3 5-6` | Applies only those fixes, including any [MEANING] fix named |
| `CHANGES: <text>` | Sends the draft back to `docs-write` |
| `DISCARD: <reason>` | Deletes the branch and closes the issue |
| Anything else | Replies with the accepted forms and does nothing |

## Scripts

| Script | Used by | What it does |
|---|---|---|
| `scripts/fetch_kb.py` | All skills | `search <terms>` lists KB articles from the `llms.txt` index. `article <url>` prints an article's Markdown with its URL and update date. Any fetch error exits with status 1, so the skill stops instead of guessing. |
| `scripts/render_preview.py` | `doc-reviewer` | Renders a draft to an HTML page with ReadMe components. With `--base`, it highlights the changed text. |
| `scripts/publish_preview.sh` | `doc-reviewer` | Publishes the preview to the `gh-pages` branch and prints its URL. |

## Demo tickets

| Ticket | Request | Path through the workflow |
|---|---|---|
| [#1](https://github.com/Sharayaa/docs-factory-prototype/issues/1) | New article: attribution lookback windows | Needs info: two claims contradicted by the live KB |
| [#2](https://github.com/Sharayaa/docs-factory-prototype/issues/2) | Explain that late installs count as organic | Proceed → one-row change drafted → review (0 fixes) → `APPROVE` → approved with no fixes to apply |
| [#3](https://github.com/Sharayaa/docs-factory-prototype/issues/3) | Question: lookback when a link has no lookback parameter | No change: the KB answers it |
| [#4](https://github.com/Sharayaa/docs-factory-prototype/issues/4) | New article: Integrate with Tarinsash | The full loop: needs info → dummy PM reply → re-triage: proceed → new article drafted → review (4 fixes) → `APPROVE 1 4` → fixes applied |
| [#5](https://github.com/Sharayaa/docs-factory-prototype/issues/5) | New article: change the click-through lookback for a non-SRN partner | No change: an existing article has the steps |
| [#6](https://github.com/Sharayaa/docs-factory-prototype/issues/6) | Question: steps to create a OneLink link with the AI Assistant | No change: the OneLink article has the steps |
| [#9](https://github.com/Sharayaa/docs-factory-prototype/issues/9) | AI Assistant: add OneLink link creation and its daily limit (the demo video) | Needs info: the requested limit contradicts the KB → PM confirms it is wrong → still needs info until the PM gives the correct limit → proceed → change drafted → review (0 fixes, 2 claims left for the PM) → `APPROVE` → approved |

#7 and #8 are earlier recording attempts of #9, closed.

## How to run it

### Prerequisites

- [Claude Code](https://code.claude.com), signed in.
- The [GitHub CLI](https://cli.github.com) (`gh`), signed in to an account with write access to this repo.
- Python 3 and git.
- GitHub Pages turned on for the `gh-pages` branch (for previews).

Run every command from the repo root. Claude Code finds the skills in `.claude/skills/`.

### 1. Open a ticket

In this repo, go to **Issues** > **New issue** > **Docs request**. List each fact you want in the docs as a separate claim. Note the issue number.

### 2. Run the skills in order

Interactive: run `claude` in the repo root, then type one command at a time and check the ticket after each.

```
/docs-request-triage 7        # always first
/docs-write 7                 # only if triage set "triage: proceed"
/doc-reviewer review 7        # only if the issue has "draft: ready for review"
```

### 3. Reply on the issue

Comment on the issue with `APPROVE`, `APPROVE <numbers>`, `CHANGES: <text>` or `DISCARD: <reason>`. Then run:

```
/doc-reviewer respond 7
```

If triage asks a question, answer it in an issue comment and run `/docs-request-triage 7` again.

### Headless runs

The demo runs used headless mode with a fixed list of allowed tools, so the agent can't run anything else. Triage needs only the issue and KB tools:

```bash
claude -p "/docs-request-triage 7" --permission-mode acceptEdits \
  --allowedTools "Bash(gh issue view:*)" "Bash(gh issue comment:*)" "Bash(gh issue edit:*)" \
  "Bash(python3 scripts/fetch_kb.py:*)" "Read" "Write" "Edit" < /dev/null
```

Writing and review also need git and the preview scripts:

```bash
T=("Bash(gh issue view:*)" "Bash(gh issue comment:*)" "Bash(gh issue edit:*)" "Bash(gh repo view:*)"
   "Bash(python3 scripts/fetch_kb.py:*)" "Bash(python3 scripts/render_preview.py:*)"
   "Bash(scripts/publish_preview.sh:*)"
   "Bash(git fetch:*)" "Bash(git checkout:*)" "Bash(git pull:*)" "Bash(git merge:*)"
   "Bash(git add:*)" "Bash(git commit:*)" "Bash(git push:*)" "Bash(git status:*)"
   "Bash(git diff:*)" "Bash(git log:*)" "Bash(ls:*)" "Bash(mkdir:*)" "Read" "Write" "Edit")

claude -p "/docs-write 7" --permission-mode acceptEdits --allowedTools "${T[@]}" < /dev/null
claude -p "/doc-reviewer review 7" --permission-mode acceptEdits --allowedTools "${T[@]}" < /dev/null
claude -p "/doc-reviewer respond 7" --permission-mode acceptEdits --allowedTools "${T[@]}" < /dev/null
```

A `DISCARD:` reply also needs `"Bash(gh issue close:*)"`.

## Repository layout

```
.claude/skills/      the three skills
.github/ISSUE_TEMPLATE/docs-request.yml   the request form
rules/               style and terminology rules (public sources)
scripts/             KB fetcher, preview renderer, preview publisher
reports/             triage reports on main; draft and review reports on each issue-N branch
drafts/              drafts, on each issue-N branch
```
