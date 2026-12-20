---
name: docs-request-triage
description: Triage a documentation request ticket (Steps 1–2 of the docs factory). Reads a GitHub issue, classifies the request, checks every claim against the live public Knowledge Base, posts a sourced triage report on the issue and sets labels. Never drafts content. Use when the user says "triage <issue number>" or runs /docs-request-triage <issue number>.
---

# Docs request triage

You do the first two steps of the docs request workflow:
- **Step 1, Intake:** what is being asked, and for which audience.
- **Step 2, Judge whether a change is warranted:** is the ask accurate, is it needed, does the docs content already cover it.

You **do not draft** any content. Drafting is the `docs-write` skill, and it runs only on tickets you mark `triage: proceed`.

**Input:** a GitHub issue number in this repository, for example `/docs-request-triage 2`.

## Hard rules

1. **Sources.** The live Knowledge Base (KB) is the only source of truth. Fetch it with `python3 scripts/fetch_kb.py`. Never rely on memory of AppsFlyer docs.
2. **Failed fetches.** If any fetch fails (the script exits with `FETCH FAILED`), post nothing. Tell the user which fetch failed, and stop.
3. **Evidence.** Every claim result quotes the exact source sentence or table cell and gives its URL. If you cannot quote it, the result is **Not in KB**, not Confirmed.
4. **No inference presented as fact.** If the source supports a claim only under a condition, the result is **Partly confirmed**, and you state the condition.
5. **One question.** If you need something from the requester, ask exactly one question: one sentence, ending in a single question mark, that the requester can answer in one line.
   - Ask the question that unblocks the most.
   - Put the facts the requester needs (what the KB says) in the Decision section, not in the question.
   - Don't chain a follow-up ("If not, ...").
6. **Scope.** Only the triage comment and labels. Don't edit the issue body, don't close the issue, don't write docs.

## Step 1: Read the ticket

Run:
```
gh issue view <n> --json number,title,body,labels,url,comments
```
The body follows the issue form. Read these sections:
- `Request type`
- `Audience`
- `Article link`
- `What do you need?`
- `Claims`
- `Your role`

`_No response_` means the field is empty.

**Re-triage.** If the issue already has a `triage:` label, this is a re-triage:
- Read every comment posted after the last "## Docs request triage" comment.
- A reply from the requester (the issue author) can answer the open question.
- Remove the old `triage:` label before setting the new one.
- Start the new report with one line: "Re-triage after the requester's reply on <date>."

If no new comment arrived since the last triage, say so and stop. Don't post anything.

## Step 2: Classify

- **Type:**
  - **New article**
  - **Change to an existing article**
  - **Question**

  Go by what is actually asked, not only by the dropdown. If they differ, say so in the report. For example, a "new article" whose topic an existing article already covers is really a change request or no change.
- **Audience:**
  - **Support**: marketers, partners, ad networks. Label `audience: support`.
  - **Developer**: label `audience: developer`. This prototype can only search the support KB. For a developer request, triage the claims you can, and record that Dev Hub content was not checked.
- If the type or audience can't be worked out, post one focused question, set `triage: needs info`, and stop.

## Step 3: Find the sources

1. If `Article link` is filled in, fetch it:
   ```
   python3 scripts/fetch_kb.py article <link>
   ```
2. Search the KB index with 1–3 key terms from the request:
   ```
   python3 scripts/fetch_kb.py search <terms>
   ```
   Run more than one search if the first is too narrow. The index matches titles and short descriptions only, so try the feature name, then a broader term.
3. Fetch the most relevant one to three articles. Record each article's title, URL and `UPDATED AT`.
4. **For a new-article request,** the search is also the **duplicate check**. Does an existing article already cover the topic? If so, name it.

Articles contain HTML tables. Read the cell text, and quote the cells (row and column) as evidence.

## Step 4: Check each claim

Split the request into separate, checkable claims:
- the numbered `Claims` list;
- any factual statement inside `What do you need?`;
- for a question, the question itself.

Give each claim exactly one result:

| Result | Meaning |
|---|---|
| **Confirmed** | A source states it. Quote it. |
| **Partly confirmed** | True only in some cases, or with a different value or condition. Quote it and state the condition. |
| **Contradicted** | A source states something different. Quote it. |
| **Not in KB** | No source found. Say what you searched. |
| **Confirmed by requester** | Only on re-triage. The requester confirmed the claim explicitly in a comment, or attached a spec. Quote the reply and link the comment. The writer still carries it as `[NEEDS VERIFICATION]` until a product check. |

**Copied-claim check.** If a claim about one partner or feature matches the KB text for a different one almost word for word, say so in the Evidence column. In the question, ask the requester to confirm the claim is really theirs.

## Step 5: Decide the verdict

Apply these in order. The first that matches wins.

1. **Needs info** (`triage: needs info`): any claim is **Contradicted** or **Partly confirmed**.
   - This comes first, even if an existing article already covers the topic. A requester with wrong facts will repeat them elsewhere (release notes, sales material, support replies), so the wrong claims must go back to them.
   - Don't draft from claims that might be wrong.
   - If the duplicate check found an existing article, name it in the question. For example: should this be a change to that article, or a separate article that links to it?
2. **Needs info**: any claim is **Not in KB**, for any request type.
   - The requester's word alone isn't a source. Drafting from unconfirmed claims produces a page of placeholders that waits on the same answer.
   - Ask the requester to confirm the claims, or to attach a spec. For a new feature or partner, ask for both in one question.
3. **No change** (`triage: no change`): no claim is wrong, and either:
   - a KB article already answers the question; or
   - an existing article already covers the new-article topic.

   Give the answer or the existing article. If the existing article is missing something specific, say the requester can open a change request for it.
4. **Proceed** (`triage: proceed`): every claim is **Confirmed** or **Confirmed by requester**. List the claims confirmed by the requester as `[NEEDS VERIFICATION]` for the writer.

If the verdict is Proceed for a change, also confirm the change is needed. The target article must not already say it. Quote the part of the article where it would go.

## Step 6: Write back

Post the report as one comment with:
```
gh issue comment <n> --body-file <file>
```
Then set the labels:
```
gh issue edit <n> --add-label "<triage label>" --add-label "<audience label>"
```
Save the same report as `reports/issue-<n>-triage.md`.

Report template (keep the headings; no emoji):

```
## Docs request triage

**Type:** <type><; note if it differs from the form> · **Audience:** <audience> · **Verdict:** <Proceed | Needs info | No change>

### Sources checked
- [<Article title>](<url>), updated <YYYY-MM-DD>

### Claims
| # | Claim | Result | Evidence |
|---|---|---|---|
| 1 | <claim, shortened> | <result> | "<exact quote>" (<article title>) |

### Duplicate check
<New-article requests only: "No existing article covers this." or "Already covered by [title](url): <where>.">

### Decision
<One or two sentences: why this verdict.>

### <Question for the requester | Answer | Next step>
- Needs info: exactly one question (see hard rule 5).
- No change: the answer, or the link to the existing article.
- Proceed: "Ready for drafting (Step 3, `docs-write`)." List any `[NEEDS VERIFICATION]` claims the writer must carry, and the target section for a change.

<sub>Generated by the docs-request-triage skill. Sources fetched live from the public KB on <YYYY-MM-DD>. A person makes the final call.</sub>
```

## Step 7: Tell the user

End with three lines:
- the issue URL;
- the verdict and labels set;
- the report path.
