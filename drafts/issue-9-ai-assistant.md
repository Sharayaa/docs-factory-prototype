---
title: AI Assistant
---

> **At a glance:** The AI Assistant is your virtual analyst and platform knowledge helper in AppsFlyer. Use it to uncover insights, measure performance, identify top and low performers, explore campaign trends, and understand visual insights like tables and charts, either by asking questions directly in the AI Assistant or by using Analyze with AI from My Dashboards to investigate specific charts in context.

<Embed title="AI Assistant" typeOfEmbed="youtube" url="https://www.youtube.com/embed/F9PDfKmoUEo" providerUrl="https://www.youtube.com" />

<div id="about-ai-assistant" />

## **About AI Assistant**

The AI Assistant is your self-service analytics and guidance companion, built to help you uncover insights and make smarter decisions with AppsFlyer. Use it side by side with your dashboard data to quickly explore and understand your marketing performance.

<Image align="center" alt="Animated demo of the AI Assistant chat window in AppsFlyer" src="https://files.readme.io/faf2113de852c5c8d3f66a41c1267a2c69b8704e05280ed4683374a569b0ba74-38726194531729.gif" width="645px" />

<div id="what-you-can-do" />

## **What you can do**

Ask the AI Assistant plain-language questions to get:

* **Data-related answers**: performance insights, campaign trends, top and low performers, and more, drawing on My Dashboards metrics and dimensions as well as AppsFlyer's growing set of connected data sources.
* **How-to guidance**: platform navigation, feature explanations, and setup help based on AppsFlyer's documentation.
* **Platform management, without switching screens**: check app settings, SDK integration status, audit OneLink templates and links, and review the health of your cost and ad revenue integrations, all from the chat. You can also create OneLink links by describing them in plain language. [NEEDS VERIFICATION]
* **Agent Hub run analysis**: ask questions about a completed Agent Hub run, right from where you're reviewing it. See <Anchor target="_blank" href="/marketers/docs/beta-agent-hub-overview#analyze-activity-with-ai-assistant">Agent Hub overview \[Beta]</Anchor> to learn more.

Responses can appear as text, tables, or charts, depending on what best fits your question.

<div id="where-to-open-it" />

## **Where to open it**

<Accordion title="How to use the AI assistant">

1. Click the sparkle AI star <Image alt="ai_star.png" src="https://files.readme.io/a370eeda521facc1222f69ce55c18be9b9d38f9153eb0c7f0ca0b52ea7c6d6d3-38724328822033.png" width="5.74%" /> in the navigation bar to open the chat window.
2. Ask a question. These can be:
   1. Picked from the suggested questions
   2. Type your own question. These can be:
      1. Data-related questions.
      2. How-to questions.
3. View the responses in text, table, or charts.
4. Use the follow-up suggestions to refine your analysis or question.

<div id="tip" />

> 👍 **Tip!**
>
> The AI assistant will respond differently depending on which page you ask the question on.
>
> * When using the chat in **My dashboards**, responses will be shown according to the selected apps unless you tell the AI otherwise.
> * In any other page, the answer will be provided based on the first app in the account, unless you tell the AI otherwise.
> * Up to 20 apps can be analyzed at a time.

<div id="other-features" />

### Other features

* The chat can be resized by clicking on the **expand** button.
* Use the **Copy** button to save responses if needed.
* Start a new conversation by clicking on the right side icon.

</Accordion>

<Accordion title="How to use Analyze with AI">

From any chart in My Dashboards

1. Hover over a widget.
2. Click the Analyze with AI <Image alt="ai_star.png" src="https://files.readme.io/a370eeda521facc1222f69ce55c18be9b9d38f9153eb0c7f0ca0b52ea7c6d6d3-38724328822033.png" width="5.74%" /> button.
3. Choose a predefined question (summary, trend explanation, comparison, etc.) or type your own.
4. The AI Assistant sidebar opens with the answer and suggested follow-up questions.
5. Continue the conversation to explore specific segments, metrics, or time ranges in more detail.

</Accordion>

<Accordion title="How to use AI Assistant in Agent Hub">

From a completed run in Agent Hub

1. Go to the Activity tab in Agent Hub.
2. Click **Analyze activity** on a completed run.
3. Ask your question. The AI Assistant opens with context from that run already loaded.

</Accordion>

<div id="conversation-history" />

## **Conversation History**

The AI Assistant keeps a history of your conversations so you can pick up where you left off instead of re-explaining context. Your history is private. Only you can see the conversations you've had; other users on your account can't view them.

**Where to find it:** Click the history icon next to the close (X) button on the AI Assistant chat window. This opens your conversation history as a side panel alongside the chat.

* Conversations from the last 30 days, listed newest to oldest.
* Each conversation is timestamped — current conversation, or the full date and time (e.g., *Feb 10, 3:15 PM*) for older conversations.
* Conversations older than 30 days are automatically removed from your history, unless pinned.
* Search within past conversations is available by conversation name.

**Managing conversations:**

* **Open** a conversation to view it in full.
* **Continue** a past conversation: new messages are added to that thread, and it moves back to the top of your list.
* **Rename** a conversation to make it easier to find later.
* **Pin** a conversation to keep it easily accessible near the top of your list.
* **Delete** a conversation you no longer need from your history view (it may still be stored in the database).

**Good to know:**

