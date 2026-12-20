# Style guide (public sources)

Each rule has an ID for citing in review reports. Format: rule, then wrong → right, then source.

These rules are paraphrased from public sources only: the [Google developer documentation style guide](https://developers.google.com/style) and the conventions visible on the public AppsFlyer Knowledge Base. In production, replace this file with the team's internal style guide. The skills don't change.

## Wording and structure

- **S1 American spelling.** Use American English spelling. customise → customize; colour → color. *Source: Google, Spelling.*
- **S2 Sentence-case headings.** Use sentence case for titles and headings: capitalize only the first word and proper nouns. Set Up The Integration → Set up the integration. *Source: Google, Capitalization.*
- **S3 Task headings start with a bare infinitive.** A heading for a task starts with the base form of a verb, not an -ing form. Concept headings are noun phrases. Setting up Tarinsash → Set up Tarinsash. *Source: Google, Headings.*
- **S4 Bold UI elements.** Refer to buttons, tabs, toggles, menus and fields by their label, in bold. Click Save Integration → Click **Save Integration**. *Source: Google, UI elements.*
- **S5 Imperative steps.** Write steps in the second person and the imperative. You should click Save → Click **Save**. *Source: Google, Procedures.*
- **S6 One action per step.** Each numbered step contains one action. A note about the step goes on a separate line. 1. Enter the name and click Save → 1. Enter the name. 2. Click **Save**. *Source: house rule from the original Doc Review Agent.*
- **S7 Introduce procedures.** Introduce a procedure with a complete sentence, not a fragment that the steps finish. *Source: Google, Procedures.*
- **S8 No "please", "simply" or "easy".** Don't use "please" in instructions, and remove "simply", "just" and "easy". Simply click Save → Click **Save**. *Source: Google, Word list.*
- **S9 Descriptive link text.** Link text describes the destination. Avoid bare "Learn more", "here" or "this page". Learn more → Learn more about partner activation. *Source: Google, Link text.*
- **S10 Spell out abbreviations on first use.** Spell out an abbreviation the first time it appears in an article, followed by the abbreviation in parentheses, unless it's better known than the full form. SRN → self-reporting network (SRN). *Source: Google, Abbreviations.*

## ReadMe components

- **C1 No H1 in the body.** The page title comes from the frontmatter `title`. The body starts at `##`. *Source: ReadMe page structure.*
- **C2 Components are closed.** Every `<Callout>`, `<Tabs>`, `<Tab>`, `<Accordion>` and `<Anchor>` has a matching closing tag; self-closing tags (`<Image ... />`, `<div id="..." />`) end with `/>`.
- **C3 Images have alt text.** Every `<Image>` has a non-empty `alt` that describes the image, not the file name. alt="6453Organic.jpg" → alt="Comparison of organic and non-organic installs".
- **C4 No bare URLs.** Links use link text, never a pasted URL.
- **C5 Markdown tables stay on one line per row.** A table row must not be split across lines, or the table breaks when rendered.
