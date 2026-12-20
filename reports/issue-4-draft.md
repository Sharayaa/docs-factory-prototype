# Draft report: issue #4, Integrate with Tarinsash

**Mode:** B (new article) · **Draft:** `drafts/issue-4-tarinsash-campaign-configuration.md` · **Drafted:** 2026-12-21

## What changed

New article: **Tarinsash campaign configuration**, modelled on [Tencent AMS campaign configuration](https://support.appsflyer.com/marketers/docs/tencent-ams-campaign-configuration.md). The model's `UPDATED AT` (2026-11-09T15:23:23Z) hasn't changed since triage.

Outline:
1. At a glance
2. Setting up Tarinsash: prerequisite, setup steps, how to edit an existing integration
3. Integration tab
   - General settings: credentials, plus an Important callout on refreshing the token
4. Related articles

Differences from the model:
- The Tencent article puts each tab in an `<Accordion>`. The draft uses `##`/`###` sections instead, following the docs-write MDX rules.
- The Tencent "Note" (📘) becomes an Important `<Callout>`, because a missed refresh affects the integration.
- The model's step 1 holds two actions (new and edit). The draft splits the edit path into its own line.
- No partner logo, because there's no source for one.

## Sources

| Sentence | Source | Quote |
|---|---|---|
| At a glance: "Set up the Tarinsash integration in AppsFlyer, including the credentials it needs and the access token you must refresh." | Ticket body + claims 1–3 | "Please add a setup article so advertisers can connect it." (describes the article; it makes no claim of its own) |
| Prerequisite: account with the partner | Tencent AMS article (generic platform step) | "**Prerequisite:** An account with the partner. If you don't have an account, contact the partner to open one before setting up the integration." |
| Steps 1–4 and the toggle note | Tencent AMS article (generic platform steps) | "In AppsFlyer, go to **Collaborate > Partner Integrations > Marketplace** tab." / "Select the relevant app." / "Search for the partner and select **Integrate**." / "In the **Integration** tab, turn on the **Activate partner** toggle." / "The toggle **must stay on (active) as long as you work with the partner**." |
| Step 5: complete General settings | Tencent AMS article (generic platform step) | "Complete the configuration using the relevant tabs, as described below." (narrowed to the only section drafted) |
| To edit an existing integration | Tencent AMS article (generic platform step) | "(**To edit an existing integration:** Go to **Collaborate > Partner Integrations > Active integrations** tab.)" |
| Credentials: account\_id, user\_action\_set\_id, access\_token | Claim 1 (requester's reply) | "The credentials are `account_id`, `user_action_set_id` and `access_token`." |
| Get the values from Tarinsash if you don't have them | Claim 1 (implied by "credentials from Tarinsash" in the ticket) + Tencent AMS sentence pattern | Ticket: "the advertiser needs three credentials from Tarinsash" |
| access\_token is valid for 30 days | Claim 2 (requester's reply) | "The `access_token` is valid for 30 days." |
| Refresh manually every 30 days in General settings on the Integration tab | Claim 3 (requester's reply) | "The advertiser refreshes it manually every 30 days, in **General settings** on the Integration tab." |
| Related: Set up an integrated partner | Fetched 2026-12-21 (updated 2026-12-07) | Title: "Set up an integrated partner" |
| Related: Partner activation/deactivation | Fetched 2026-12-21 (updated 2026-11-04) | Title: "Partner activation/deactivation" |

## Open items

`[NEEDS VERIFICATION]` (source: requester's comment only, no public spec):
1. **Credentials:** `account_id`, `user_action_set_id`, `access_token` (claim 1).
2. **Token lifetime:** `access_token` valid for 30 days (claim 2).
3. **Manual refresh:** every 30 days, in **General settings** on the Integration tab (claim 3).

`[TO CONFIRM]`: none.

Reviewer notes:
- **Setup steps:** steps 1–4 are AppsFlyer's generic partner-setup steps, taken from the Tencent AMS article. They assume Tarinsash is listed in the Marketplace. The ticket calls Tarinsash "a new integrated partner", but triage didn't confirm the listing.
- **Title:** "Tarinsash campaign configuration" follows the sibling-page naming pattern. The ticket's title ("Integrate with Tarinsash") is the alternative.

## Not drafted

These sections are in the model, but there's no source for Tarinsash, so the draft leaves them out:
- Enable View-Through attribution
- Default postbacks
- In-app event settings
- Attribution link tab
- Cost tab
- Ad revenue tab
- Permissions tab
- Token-expiry consequences (the Tencent note says postbacks fail) and agency-managed traffic
