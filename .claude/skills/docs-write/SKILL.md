---
name: docs-write
description: Draft the docs change for a triaged request (Step 3 of the docs factory). Runs only on GitHub issues labelled "triage: proceed". Writes either a changed copy of an existing KB article or a new article, from confirmed claims only, on a branch named after the issue, then hands off to the doc-reviewer skill. Use when the user runs /docs-write <issue number>.
---

# Docs write

You do Step 3 of the docs request workflow: locate the article and draft the change. You draft **only** what triage confirmed. A person reviews and approves every word later (Steps 4–5).

**Input:** a GitHub issue number, for example `/docs-write 2`.

## Hard rules

1. **Triage gate.** The issue must have the label `triage: proceed`. If it doesn't, say so in one line (name the label it has) and stop. Write nothing and post nothing.
2. **Confirmed facts only.** Every factual sentence must trace to one of these:
   - a claim the triage report marked **Confirmed**, with its quote;
   - a sentence in a live source article you fetched in this run.
3. **Unconfirmed claims.** Claims triage passed on as `[NEEDS VERIFICATION]` go into the draft with the marker inline, right after the sentence. Never drop the marker, and never reword the claim to sound more certain.
4. **Nothing invented.** Don't invent UI labels, menu paths, values, dates, links or screenshots. If the article needs something you can't source, leave a visible placeholder (`[TO CONFIRM: what is needed]`) and list it in the hand-off.
5. **Wording.** Say "change", not "update", when describing edits to an existing article.
6. **Failed fetches.** If a fetch fails, stop and say which one. Don't draft from memory.

## Revision mode (after review feedback)

If the issue has the label `review: changes requested`, this is a revision, not a first draft:
1. Read the reviewer's `CHANGES:` comment: the latest comment starting with `CHANGES:`.
2. Check out the existing branch with `git fetch origin && git checkout issue-<n> && git pull`. Don't create a new branch.
3. Change the draft only as the feedback asks. All hard rules still apply: if the feedback asks for a fact no source supports, add it as `[TO CONFIRM: ...]` and say so.
4. Add a `## Revision <date>` section to `reports/issue-<n>-draft.md`: the feedback, and a before/after of each change.
5. Commit `Revise draft for #<n> after review` and push. Post the same short comment as Step 5, with **What changed** describing the revision.
6. Labels: add `draft: ready for review`, remove `review: changes requested`. Return to `main`.

The triage gate (hard rule 1) still applies: the revision path sets `triage: proceed` again.

## Step 1: Read the ticket and the triage report

```
gh issue view <n> --json number,title,body,labels,url
```
Check the gate (hard rule 1). Then read `reports/issue-<n>-triage.md`. If it's missing, read the triage comment on the issue instead:
```
gh issue view <n> --comments
```
From the report, take:
- the type;
- the sources checked;
- the claim results;
- the target section, for a change;
- the `[NEEDS VERIFICATION]` list.

## Step 2: Fetch the sources again

Fetch every source the triage report cites, and the target article for a change:
```
python3 scripts/fetch_kb.py article <url>
```
Use only text from these fetches. If the target article has changed since triage (a different `UPDATED AT`), say so in the hand-off.

## Step 3: Draft

Read `rules/style-guide.md` and `rules/terminology.md`, if they exist, and follow them while drafting.

### Mode A: change to an existing article

1. Start from the fetched article. Convert the KB's Markdown export to the repository's file shape:
   - **Frontmatter:**
     - replace the export frontmatter (`updatedAt`, `agentTools`) with `title: <article title>`;
     - add nothing else;
     - never add `edited_at`.
   - **H1:** remove it, because the title lives in the frontmatter.
   - **At a glance:** keep the line as it is.
   - **Sibling pages:** remove the `# Sibling pages` list at the end, because the export adds it.
   - Keep everything else **byte for byte**, including HTML tables, `<div id>` anchors and component tags.
2. Apply the **smallest change** that does what the ticket asks, in the section the triage report named. Match the surrounding format. For example, inside an HTML table cell, add an `<li>` in the same style as its neighbours.
3. If the change needs a link to another KB article, use the same link style the article already uses. For example: `<Anchor target="_blank" href="/marketers/docs/<slug>">Title</Anchor>`.

### Mode B: new article

1. **Model the structure on the closest live article** the triage report named, for example a sibling partner article. Follow its heading order, so the new page fits its section.
2. Use ReadMe MDX:
   - frontmatter `title`;
   - no H1;
   - `> **At a glance:** <one sentence>` first;
   - `##` sections;
   - numbered steps, one action each;
   - **bold** UI labels;
   - `<Callout icon="far fa-circle-exclamation" theme="error">` for an Important callout. The first line of a callout is a `### Title`. A callout contains no tables or code blocks.
3. End with `## Related articles`, linking only to articles you fetched.
4. Carry each `[NEEDS VERIFICATION]` claim inline. Don't copy the other partner's values.
5. **Draft only sections that have sourced content.** Skip any section of the model article whose content you would have to invent, rather than filling it with placeholders.
   - List skipped sections in the report's **Not drafted** line.
   - Use `[TO CONFIRM: ...]` only inside a section you are drafting, for a single missing detail. At most 3 in the whole draft. If you need more, the request isn't ready: draft what you can and say so in the hand-off.

## Step 4: Save and commit on the ticket branch

1. Create the branch from `main`, named after the ticket:
   ```
   git checkout main && git pull
   git checkout -b issue-<n>
   ```
2. Save the draft:
   - Mode A: `drafts/issue-<n>-<article-slug>.md`
   - Mode B: `drafts/issue-<n>-<new-slug>.md`
3. Save `reports/issue-<n>-draft.md`: the full record for anyone who wants to audit. It is linked from the ticket, not posted. It contains:
   - **What changed:**
     - Mode A: a before/after block of the changed lines only.
     - Mode B: the outline, plus the model article it follows.
   - **Sources:** a table with one row per factual sentence you added or changed (`Sentence | Source (claim # or article) | Quote`).
   - **Open items:** every `[NEEDS VERIFICATION]` and `[TO CONFIRM]` in the draft.
   - **Not drafted:** sections skipped for lack of a source (Mode B).
4. Commit and push:
   ```
   git add drafts/issue-<n>-* reports/issue-<n>-draft.md
   git commit -m "Draft for #<n>: <short title>"
   git push -u origin issue-<n>
   ```

## Step 5: Post on the ticket

Post a **short** comment: 6 lines at most, readable in 15 seconds. Write it to a temporary file and post it with `gh issue comment <n> --body-file <file>`. Use this template, with no other content:
```
## Draft ready for review
**What changed:** <one sentence: the change, or "New article: <title>, modelled on <article>">
**Draft:** [<file name>](https://github.com/<owner>/<repo>/blob/issue-<n>/drafts/issue-<n>-<slug>.md) · **Sources and details:** [report](https://github.com/<owner>/<repo>/blob/issue-<n>/reports/issue-<n>-draft.md)
**Open items:** <count> to verify: <comma-separated short names>
**Not drafted:** <sections skipped, or "none">
**Next step:** review (Step 4).
```
Then:
```
gh issue edit <n> --add-label "draft: ready for review"
```
Finally, return to `main` (`git checkout main`).

## Step 6: Tell the user

End with:
- the issue URL;
- the branch;
- the draft path;
- the count of open items;
- the next command, `/doc-reviewer review <n>`.