* When you reopen an older conversation, any data shown reflects the point in time it was originally retrieved. If you ask a new question in that conversation, the AI Assistant uses current data to answer it.
* A new chat starts automatically after a period of inactivity, when you click "New Chat," or when you sign in again. Your previous conversation is saved to history.

<div id="other-information" />

## **Other information**

<Accordion title="Permissions & admin controls">

* You must have access to the AppsFlyer platform and at least one app in your account.
* **Admin permissions** are needed to enable or disable the AI Assistant, from Account management (via the account menu in the top bar).

When disabled, the AI Assistant is unavailable to all users on the account.

</Accordion>

<Accordion title="Data and knowledge sources">

The AI Assistant is powered by OpenAI's large language models, combined with AppsFlyer's own data sets to keep answers accurate and relevant to your account.

The AI Assistant draws on several AppsFlyer data sets to generate its answers:

* **Knowledge Base and Developer Hub**: combined with your account-level information to provide accurate, relevant answers to how-to and setup questions.
* **AppsFlyer's platform data and tools**: the same dimensions and metrics available in My Dashboards, plus a growing set of MCP tools that connect the AI Assistant directly to live account data and platform actions, including My Apps and OneLink management, and analytics measurement. Learn more in <Anchor target="_blank" href="/marketers/docs/beta-appsflyer-mcp">AppsFlyer MCP [Beta]</Anchor>.

Any account, user, or app information used to generate answers is restricted and used only according to your permissions.

</Accordion>

<Accordion title="Feedback and opening a ticket">

<div id="feedback-and-improvements" />

### Feedback and improvements

Your feedback is essential for improving the AI Assistant. If a response is unclear, incomplete, or incorrect, you can share feedback using the thumbs up/down options or by adding a custom comment. You can also continue the conversation directly in chat to refine the answer. Every piece of feedback helps us enhance the assistant’s accuracy and effectiveness.

<div id="open-a-ticket-from-the-ai-assistant" />

### Open a ticket from the AI Assistant

You can contact AppsFlyer through the AI Assistant or from the top menu, **Help > Contact our team**. When you click **Contact our team**, the AI Assistant opens and asks how it can help. Enter your question to get an AI-generated answer first.

If the answer doesn’t resolve your issue, try asking in a different way and share more details about what you need. If several attempts don’t help, you can escalate to the AppsFlyer team.

You can ask the AI Assistant to route your request to the relevant team, for example:

* “Open a ticket to Support.”
* “Open a ticket to my CSM.”
* “Open a billing ticket.”
* “I need help from the Fraud team.”
* “Reach out to my Partners Solution representative.”

The AI Assistant reviews your request and routes the ticket to the relevant team, such as Support, Customer Success, Billing, or Fraud. It might ask follow-up questions before opening the ticket to make sure the team has the details needed to help you.

Only one ticket can be opened per AI Assistant session.

For the full list of teams and limitations, see <Anchor target="_blank" href="/marketers/docs/contact-appsflyer-through-the-ai-assistant">Contact AppsFlyer through the AI Assistant</Anchor>.

</Accordion>

<Accordion title="Limitations">

These limitations apply to both the AI Assistant and Analyze with AI:

| Name | Description |
| --- | --- |
| Question limits | Questions are limited to 500 characters. |
| Data use | Only data for your account and selected apps are used. No industry benchmarks or cross-account data are used. |
| Sessions | Sessions expire after 4 hours of inactivity or if you manually choose to start a new conversation. |
| Access | Only displays results for data and apps that the user has access to. |
| Unsupported | No recommendations, anomaly detection, predictive analytics, or predictions at this stage. |
| App scope | Up to 20 apps can be analyzed at a time. |
| OneLink link creation | Up to 10 OneLink links can be created per day, per account. This limit is shared between the AI Assistant and <Anchor target="_blank" href="/marketers/docs/beta-appsflyer-mcp">AppsFlyer MCP [Beta]</Anchor>. [NEEDS VERIFICATION] |

These additional limitations apply to Analyze with AI only:

| Name | Description |
| --- | --- |
| Custom metrics | Custom metrics are not supported. |
| Weekly and Monthly granularity | Weekly or monthly granularity is not supported. |

</Accordion>

<Accordion title="Opt-out">

Admins can toggle the AI Assistant on or off via the **Account & Profile**.  
Once enabled, the AI Assistant appears as a sparkle AI star icon on all platform pages.

To turn on or off the AI Assistant:

1. From the top bar, open the account menu (email address dropdown) > **Account & Profile.**
2. In the **AI Assistant activation** section, turn on or off the AI assistant.

</Accordion>

<Accordion title="Privacy/security">

*AppsFlyer AI can make mistakes. AI answers are based on your account's aggregated data. Your data is never stored or used to train AI models.*

</Accordion>

<div data-zendesk-anchors="h_01K3JQZ60KZ1FFE56BJ8VE6H33=about-ai-assistant h_01K3JQZWVFBRAQJJSA4JE4G9MS=what-you-can-do h_01K3JQZWVKJC9M6WTMD99BVHF3=where-to-open-it h_01K4A6BP6WXBFRH4BX53CDFSB9=tip h_01K4A7VTJF5KD1MDFTPJD515WE=other-features h_01KC3F9H3IYBC7E8F0A1B2C3D4=conversation-history h_01K3JQZWVTFZH26J2C14D1RCTM=other-information h_01M6GHC6N2JE2W5FN825DW9GBJ=feedback-and-improvements h_01M6GHC6N3WY65VBTS1MVZYSKW=open-a-ticket-from-the-ai-assistant" />
