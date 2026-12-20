# Review: drafts/issue-4-tarinsash-campaign-configuration.md
Mode: New article · Rules: rules/style-guide.md, rules/terminology.md

## S3: Task headings start with a bare infinitive
| # | Line | Original | Proposed | Also fixes |
|---|------|----------|----------|------------|
| 1 | 7 | `## Setting up Tarinsash` | `## Set up Tarinsash` | |

## S6: One action per step
| # | Line | Original | Proposed | Also fixes |
|---|------|----------|----------|------------|
| 2 | 15 | `3. Search for the partner and select **Integrate**.` | `3. Search for the partner.` / `4. Select **Integrate**.` (later steps renumber 4→5, 5→6) | |

## S7: Introduce procedures
| # | Line | Original | Proposed | Also fixes |
|---|------|----------|----------|------------|
| 3 | 11 | `**To set up a new integration:**` | `**To set up a new integration, follow these steps:**` | |

## S9: Descriptive link text
| # | Line | Original | Proposed | Also fixes |
|---|------|----------|----------|------------|
| 4 | 17 | `<Anchor target="_blank" href="/marketers/docs/partner-activation-deactivation">Learn more</Anchor>` | `<Anchor target="_blank" href="/marketers/docs/partner-activation-deactivation">Learn more about partner activation</Anchor>` (link target unchanged) | |

## [MEANING] fixes
| # | Line | Original | Proposed | Why it could change meaning |
|---|------|----------|----------|-----------------------------|
| — | — | — | — | None |

## Open for the PM (not changed by review)
- Line 26: credentials **account\_id, user\_action\_set\_id, and access\_token** `[NEEDS VERIFICATION]` (claim 1)
- Line 31: **access\_token** valid for 30 days `[NEEDS VERIFICATION]` (claim 2)
- Line 31: manual refresh every 30 days, in **General settings** on the **Integration** tab `[NEEDS VERIFICATION]` (claim 3)

## Observations (no rule cited)
- Line 29: the callout heading is `###`, the same level as its parent section **General settings** (line 24), so it shows up as a sibling section in the page outline. Consider bold text instead of a heading.
- Line 28: the callout uses `theme="error"`, while the draft report calls it an "Important" callout. Check that the theme matches the KB convention for important notes.
- Lines 13–15: the steps assume Tarinsash is listed in the Marketplace; the draft report notes triage didn't confirm the listing.

## Summary
4 fixes (4 wording, 0 [MEANING]); 3 items open for the PM.
