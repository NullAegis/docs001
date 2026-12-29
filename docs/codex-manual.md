# Codex 手册（Markdown）（1/6）

[全书目录](../CATALOG.md) · [上一章 · 9 月 28 日至 10 月 2 日](whats-new/september-28-october-2-2026.md) · [下一章 · Codex 手册（Markdown）](codex-manual--part-2.md)

<details>
<summary>本章目录</summary>

- [Find By Topic](#section-1)
- [Surfaces and experiences](#section-2)
- [Execution Model and Workflows](#section-238)
- [Fast mode](#section-252)

</details>

<a name="section-1"></a>

## Find By Topic

- `pricing`, `plans`, `ChatGPT`, `API key`, `Plus`, `Pro`, `Business`, `Enterprise`, `Edu`, `feature maturity`, `what's new`: [Surfaces and experiences](codex-manual.md#surfaces-and-modes)
- `prompting`, `model selection`, `threads`, `context window`, `multi_agent`, `subagents`, `projects`, `long-running work`, `/plan`, `workflow`: [Execution Model and Workflows](codex-manual.md#section-238)
- `approval_policy`, `sandbox_mode`, `permissions`, `permission profiles`, `network access`, `read-only`, `workspace-write`, `danger-full-access`, `security`, `cyber`: [Approvals, Sandboxing, and Security](codex-manual--part-2.md#section-459)
- `config.toml`, `.codex/config.toml`, `auth.json`, `ChatGPT sign-in`, `API key login`, `models`, `providers`, `model_reasoning_effort`: [Configuration, Authentication, and Models](codex-manual.md#configuration-auth-and-models)
- `codex exec`, `codex cloud`, `codex mcp`, `worktrees`, `cloud environments`, `internet access`, `Voice`, `remote connections`, `web search`, `image generation`: [CLI, IDE, App, and Cloud Behavior](codex-manual.md#surface-behavior)
- `AGENTS.md`, `skills`, `plugins`, `plugin packaging`, `plugin marketplace`, `hooks`, `Docs MCP`, `rules`, `Code Review rules`, `custom prompts`, `MCP`, `GitHub integration`, `GitLab integration`, `Slack integration`: [Customization, Skills, Rules, MCP, and Integrations](codex-manual.md#customization-and-tooling)
- `sdk`, `noninteractive`, `app-server`, `scheduled tasks`, `github-action`, `CI`, `auth in CI`: [Noninteractive and Programmatic Interfaces](codex-manual.md#automation-and-programmatic-interfaces)
- `Linux`, `Ubuntu`, `Debian`, `Fedora`, `Windows`, `WSL`, `enterprise`, `managed configuration`, `Amazon Bedrock`, `RBAC`, `data residency`, `OSS`: [Platform, Enterprise, and Caveats](codex-manual--part-6.md#section-2272)

<a name="section-2"></a>

## Surfaces and experiences

<a id="surfaces-and-modes"></a>

Entry points, plans, supported surfaces, maturity, and high-level product framing.

<a name="section-3"></a>

### Chat and Work are now in one place

Source: [Chat and Work are now in one place](whats-new/chat-and-work.md)

The tools you used in the Work tab are now available in any ChatGPT conversation. You can go from a quick question to building a site, creating slides, or taking action on the web without switching modes.

Codex remains separate in the ChatGPT desktop app.

This change is rolling out to Plus, Pro, and Business users on the web, desktop, and mobile. On Enterprise, the rollout will start in beta, and admins can choose which roles get access.

<a name="section-4"></a>

#### Choose how long ChatGPT thinks

You can start on **Instant**. For more complex tasks, ChatGPT can switch to higher reasoning automatically or suggest it and let you decide.

To [choose a reasoning level](use-chatgpt-for-work.md#choose-how-long-chatgpt-thinks) yourself, select the model name in the message box and move the slider. At **Medium** or higher, ChatGPT can create and edit files in the cloud and use its built-in browser to take action on the web. You can switch back to **Instant** at any point.

<a name="section-5"></a>

#### Check your shared usage

On Plus, Pro, and Business, ChatGPT and Codex now share a [usage allowance](pricing.md#included-usage). Text replies on Instant don’t count toward it. If ChatGPT switches to higher reasoning or generates an image, that step counts even if you started on Instant.

Go to **Settings** → **Usage** to see how much you have left and when your allowance resets. You can keep chatting on Instant after you reach your limit.

<a name="section-6"></a>

### ChatGPT on the web

Source: [ChatGPT on the web](web.md)

Use ChatGPT on the web to research, analyze, and create files.

<a name="section-7"></a>

### Create your dot in the ChatGPT mobile app

Source: [Create your dot in the ChatGPT mobile app](whats-new/dots-october-9-2026.md)

You can now create your dot in the ChatGPT mobile app. Give it a name,
customize its appearance, and connect plugins, all from your phone. You can
also choose to open ChatGPT directly to your dot’s conversation, so it’s
ready when you want to pick up where you left off.

<a name="section-8"></a>

#### Bring your dot into your Codex work

Your dot can start work in Codex and follow up on existing threads. It can
search across your ChatGPT conversations and use context from
your existing Codex threads and automations. It’s also better at deciding
when to continue an existing Codex thread and when to start a new one,
helping keep related work together.

Your dot can read and edit ChatGPT Work automations, too. Ask it to review
what’s scheduled or update a recurring task as your needs change.

<a name="section-9"></a>

#### Other improvements

- **Faster, smoother work:** Cloud browsing and sidebar loading are faster.
  We’ve reduced pauses while waiting for replies, smoothed transcript
  scrolling and animations, and fixed an issue that could cause excessive
  network usage.
- **Fewer unnecessary notifications:** Fixed extra phone notifications
  while you’re already using ChatGPT.
- **Clearer conversations on the web:** Improved code blocks and attachments,
  and fixed character rendering in Safari and Firefox. Threads your dot
  manages can rename themselves as the work changes, with fewer redundant
  “created task” messages.
- **More reliable setup:** Fixed Outlook setup getting stuck and added
  autofill for email verification codes.
- **Easier review and recovery:** Plan guidance is clearer, and you can retry
  activity that fails to load. Safety banners are more stable on the web,
  and approval buttons no longer get clipped or hidden by oversized Gmail
  previews.
- **More reliable Enterprise access:** Fixed access issues on the web and
  when starting a voice call.

<a name="section-10"></a>

### DevDay 2026

Source: [DevDay 2026](whats-new/devday-2026.md)

<a name="section-11"></a>

#### ChatGPT

<a name="section-12"></a>

#### Meet your dot

Dots are always-on agents that take on ongoing responsibility. Give your dot a goal and define what it can do on its own. It works across connected apps on its own computer, keeps making progress between conversations, and brings back results for your review. It reaches out when a decision needs your judgment. Dots are rolling out gradually to eligible accounts.

[Meet your dot](dots.md)
[Availability](dots.md#access)
[Admin guide](enterprise/dots-admin-guide.md)

<a name="section-13"></a>

#### Work across devices

Start a new synced ChatGPT Work task on desktop and continue on web or mobile. An online, connected computer can run steps that need its local files and tools. Existing tasks keep their original mode.

[Continue a chat across devices](use-chatgpt-for-work.md#continue-work-across-devices)
[Set up sync](enterprise/cloud-local-access.md)

<a name="section-14"></a>

#### ChatGPT Space

Bring files and Pages together. Draft and revise with ChatGPT, edit your work directly, and invite collaborators to view, comment, or edit.

[Get started](space/getting-started.md)
[Pages](space/pages.md)
[Work with the agent](space/agents.md)
[Collaboration](space/collaboration.md)
[Admin guide](enterprise/chatgpt-space.md)

<a name="section-15"></a>

#### Codex

<a name="section-16"></a>

#### Astra Ultrafast in Codex

Use GPT-6 Astra Ultrafast in Codex and ChatGPT Work on the Pro $500/month plan and eligible Enterprise and Edu plans. Enterprise owners control access; workspaces requiring inference residency outside the US aren't eligible.

[Ultrafast mode](agent-configuration/speed.md#ultrafast-mode)
[Plans and usage](pricing.md)

<a name="section-17"></a>

#### Reusable cloud environments

Describe your development setup, let Codex prepare and test it, then publish the environment. New tasks start in isolated workspaces using the prepared filesystem. Continue cloud tasks from web, mobile, or desktop while your computer sleeps.

[Cloud environments](environments/cloud-environments.md)

<a name="section-18"></a>

#### Codex Security Cloud

Scan connected GitHub repositories or monitor new commits with the Security Cloud plugin, available in research preview. Review findings, validation evidence, and patches before creating a draft pull request.

[Set up Security Cloud](security/setup.md)
[Threat model](security/threat-model.md)

<a name="section-19"></a>

#### Sites & plugins

<a name="section-20"></a>

#### Sign in with ChatGPT

Let users sign in with ChatGPT and, for eligible Plus and Pro users, use their ChatGPT plan for AI requests in your app. Commercial sign-in is in a limited trial with selected partners. ChatGPT plan usage is available to open-source partners and selected private clients.

[Quickstart](https://developers.openai.com/siwc/quickstart)
[Open-source apps](https://developers.openai.com/siwc/token-sharing-open-source)

<a name="section-21"></a>

#### Sites with connected data

Build a Site that uses each visitor's own connected apps. Plugins in Sites are available for workspace-private Sites where enabled; visitors choose their accounts and consent to access.

[Build with plugins](sites.md#load-visitor-data-via-plugins)
[Sharing and access](sites.md#control-access-and-secrets)

<a name="section-22"></a>

#### Plugin Extensions

Add sidebar apps, conversation panels, file viewers and editors, and forms to ChatGPT. Composer mentions are available only in the desktop app. Free and Go web extensions are coming soon. Package the interface alongside your plugin's tools and skills.

[Build extensions](https://developers.openai.com/plugins/build/extensions)
[Package a plugin](https://developers.openai.com/plugins/build/plugins)

<a name="section-23"></a>

#### MCP Events

Let users ask ChatGPT to monitor updates from your MCP server and act when matching events arrive. ChatGPT supports webhook delivery from the draft MCP Events specification.

[Build event subscriptions](https://developers.openai.com/plugins/build/mcp-events)

<a name="section-24"></a>

#### Website annotations

Choose what people can select, attach useful context, and add controls to preview changes before sending feedback to ChatGPT. The Browser Annotation API works in supported desktop app browsers.

[Annotations Extensibility](annotations-extensibility.md)

<a name="section-25"></a>

#### API

<a name="section-26"></a>

#### GPT-6.1 Sol

GPT-6.1 Sol offers near-Astra performance at a lower cost for complex coding and professional work. Use it in the API and Codex, where available. It supports Multi-agent beta in Responses and EU data residency with Standard, Flex, and Batch processing.

[API model](https://developers.openai.com/api/docs/models/gpt-6.1-sol)
[Codex availability](models.md#gpt-61-sol)
[Multi-agent beta](https://developers.openai.com/api/docs/guides/responses-multi-agent)

<a name="section-27"></a>

#### Astra Ultrafast in the API

Reduce the time between generated output tokens with GPT-6 Astra Ultrafast in the Responses API. Availability is subject to rate limits, with global processing and US data residency.

[Ultrafast guide](https://developers.openai.com/api/docs/guides/ultrafast-mode)
[Pricing](https://developers.openai.com/api/docs/pricing?latest-pricing=ultrafast)

<a name="section-28"></a>

#### Enterprise

<a name="section-29"></a>

#### ChatGPT in Slack and Teams

Bring ChatGPT into approved conversations with your deployment's connected tools. Configure who can use each deployment and which channels it can access.

[Slack and Teams guide](enterprise/chatgpt-slack-and-teams.md)

<a name="section-30"></a>

#### Team Tasks

Run scheduled or event-triggered work through a team's service account and approved connections.

[Set up Team Tasks](enterprise/teams.md)

<a name="section-31"></a>

#### Workspace connections

Connect company-managed accounts for supported teams and workflows. Each connection uses the connected account's permissions.

[Manage shared connections](enterprise/shared-connections.md)

<a name="section-32"></a>

#### Agent Security

Control which tools agents can use and how they access files and the network. Set workspace policies for local and Codex Cloud execution; Work Cloud has separate controls.

[Agent Security](enterprise/agent-security.md)
[Managed configuration](enterprise/managed-configuration.md)
[Work sync](enterprise/cloud-local-access.md)

<a name="section-33"></a>

### Features

Source: [Features](features.md)

Explore workflows, capabilities, commands, and settings for working in ChatGPT.

ChatGPT brings projects and long-running chats together with web browsing, files, images, and plugins. Commands, settings, and troubleshooting references round out these workflows, from choosing the right workflow to giving each chat the context and tools it needs.

[Explore projects and chats](projects.md)

<a name="section-34"></a>

#### Workflows

Ways to organize, delegate, and review work.

- [Projects and chats](projects.md): Keep related chats, context, and work together.

- [Codex on mobile](mobile.md): Start tasks, approve actions, and review work from your phone.

- [Build plugins](build-plugins.md): Create and refine reusable workflows in a conversation with ChatGPT.

- [Visualizations](visualizations.md): Turn ideas and information into interactive visual explanations.

- [Scheduled tasks](automations.md): Schedule recurring work and review completed results.

- [Long-running work](long-running-work.md): Let ChatGPT continue working while you step away.

- [Notifications](notifications.md): Choose how ChatGPT tells you when work needs attention.

- [Pets](pets.md): Choose a companion, start chats, and follow activity.

- [Codex Micro](features/codex-micro.md): Monitor and control ChatGPT chats from a Work Louder keyboard.

<a name="section-35"></a>

#### Capabilities

Tools ChatGPT can use to understand, create, and take action.

- [Browser](browser.md): Let ChatGPT browse websites and take action while you stay in control.

- [Computer use](computer-use.md): Let ChatGPT interact with apps through the visual interface.

- [Skydive](features/skydive.md): Control your Mac or Windows PC by voice and steer ChatGPT as it works.

- [ChatGPT Voice](features/voice.md): Talk to ChatGPT or Codex in the desktop app.

- [Composer Predictions](features/composer-predictions.md): Get suggestions for your next message in Codex.

- [Plugins](plugins.md): Install reusable workflows, connected tools, and shared context.

- [Sign in with ChatGPT](sign-in-with-chatgpt.md): Use your ChatGPT account in other apps and choose how they use your plan.

- [Web search](web-search.md): Find current information and bring sources into a task.

- [Image generation](image-generation.md): Create and edit images as part of your work.

- [Image inputs](image-inputs.md): Use screenshots and images as context for ChatGPT.

- [Appshots](appshots.md): Capture app state for visual inspection and debugging.

- [Browser extension](chrome-extension.md): Use Chrome, Edge, Brave, Opera, or Vivaldi with ChatGPT.

- [Work with files](artifacts-viewer.md): Create, preview, and refine documents and other generated files.

<a name="section-36"></a>

#### Sites

Build, connect, publish, and manage websites in ChatGPT.

- [Overview](sites.md): Explore what you can build and find availability and limits.

- [Create a site](sites/creating-a-site.md): Describe, build, and refine a website in ChatGPT.

- [Data and connections](sites/data-and-connections.md): Save records, connect apps, and add sign-in to your site.

- [Publish and share](sites/publishing-and-sharing.md): Review your site, choose its audience, and invite editors.

- [Manage a site](sites/managing-a-site.md): Review analytics, change settings, and manage site versions.

- [Usage and cost](sites/usage-and-cost.md): Check hosting allowances, rates, and estimated monthly costs.

<a name="section-37"></a>

#### ChatGPT dots

Set up your dot and manage its ongoing work.

- [Overview](dots.md): Understand your dot and its connections.

- [Getting started](dots/getting-started.md): Create your dot and give it a responsibility.

- [Messaging](dots/channels.md): Contact your dot in ChatGPT and connected channels.

- [Meetings](dots/meetings.md): Take notes and ask your dot questions privately.

- [Tasks and memory](dots/tasks-and-memory.md): Understand scheduled work, context, and research.

- [Computers and apps](dots/computers-and-apps.md): Connect tools and inspect computer work.

- [Controls](dots/controls.md): Review activity, manage rules, and stop work.

#### ChatGPT Space

Develop shared work in Pages with ChatGPT and collaborators.

- [Space overview](space.md): Find files and Pages, and develop your work with ChatGPT.

- [Getting started](space/getting-started.md): Draft your first Page.

- [Pages](space/pages.md): Write, organize, and revise your work.

- [Work with the agent](space/agents.md): Give ChatGPT context, boundaries, and a clear task.

- [Collaboration](space/collaboration.md): Choose who can view, comment on, or edit your work.

<a name="section-38"></a>

#### Reference

Find commands and settings for the ChatGPT desktop app.

- [Commands](reference/commands.md): Use app commands, keyboard shortcuts, and deep links.

- [Slash commands](https://learn.chatgpt.com/docs/reference/slash-commands): Use shortcuts for common interactive actions.

- [Settings](reference/settings.md): Configure ChatGPT desktop app preferences.

- [Troubleshooting](reference/troubleshooting.md): Resolve common issues in the ChatGPT desktop app.

<a name="section-39"></a>

### Get started with ChatGPT

Source: [Get started with ChatGPT](get-started-with-chatgpt.md)

import {
Chat,
OpenBook,
Settings,
} from "@components/react/icons/openai/index.react";

<a name="section-40"></a>

#### Go from idea to useful result

ChatGPT is an AI agent that you communicate with in natural language:

1. Start with a question, an idea, rough notes, a file, or a task you need to
   complete.

2. Ask ChatGPT to explain information, develop ideas, draft content, research a
   topic, analyze materials, or create something new.

3. Add the context and tools it needs, such as files, web search, projects, or
   plugins.

4. Review the result, correct the direction, and ask for changes. You don't need
   a perfect first prompt or special commands.

<a name="section-41"></a>

#### Choose how you want to work

Ask a question and follow up with a task in the same chat. For example,
ask ChatGPT to summarize an interview, then turn the main findings into
a presentation. Review the result and tell ChatGPT what to change.

Use **Instant** for a quick reply. ChatGPT may spend more time reasoning
through a complex request. You can also choose a setting yourself.

- **On the web**, select the model or reasoning control in the message box.
- **On desktop**, select **ChatGPT** and open the control in the message box. Select **Codex** for developer tools such as diffs and code review.
- **On mobile**, tap the message box and open the reasoning control if it appears.

The [models and settings](models.md) you see depend on your account.
In supported chats, you can change the setting for a follow-up and keep
your earlier messages. Temporary chats and custom GPTs can have different controls.

<a name="section-42"></a>

#### Delegate a task

Describe the result you need and give ChatGPT the files or tools to do the work.
See [Use ChatGPT for work](use-chatgpt-for-work.md) for example prompts.

Ask it to:

- **Research and analyze information.** Search the web, browse websites,
  compare sources, read files, analyze data, and summarize findings.
- **Use your files and tools.** Bring in uploaded files,
  [projects](projects.md), memories, ChatGPT Library, and installed
  [plugins](plugins.md). Plugins can provide connected information, reusable
  workflows, and supported actions.
- **Create finished files.** Draft and refine [documents, presentations,
  spreadsheets, and PDF files](https://learn.chatgpt.com/docs/artifacts-viewer). Review the result, ask
  for specific changes, and download the completed file.
- **Create visual and interactive work.** Generate or edit
  [images](image-generation.md), make interactive
  [visualizations](visualizations.md), and build or share websites and apps
  with [Sites](sites.md).
- **Work across websites and apps.** Use the [browser](browser.md) to
  research and interact with websites. In the desktop app, use the
  [browser extension](chrome-extension.md),
  [Computer Use](computer-use.md), and [appshots](appshots.md) when
  those features are available.
- **Run code and review technical work.** Run code and shell commands, analyze
  data, inspect files, [review code](code-review.md), and work with
  repositories your selected environment can access.
- **Delegate and continue longer tasks.** Split independent work across
  [subagents](agent-configuration/subagents.md), follow their progress, and
  keep [long-running work](long-running-work.md) active.
- **Repeat useful workflows.** Set up [scheduled
  tasks](https://learn.chatgpt.com/docs/automations) for recurring work and use
  [skills](skills-and-plugins.md) to reuse a workflow.
- **Talk through a task.** On supported plans in the desktop app, use
  [ChatGPT Voice](features/voice.md) to start work, check progress, or
  change direction.

Features depend on your plan, platform, region, rollout, and workspace
settings. Your workspace administrator can control access to tools for work,
plugins, browser use, and network access. See [pricing and
usage](https://learn.chatgpt.com/docs/pricing) for how higher reasoning and tools count toward your
plan.

<a name="section-43"></a>

#### Where your task runs

On the web, tasks run in the cloud. You can close the desktop app and
[continue a cloud chat on another device](use-chatgpt-for-work.md#continue-work-across-devices).

In a managed workspace, your permissions determine where new desktop tasks run.

- **Work Cloud and Work Local.** New tasks run in the cloud automatically.
  To use files or apps on your computer, your admin must also enable
  [Allow local computer access](enterprise/cloud-local-access.md#how-to-set-up-local-computer-access)
  under **Work Cloud**. Keep your computer online and the desktop app open
  for steps that need it.
- **Work Local only.** Tasks run on your computer. Keep the desktop app open
  while ChatGPT works.

ChatGPT shows its progress and pauses when it needs information or approval.
Review consequential actions before approving them, and check the final result
before you use or share it.

<a name="section-44"></a>

#### Compare ChatGPT and Codex on desktop

ChatGPT and Codex have overlapping capabilities. If you
prefer Codex, you can keep using it for research, documents, presentations, and
other knowledge work. When both are available to you, the desktop app changes
the interface and how the agent presents its work.

<a name="section-45"></a>

#### Detailed comparison

| Difference          | ChatGPT in the desktop app                                    | Codex in the desktop app                               |
| ------------------- | ------------------------------------------------------------- | ------------------------------------------------------ |
| Where to start      | Select **ChatGPT** and choose thinking effort in the composer | Select **Codex** in the product selector               |
| Chats you see       | Open supported conversations from desktop, web, or mobile     | Focus on Codex chats and development projects          |
| Technical detail    | Hide technical details like Git or shell commands             | See developer details, including diff and review views |
| Agent communication | Prefers nontechnical language and finished outputs            | Can include technical and implementation details       |
| Pull requests pane  | Not available in ChatGPT                                      | Available when enabled                                 |

<a name="section-46"></a>

#### Talk to ChatGPT naturally

Write as if you were explaining the request to a helpful colleague. State what
you want to accomplish, add the details that change the answer, and describe the
format you need. Your first prompt is only a starting point—you can add context
or refine the result with follow-up messages.

You can continue with simple directions such as:

- “Make this shorter.”
- “Give me three different approaches.”
- “What assumptions are you making?”
- “Ask me questions before you continue.”

Learn more about [prompting](prompting.md), or take the
[AI Foundations course](https://academy.openai.com/home/courses/ai-foundations-juzjs?utm_source=learn_website)
for guided practice.

<a name="section-47"></a>

#### Bring the right context into ChatGPT

Give ChatGPT the information, tools, and instructions that matter to the task.
You don't need to provide everything—include the context that changes what a
good result looks like.

<a name="section-48"></a>

#### Keep related work in a project

Projects help you organize ChatGPT around a topic, goal, or ongoing body of
work. Keep related chats, files, and instructions in one project
when the work will continue over time or depend on the same context. [Learn more
about projects.](https://learn.chatgpt.com/docs/projects)

<a name="section-49"></a>

#### Attach files

You can upload or attach documents, presentations, spreadsheets, PDF files, images,
and data exports. Use them when you want ChatGPT to:

- Summarize or compare them.
- Find patterns or inconsistencies.
- Extract, clean, or reorganize information.
- Use them as source material for a new file.

When ChatGPT creates a file, open the preview and check its contents. You can
then ask for changes without starting over. Learn more about
[working with files](artifacts-viewer.md).

<a name="section-50"></a>

#### Connect tools with plugins

Plugins can connect ChatGPT to the tools and information you use for work, such
as Google Drive, SharePoint, Salesforce, or Gong. Use them when a task depends
on information outside the chat, actions in another system, or a
repeatable workflow.

Plugin availability depends on your plan, workspace settings, and the plugin
itself. Learn more about [skills and plugins](skills-and-plugins.md).

<a name="section-51"></a>

#### Share a read-only snapshot of a Codex thread

On all Codex plans, you can create a read-only snapshot of a local Codex thread
in the ChatGPT desktop app for macOS. The snapshot doesn't give other people
access to your project or computer.

Before sharing, check who can open the link:

- **Personal account:** Anyone with the link can open the snapshot.
- **Workspace account:** Only authenticated members of the workspace that
  created the snapshot can open it. You can allow everyone in that workspace
  or restrict access to invited people and groups. A workspace administrator
  can turn off workspace share links.

1. Open the thread and select **Share**. You can also use `/share` where slash
   commands are available.
2. For a workspace account, use **Who has access** to choose everyone in your
   workspace or **Only people and groups invited**. For invited-only access,
   add existing workspace members by email or choose workspace groups.
3. Wait for the snapshot to finish uploading, then select **Copy link**.
   Opening the dialog starts the upload, but Codex publishes the snapshot only
   when you select **Copy link**, using your chosen audience and recipients.
4. Open the copied link and review the shared view before sending it to anyone.

A snapshot captures the supported thread content available when you share it.
Later messages and changes don't update the existing snapshot.

Shared snapshots can include user-visible messages, reasoning summaries, image
attachments, images viewed or generated by the agent, and file changes,
including paths and diffs. They don't include the original thread's tool calls,
shell commands, or tool input or output.

Codex redacts known secret patterns before uploading a snapshot. Review the
shared view before sending its link because sensitive content, including file
paths, may remain in messages, images, or diffs.

You can't fork the original thread from a shared snapshot. You can import the
snapshot as an attachment and refer to it in a new thread.

To view or revoke a shared link, open [ChatGPT data
controls](https://chatgpt.com/#settings/DataControls) and select **Shared links**.

<a name="section-52"></a>

#### Make the result ready to use

Treat the first result as a draft you can inspect, challenge, and improve. A
polished response can still be incomplete or wrong, so review the details that
matter before you use or share it.

**Check the work:**

- Verify important numbers, names, dates, quotes, and claims.
- Open generated files and inspect every section, tab, slide, or page.
- Confirm that ChatGPT used the correct and most current source material.
- Look for missing information and unsupported assumptions.
- Ask for focused revisions when the result misses the goal.

Then ask ChatGPT to pressure-test the result:

- “What sources did you use for this?”
- “Cite the source for each major claim.”
- “What assumptions did you make?”
- “What information were you unable to access?”
- “What would change your recommendation?”
- “Check this result against the original files.”

If ChatGPT couldn't access a source or complete part of the task, ask it to say
so plainly. An explicit gap is easier to address than a confident guess.

Legal, financial, medical, security, and other high-stakes decisions require
appropriate expert review. Use ChatGPT to support informed judgment, not
replace it.

<a name="section-53"></a>

#### Next steps

a]:min-w-0 [&>a]:no-underline">
[

      Start using ChatGPT with a guided first task.

](/codex/quickstart)

[

    Write useful prompts for questions, finished work, and coding tasks.

](/codex/prompting)

[

      Set preferences and carry useful context across chats.

](/codex/personalize)

<a name="section-54"></a>

### Glossary

Source: [Glossary](glossary.md)

Use this glossary as a quick reference for Codex terms across the app, CLI, IDE extension, cloud, SDK, and related integrations.

<a name="section-55"></a>

### GPT-6.2

Source: [GPT-6.2](whats-new/gpt-62-astra-sol.md)

import "@styles/gpt-62-release.css";

GPT-6.2 Astra and Sol launch in ChatGPT Work, Codex, and the API. Choose Astra for your hardest projects or Sol for everyday coding and writing.

<a name="section-56"></a>

#### What’s new

<a name="section-57"></a>

#### ChatGPT Work

This release describes the earlier Chat and Work options. If you see one message box, [choose a model there](models.md).

Use Astra or Sol in Work on the web, desktop, or mobile with Plus, Pro, Business, Enterprise, or Edu. Enterprise and Edu admins must first [enable the models in workspace settings](enterprise/workspace-model-availability.md#gpt-62-astra-and-gpt-62-sol-in-enterprise-and-edu).

On supported consumer plans, new Work chats default to Sol at **Light** reasoning effort. Enterprise workspaces with model access default to Sol at **Medium**. If you see the Power slider, open **Advanced** to [choose a model and reasoning effort](models.md).

#### Codex

In the Codex app and CLI, choose Astra to trace a bug across services, fix it, and test the affected workflows. Choose Sol to review a pull request or revise code in response to feedback. Use the model picker in the app or `/model` in the CLI.

Codex and Work share usage. Pro $200 subscribers can use Ultrafast with Sol. Pro $500 subscribers can use it with either model, as can eligible Enterprise and Edu workspaces once an owner enables Ultrafast. See [speed options](agent-configuration/speed.md#gpt-62-speed-options) and [plan and client availability](pricing.md#feature-availability).

<a name="section-58"></a>

#### Chat

If you see separate Chat and Work options, select **Work** to use GPT-6.2 Astra or Sol. For the models you can select in Chat, see [models in ChatGPT](https://help.openai.com/en/articles/20001354-gpt-6-and-other-models-in-chatgpt).

<a name="section-59"></a>

#### Responses API

Use `gpt-6.2-astra` or `gpt-6.2-sol` in the Responses API. Both models support Ultrafast at launch.

In standard, single-agent mode, you can change reasoning effort or switch from plain text to structured output between replies. Append a `configuration_update` item before the next user message and keep the request-level settings unchanged. [Keeping earlier input intact](https://developers.openai.com/api/docs/guides/keep-prefix-unchanged) helps preserve reasoning across turns and keeps that input eligible for prompt caching.

If your project uses data residency, both models support US and EU regions for Standard, Fast, and Batch processing. Ultrafast supports US data residency only. See the [GPT-6.2 migration guide](https://developers.openai.com/api/docs/guides/latest-model?model=gpt-6.2-astra) and [API pricing by service tier](https://developers.openai.com/api/docs/pricing#text-tokens).

<a name="section-60"></a>

#### Choose your model

<a name="section-61"></a>

#### GPT-6.2 Astra

Astra is the stronger choice for complex reasoning. It can work through a research question across multiple sources and check its conclusions against the data.

<a name="section-62"></a>

#### Example use cases

- **Diagnose a bug across services.** Give Astra the failing workflow and ask it to trace the cause, implement a fix, and run the affected tests.
- **Build a deck from a report.** Give Astra the report and your slide template. Ask it to present the findings in your team’s layout and writing style.
- **Investigate a research question.** Give Astra the sources and ask it to compare their findings and identify where the evidence disagrees.

<a name="section-63"></a>

#### GPT-6.2 Sol

Sol handles everyday coding, writing, and work that takes several steps. Compared with GPT-6.1 Sol, it lets you complete more tasks on the same paid plan.

#### Example use cases

- **Review a pull request.** Ask Sol to walk through a change and flag issues for the author to address.
- **Revise code after review.** Give Sol the reviewer’s feedback and ask it to update the implementation and run the relevant tests.
- **Turn meeting notes into a project brief.** Ask Sol to pull together decisions, next steps, and open questions from your notes.

Explore the benchmarks and safety evaluations in the [release announcement](https://openai.com/index/introducing-gpt-6-2-astra-sol/).

<a name="section-64"></a>

### GPT-6.3 Astra

Source: [GPT-6.3 Astra](whats-new/gpt-63-astra.md)

import "@styles/gpt-62-release.css";

<a name="section-65"></a>

#### GPT-6.3 Astra in ChatGPT, Codex, and the API

GPT-6.3 Astra is our most capable model yet for coding, visual design, and analysis. It’s rolling out today in ChatGPT, Codex, and the API.

Astra can take an idea from an early design to working software. It follows the conventions of your project and tests the changes it makes. Now that it can understand audio and video directly, it can also watch and listen to what it builds and refine the result.

In the ChatGPT desktop app, [choose GPT-6.3 Astra](models.md#app-gpt-63-astra) below the message box. If you see the Power slider, open **Advanced**. In Codex, use the app’s model picker or [`/model`](developer-commands--cli.md#set-the-active-model-with-model) in the CLI. In the Responses API, set the model to [`gpt-6.3-astra`](https://developers.openai.com/api/docs/models/gpt-6.3-astra).

<a name="section-66"></a>

#### Audio & video understanding

GPT-6.3 Astra can analyze speech, music, and background sounds directly from a recording. It can pick up details a transcript misses, like a change in tone or two people speaking at once. In video, Astra follows movement across frames and matches what it hears to what happens on screen.

With the Responses API, you can [analyze a call](https://developers.openai.com/api/docs/guides/audio-perception) to find when a voice agent interrupts a caller or [review a product demo](https://developers.openai.com/api/docs/guides/tools-video-perception) to check that the narration matches each step. Astra can replay a short exchange or inspect a few seconds of video at a higher frame rate to catch a brief movement.

<a name="section-67"></a>

#### Persistent mode

GPT-6.3 Astra can work on a single request for hours, checking its progress and trying different approaches without waiting for another prompt. For example, if you’re building a game, Astra can play through the levels and smooth out sudden jumps in difficulty. Or if you’re making an animation, it can render a scene several times, refining the lighting with each pass. It’s a great way to let Astra handle the trial and error when you have a clear goal in mind.

To [turn on Persistent mode in Codex](long-running-work.md#app-use-persistent-mode), choose **GPT-6.3 Astra** in the ChatGPT desktop app, then select the infinity button (∞) next to the reasoning slider. Persistent mode can use substantially more tokens.

In the Responses API, [persistent reasoning](https://developers.openai.com/api/docs/guides/persistent-reasoning) is available in beta and gives Astra up to 24 hours to work on a request.

<a name="section-68"></a>

#### Where GPT-6.3 Astra shines

<a name="section-69"></a>

#### Web design

Astra designs websites with a more distinctive visual style. Its layouts adapt more naturally to different screen sizes, from phones to desktop displays.

<a name="section-70"></a>

#### Software engineering

Astra follows the patterns your team uses to write and test code. It’s better at working through problems on its own and recognizing when it needs your input.

<a name="section-71"></a>

#### Video and animation

Movement looks more natural, and scenes follow your storyboard more closely. You have finer control over the pacing of a scene and the details of each shot.

<a name="section-72"></a>

#### 3D design and engineering

Astra has a better grasp of how parts fit together in complex assemblies. It can use simulation results to refine a design and improve its performance.

<a name="section-73"></a>

#### Financial analysis

Astra handles complex financial modeling more reliably. It’s better at identifying what drives a company’s performance and explaining what that means for investors.

<a name="section-74"></a>

#### Research and reporting

Astra can draw on evidence from documents, images, and recordings. Given more time to investigate an open question, it can weigh competing explanations and revisit its assumptions.

<a name="section-75"></a>

### November 2–6, 2026

Source: [November 2–6, 2026](whats-new/november-2-6-2026.md)

<a name="section-76"></a>

#### Reply to your dot from an iOS notification

On iOS, you can [reply to your dot from a notification or share content from another app](dots/channels.md#reply-and-share-on-ios). If you tap a notification to open the conversation, it loads faster. Supported Gmail message links open the referenced email in the Gmail app when available, or in your browser. You can also [set up the Action button](dots/channels.md#create-an-apple-shortcut) to open your dot on supported iPhones.

When you call your dot, it greets you sooner.

To report a bug, suggest a feature, or give product feedback, tell your main dot in conversation. Your dot can also suggest submitting feedback when you run into a problem.

On desktop, [browser and file annotations](dots/computers-and-apps.md#annotate-a-browser-page-or-file) are rolling out. You can point your dot to the part of a page or file you want it to work on.

On Windows, your dot can more reliably continue tasks in local threads, use your computer and browser, and work with local tools and plugins.

[GPT-6.1 Terra is now one of the models that power dots](dots.md).

Eligible ChatGPT Enterprise, Edu, and Healthcare workspaces can now enable dots. Enterprise admins can review [preview access and billing](enterprise/dots-admin-guide.md#enterprise-preview-and-billing) before billing begins on November 18.

<a name="section-77"></a>

### October 26–30, 2026

Source: [October 26–30, 2026](whats-new/october-26-30-2026.md)

<a name="section-78"></a>

#### [Text your dot](whats-new/dots-october-28-2026.md)

Reach your dot through iMessage or RCS on Android for one-to-one conversations
with text, photos, and voice messages. Texting is rolling out in beta to ChatGPT
Pro users in the U.S.

<a name="section-79"></a>

#### Use GPT-6.1 Terra for visual reasoning and computer use

[GPT-6.1 Terra](models.md#app-gpt-61-terra) is now available in ChatGPT Work
and Codex on Plus, Pro, Business, Enterprise, and Edu plans. It's a fast,
efficient model for professional work that combines strong image understanding
with precise computer use.

Use Terra to reason about images and screens, then take action across your
browser, desktop, and apps. Match product photos from a supplier lookbook to
catalog entries and update listings, or check campaign assets for cropping and text
placement and organize the edits.

Terra also writes in a clear, direct style, putting results first and explaining
supporting details in plain language.

Choose GPT-6.1 Terra from the model list in **Advanced** in the ChatGPT desktop
app or ChatGPT Work on the web. Work also supports Terra on mobile. The model isn't available in Chat and does not support UAE inference residency. Enterprise access depends on workspace
availability and administrator controls. Browser use and computer use each
have setup and access requirements.

See [Models](models.md#app-gpt-61-terra), [browser use](browser.md), and
[computer use](computer-use.md) to get started. Read the
[launch announcement](changelog.md#codex-2026-10-26-gpt-61-terra).

<a name="section-80"></a>

### October 5–9, 2026

Source: [October 5–9, 2026](whats-new/october-5-9-2026.md)

<a name="section-81"></a>

#### [Create your dot in the ChatGPT mobile app](whats-new/dots-october-9-2026.md)

Create your dot, give it a name, customize its appearance, and connect plugins from your phone. This week's Dots update also brings more context from ChatGPT and Codex, faster cloud browsing, and fixes to notifications, setup, and everyday use.

<a name="section-82"></a>

#### Use GPT-6.1 Sol with Ultrafast mode

Ultrafast mode speeds up token generation with [GPT-6.1 Sol](models.md#gpt-61-sol)
in Codex and ChatGPT Work. Ultrafast is available on Pro $500 and eligible
Enterprise and Edu plans.

Enterprise access is off by default; workspace owners must enable it.
GPT-6.1 Sol Ultrafast supports inference residency in the United States and
Europe (EEA + Switzerland).

See [Ultrafast mode](agent-configuration/speed.md#ultrafast-mode) for plan
and workspace requirements and [Pricing](pricing.md) for usage and credit
rates. Read the [launch announcement](changelog.md#codex-2026-10-08-gpt-61-sol-ultrafast).

<a name="section-83"></a>

### Resources

Source: [Resources](https://learn.chatgpt.com/resources.md)

Find Codex videos, community programs, and OpenAI resources

<a name="section-84"></a>

### September 28–October 2, 2026

Source: [September 28–October 2, 2026](whats-new/september-28-october-2-2026.md)

<a name="section-85"></a>

#### Choose GPT-6.1 Sol for complex work

[GPT-6.1 Sol](models.md#gpt-61-sol) offers near-Astra performance at a
lower cost than Astra. Consider it for repeated, long-running work across code,
apps, and documents. Availability depends on your plan, client, and workspace
settings. See the [launch announcement](changelog.md#codex-2026-09-29-gpt-61-sol)
and [pricing](pricing.md) for details.

<a name="section-86"></a>

#### Delegate ongoing work to your dot

[Dots](dots.md) are always-on agents that take on ongoing responsibility
in ChatGPT. Give your dot a goal, such as preparing meeting briefs or
tracking project updates, and define what it can do on its own. It keeps
making progress between conversations, using connected apps, creating
files, and delegating tasks to ChatGPT Work or Codex.

Start with one dot, give it a name, and make it your own. Your dot has its
own cloud computer and browser. It brings back results for your review
and reaches out through supported contact methods when a decision needs
your judgment. You can review its work or give it a new direction anytime.
Dots are rolling out gradually. See [availability](dots.md#access) for eligible plans, regions, and setup requirements.

<a name="section-87"></a>

#### Use GPT-6 Astra Ultrafast

[Ultrafast mode](agent-configuration/speed.md#ultrafast-mode) is available
in Codex and ChatGPT Work on the Pro \$500/month plan and eligible Enterprise and Edu
plans. On Pro, it draws from included usage or available credits. Enterprise
usage follows the workspace's credit-based or USD usage-based agreement.

Enterprise access is off by default; workspace owners can enable it for
selected users or the workspace. Ultrafast isn't available to workspaces
that require inference residency outside the United States.

<a name="section-88"></a>

#### Prepare reusable Codex Cloud environments

Describe your development setup and let Codex install dependencies, prepare
tools, and test the workflow. [Publish the environment](environments/cloud-environments.md)
to reuse its prepared filesystem. Each new task gets its own isolated
workspace. Access depends on your plan and workspace settings.

<a name="section-89"></a>

#### Scan repositories with Codex Security Cloud

[Codex Security Cloud](security/setup.md) is available in research preview
on the web and in the desktop app. In a workspace with access, install the
plugin to scan connected GitHub repositories or monitor new commits. Review
findings, validation evidence, and available patches before creating a draft
pull request.

<a name="section-90"></a>

#### Continue Work across devices

When your workspace enables Local computer access with Work Cloud, start a new ChatGPT Work task on desktop
and continue the conversation from web or mobile. Tasks can use approved
files and tools on a connected computer; keep that computer online for steps
that need it. Existing tasks keep their original mode.

See [Work across devices](use-chatgpt-for-work.md#continue-work-across-devices)
and the [administrator setup guide](enterprise/cloud-local-access.md).

<a name="section-91"></a>

#### Work together in ChatGPT Space

Where available, [ChatGPT Space](space.md) brings Pages and saved files
together. Ask ChatGPT to draft or revise a Page, edit it directly, and share
it with collaborators. Use `@ChatGPT` or `@dot` to ask for help in a Page,
or use slash commands to generate text, images, and visualizations.
Review the available permissions before sharing.

Start with the [Space getting-started guide](space/getting-started.md)
or learn how to [work on Pages together](space/collaboration.md).

<a name="section-92"></a>

#### Set up shared team workflows

- **ChatGPT in Slack and Microsoft Teams:** Request work in approved
  conversations using your deployment's connected tools. Workspace admins
  can [configure deployments and access](enterprise/chatgpt-slack-and-teams.md).
- **Team Tasks:** Run [scheduled or event-triggered work](enterprise/teams.md), such as
  project digests, through a team's service account and approved connections.
- **Workspace connections:** Admins can [connect company-managed accounts](enterprise/shared-connections.md)
  for eligible teams and workflows. Each connection uses the connected
  account's permissions.

Availability and supported controls depend on your workspace and rollout.

<a name="section-93"></a>

#### Sign in to apps with ChatGPT

[Sign in with ChatGPT](https://developers.openai.com/siwc/quickstart) lets users sign in to your app and,
where eligible, use their ChatGPT plan for AI requests. Eligible Plus and Pro
users can bring their plan usage to participating apps.

Commercial sign-in is in a limited trial with selected partners. ChatGPT plan
usage is available to open-source partners and selected private clients.
Start with the [open-source integration](https://developers.openai.com/siwc/token-sharing-open-source).

<a name="section-94"></a>

#### Extend your plugin's interface

[Plugin Extensions](https://developers.openai.com/plugins/build/extensions) let developers add sidebar
apps, conversation panels, file viewers and editors, and forms to ChatGPT.
Composer mentions are available only in the desktop app. Free and Go web extensions are coming soon.

<a name="section-95"></a>

#### Respond to MCP events

[MCP Events](https://developers.openai.com/plugins/build/mcp-events) lets users ask ChatGPT to monitor
updates from your server and act when matching events arrive. For example,
a user can ask ChatGPT to summarize new messages or respond to document feedback.

ChatGPT supports webhook delivery from
the draft MCP Events specification; polling and streaming aren't supported.

<a name="section-96"></a>

#### Customize website annotations

Use [Annotations Extensibility](annotations-extensibility.md) to choose
what people can select on your website, attach relevant context, and provide
controls for previewing changes before sending feedback to ChatGPT. The
Browser Annotation API is available in supported versions of the desktop
app's built-in browser.

<a name="section-97"></a>

### Text your dot

Source: [Text your dot](whats-new/dots-october-28-2026.md)

Texting is rolling out in beta to ChatGPT Pro users in the U.S. Reach your dot
through iMessage or RCS on Android for one-to-one conversations with text,
photos, and voice messages.

Your dot uses context from your conversations to choose where to reach you. You can also ask it to use a particular channel, such as texting you when something needs your attention and keeping routine updates in ChatGPT.

If your dot needs approval, it sends you a link to review the request in ChatGPT.

See [texting setup and availability](dots/channels.md#texting).

### What's new

Source: [What's new](whats-new.md)

import "@styles/gpt-62-release.css";

For every versioned update, bug fix, and minor improvement, see the [ChatGPT and Codex changelog](changelog.md) and [API changelog](https://developers.openai.com/api/docs/changelog).

<a name="section-98"></a>

#### December 14–18, 2026

<a name="section-99"></a>

#### Use your dot on Apple Watch

[Read messages, dictate replies, or call your dot](dots/channels.md#use-your-dot-on-apple-watch) without taking out your iPhone. Add shortcuts to your watch face to reach your dot with a tap.

Rolling out to eligible Plus, Pro, and Business users with watchOS 26 or later.

<a name="section-100"></a>

#### Give your dot its own email address

Email your dot a task, forward it a message, or CC it on a thread and tell it how to help.

Your dot can also email other people from its own address and read their replies. For example, ask it to get a revised quote from a vendor and compare it with the original. Only you can give your dot instructions.

To [set up email](dots/channels.md#email-your-dot), open your dot’s profile and go to **Customize** > **Contact info**. Select **Set up** next to **Email**.

Available on Pro and Business, and rolling out on Plus.

<a name="section-101"></a>

#### Open your dot from the Mac menu bar

[Message your dot from the menu bar](dots/channels.md#use-your-dot-from-the-mac-menu-bar) without switching apps. For example, while you’re writing a proposal, ask your dot to check a deadline on your connected calendar. If you see the phone button, you can also start a call.

On macOS 26 or later, open your primary dot’s profile in the ChatGPT desktop app and turn on **Show in menu bar** under **Customize** > **Menu bar**.

<a name="section-102"></a>

#### Use your iPhone apps with your dot

Ask your dot to look up a contact, turn off the lights, or set an alarm. You can also say, “Add ‘Call Jordan’ to Apple Reminders for tomorrow at 9 AM.”

To [connect an app](dots/computers-and-apps.md#use-contacts-reminders-apple-home-and-alarms-on-iphone), open your dot’s profile in ChatGPT on your iPhone. Go to **Customize** > **Plugins** and search for **Apple Contacts**, **Apple Reminders**, **Apple Home**, or **Alarms**. Select **Install plugin** if prompted and review the permissions.

Available on Plus and Pro. Alarms require iOS 26 or later.

<a name="section-103"></a>

#### December 14, 2026

<a name="section-104"></a>

#### Control your Mac by voice with Skydive

[Skydive](features/skydive.md) can start clicking, typing, and scrolling while you’re still talking. Keep speaking to steer it as it works.

<a name="section-105"></a>

#### [Chat and Work are now in one place](whats-new/chat-and-work.md)

You no longer have to switch between Chat and Work tabs in ChatGPT. From a quick question to your most ambitious project, you can now do it all in one conversation.

[Read the full update →](whats-new/chat-and-work.md)

<a name="section-106"></a>

#### [December 11, 2026](whats-new/gpt-63-astra.md)

<a name="section-107"></a>

#### [GPT-6.3 Astra](whats-new/gpt-63-astra.md)

Astra is better at writing code and designing interfaces. It can now analyze audio and video directly, including details you’d miss in a transcript or a still image.

[Read the full update →](whats-new/gpt-63-astra.md)

<a name="section-108"></a>

#### [November 17, 2026](whats-new/gpt-62-astra-sol.md)

<a name="section-109"></a>

#### [GPT-6.2](whats-new/gpt-62-astra-sol.md)

GPT-6.2 Astra and Sol launch in ChatGPT Work, Codex, and the API. Use Astra
for your hardest projects, from implementing and testing complex code
changes to building slides that follow a template. Choose Sol for everyday
coding, writing, and multistep workflows.

[Read the full update →](whats-new/gpt-62-astra-sol.md)

<a name="section-110"></a>

#### November 9–13, 2026

<a name="section-111"></a>

#### Set custom instructions for your dot

Tell your dot how you’d like it to respond and work with you. You can ask it to update your instructions in conversation or edit them in **Customize → Behavior**. [Learn how to set custom instructions](dots/controls.md).

<a name="section-112"></a>

#### [November 2–6, 2026](whats-new/november-2-6-2026.md)

#### Reply to your dot from an iOS notification

Reply to your dot from a notification or share a photo from another app on iOS. This update also improves reliability on Windows and lets you report a problem to your main dot in conversation.

[Read the full update →](whats-new/november-2-6-2026.md)

<a name="section-113"></a>

#### [October 26–30, 2026](whats-new/october-26-30-2026.md)

#### Use GPT-6.1 Terra for visual reasoning and computer use

[GPT-6.1 Terra](models.md#app-gpt-61-terra) is now available in ChatGPT Work
and Codex on Plus, Pro, Business, Enterprise, and Edu plans. This fast, efficient model for professional work combines
strong image understanding with precise computer use. Match product photos to
catalog entries, review design assets, and act on what you find across your
browser, desktop, and apps.

[Read the full update →](whats-new/october-26-30-2026.md)

<a name="section-114"></a>

#### October 12–16, 2026

<a name="section-115"></a>

#### Open your dot from iOS widgets and Shortcuts

Add the **Your dot** Home Screen widget to open your conversation, with optional message and call buttons. In Apple Shortcuts, use **Open your dot** with **Messaging**, **Dictation**, or **Call** mode. You can assign a saved shortcut to your iPhone's Action button on supported models.

These features are rolling out with ChatGPT for iOS 1.2026.279 and require [dot access](dots.md#access). [Set up widgets and shortcuts](dots/channels.md#ios-widgets-and-shortcuts).

<a name="section-116"></a>

#### [October 5–9, 2026](whats-new/october-5-9-2026.md)

#### Use GPT-6.1 Sol with Ultrafast mode

[Ultrafast mode](agent-configuration/speed.md#ultrafast-mode) speeds up
token generation with GPT-6.1 Sol in Codex and ChatGPT Work. Ultrafast is
available on Pro $500 and eligible Enterprise and Edu plans.

[Read the full update →](whats-new/october-5-9-2026.md)

<a name="section-117"></a>

#### [DevDay 2026](whats-new/devday-2026.md)

#### Meet your dot

Give your dot ongoing responsibility. Dots keep making progress between conversations and are rolling out gradually to eligible accounts.

[Meet your dot](dots.md)
[Availability](dots.md#access)
[Admin guide](enterprise/dots-admin-guide.md)

#### Work across devices

Start a synced Work task on desktop and continue on web or mobile.

[Use ChatGPT for work](use-chatgpt-for-work.md#continue-work-across-devices)
[Set up sync](enterprise/cloud-local-access.md)

#### ChatGPT Space

Bring files and Pages together, and work with collaborators.

[Get started](space/getting-started.md)
[Pages](space/pages.md)
[Work with the agent](space/agents.md)
[Collaboration](space/collaboration.md)
[Admin guide](enterprise/chatgpt-space.md)

#### Astra Ultrafast in Codex

Faster responses in Codex and Work on Pro $500 and eligible Enterprise and Edu plans.

[Ultrafast mode](agent-configuration/speed.md#ultrafast-mode)
[Plans and usage](pricing.md)

#### Reusable cloud environments

Prepare a development setup once and reuse it in isolated cloud workspaces.

[Cloud environments](environments/cloud-environments.md)

#### Codex Security Cloud

Scan repositories, review findings, and prepare patches in research preview.

[Set up Security Cloud](security/setup.md)
[Threat model](security/threat-model.md)

#### Sign in with ChatGPT

Offer ChatGPT sign-in and eligible ChatGPT plan usage in your app. Commercial sign-in is in a limited trial with selected partners.

[Quickstart](https://developers.openai.com/siwc/quickstart)
[Open-source apps](https://developers.openai.com/siwc/token-sharing-open-source)

#### Sites with connected data

Build workspace-private Sites with each visitor’s connected apps, where enabled.

[Build with plugins](sites.md#load-visitor-data-via-plugins)
[Sharing and access](sites.md#control-access-and-secrets)

#### Plugin Extensions

Add sidebar apps, panels, editors, and forms to ChatGPT. Composer mentions require the desktop app; Free and Go web extensions are coming soon.

[Build extensions](https://developers.openai.com/plugins/build/extensions)
[Package a plugin](https://developers.openai.com/plugins/build/plugins)

#### MCP Events

Let users ask ChatGPT to act on updates from your MCP server. ChatGPT supports webhook delivery.

[Build event subscriptions](https://developers.openai.com/plugins/build/mcp-events)

#### Website annotations

Add context and preview controls to feedback from supported desktop browsers.

[Annotations Extensibility](annotations-extensibility.md)

#### GPT-6.1 Sol

Use GPT-6.1 Sol for complex coding and professional work in the API and Codex, where available.

[API model](https://developers.openai.com/api/docs/models/gpt-6.1-sol)
[Codex availability](models.md#gpt-61-sol)
[Multi-agent beta](https://developers.openai.com/api/docs/guides/responses-multi-agent)

#### Astra Ultrafast in the API

Generate output tokens faster in the Responses API, subject to availability.

[Ultrafast guide](https://developers.openai.com/api/docs/guides/ultrafast-mode)
[Pricing](https://developers.openai.com/api/docs/pricing?latest-pricing=ultrafast)

#### ChatGPT in Slack and Teams

Bring ChatGPT and approved tools into Slack and Teams conversations.

[Slack and Teams guide](enterprise/chatgpt-slack-and-teams.md)

#### Team Tasks

Run scheduled or event-triggered work through a team’s service account and approved connections.

[Set up Team Tasks](enterprise/teams.md)

#### Workspace connections

Connect company-managed accounts for supported teams and workflows.

[Manage shared connections](enterprise/shared-connections.md)

#### Agent Security

Manage tool, file, and network access for local and cloud agents.

[Agent Security](enterprise/agent-security.md)
[Managed configuration](enterprise/managed-configuration.md)
[Work sync](enterprise/cloud-local-access.md)

[Read the full update →](whats-new/devday-2026.md)

<a name="section-118"></a>

#### [September 28–October 2, 2026](whats-new/september-28-october-2-2026.md)

#### Choose GPT-6.1 Sol for complex work

Use [GPT-6.1 Sol](models.md#gpt-61-sol) for coding and professional work at a lower cost than Astra. Access depends on your plan, client, and workspace settings.

#### Delegate ongoing work to your dot

[Dots](dots.md) continue work between conversations and bring back results for review. [Access is rolling out gradually](dots.md#access) to eligible accounts.

#### Use GPT-6 Astra Ultrafast

[Ultrafast](agent-configuration/speed.md#ultrafast-mode) speeds up token generation in Codex and Work on Pro $500 and eligible Enterprise and Edu plans. Usage and workspace restrictions apply.

#### Prepare reusable Codex Cloud environments

[Prepare and publish a cloud environment](environments/cloud-environments.md) once, then reuse its filesystem in isolated workspaces for new tasks.

#### Scan repositories with Codex Security Cloud

Install the [Security Cloud plugin](security/setup.md) to scan connected repositories and review findings and patches. Available in research preview to workspaces with access.

#### Continue Work across devices

With [Local computer access with Work Cloud](enterprise/cloud-local-access.md) enabled, continue eligible tasks from desktop, web, or mobile. Keep your computer online for steps that need its local resources.

#### Work together in ChatGPT Space

Create and share [Pages in Space](space/pages.md). Mention ChatGPT or your dot and use [slash commands](space/agents.md) while editing.

#### Set up shared team workflows

Run scheduled or event-triggered [Team Tasks](enterprise/teams.md) with a service account and approved workspace connections. Admins also manage [ChatGPT access in Slack and Teams](enterprise/chatgpt-slack-and-teams.md).

#### Sign in to apps with ChatGPT

Add [ChatGPT sign-in and eligible plan usage](https://developers.openai.com/siwc/quickstart) to your app. Commercial sign-in is in a limited trial; plan usage supports open-source partners and selected private clients.

#### Extend your plugin's interface

[Plugin Extensions](https://developers.openai.com/plugins/build/extensions) add interfaces to ChatGPT. Composer mentions are desktop-only, and Free and Go web extensions are coming soon.

#### Respond to MCP events

Build [webhook subscriptions](https://developers.openai.com/plugins/build/mcp-events) so users can ask ChatGPT to act on updates from your MCP server.

#### Customize website annotations

Use the [Browser Annotation API](annotations-extensibility.md) to attach context and preview controls to website feedback in supported desktop browsers.

[Read the full update →](whats-new/september-28-october-2-2026.md)

<a name="section-119"></a>

#### September 21–25, 2026

<a name="section-120"></a>

#### Choose GPT-6 Sol and Luna

GPT-6 Sol and GPT-6 Luna are rolling out in Codex at lower token prices than
their GPT-5.6 predecessors. Start with **Sol Medium** for everyday and complex
coding, or **Luna High** for focused, repeatable tasks. Availability depends
on your plan, client, and workspace settings.

See [Models](models.md) for model selection, [Pricing](pricing.md) for
usage and credit rates, and the [launch announcement](changelog.md#codex-2026-09-22-gpt-6-sol-luna)
for availability details.

<a name="section-121"></a>

#### September 14–18, 2026

<a name="section-122"></a>

#### Prepare for GPT-5.5 retirement

GPT-5.5 will retire from ChatGPT, ChatGPT Work, and Codex on October 14, 2026,
across all plans. The OpenAI API isn't affected.

For Codex with ChatGPT sign-in, choose an available replacement for your plan
and client. See [GPT-5.5 retirement](models.md#gpt-55-retirement) for
migration guidance.
Update saved model settings, workspace defaults, custom agents, scheduled
tasks, and scripts that still select GPT-5.5 before the retirement date.
[Read the retirement notice](changelog.md#codex-2026-09-14-gpt-55-retirement)
for details.

<a name="section-123"></a>

#### September 7–11, 2026

<a name="section-124"></a>

#### Start a quick chat from your pet

Type a request or start a voice conversation from the floating
[Pets controls](pets.md) in the ChatGPT desktop app on macOS
and Windows. Keep working in another app while you follow progress, then open
the full conversation when you need it.

Choose a companion in **Settings > Pets**, or select **Mini** to use the
controls without a pet. Press **Option+Space** on macOS or **Windows+Alt+P** on
Windows to show the controls and focus Quick Chat. Use `@` to add context and
`$` to choose a skill, then press **Enter** to send your request.

<a name="section-125"></a>

#### Share an app window on Windows

[Appshots](appshots.md) bring a screenshot and available text
from the frontmost Windows app into ChatGPT. Press both **Alt** keys at the
same time, then ask a question about the window or describe what you want to
do. Windows Appshots open in the main ChatGPT app.

On macOS, Appshots can also start a new chat in the floating Pets controls
when they're visible and the main ChatGPT window is in the background. Set
**Appshot destination** to **Automatic** and authorize Appshots permissions
in the main app first.

Update the desktop app to use these features. Availability depends on rollout
and workspace settings.

[Read the September 11 release notes](changelog.md#codex-2026-09-11-app)
for the full update and smaller improvements.

<a name="section-126"></a>

#### August 31–September 4, 2026

<a name="section-127"></a>

#### Take on demanding work with GPT-6 Astra

[GPT-6 Astra](models.md#app-gpt-6-astra) combines advanced reasoning, computer
use, and stronger judgment for complex work across code, apps, and research in
Codex and ChatGPT Work. Use it to carry out a workflow, check the result, and
produce a document, spreadsheet, or presentation that fits your templates and
task.

Once Astra is available to your account, choose it from the model selector.
See [usage and pricing](pricing.md) before starting a large task.
Enterprise access requires both rollout eligibility and an administrator to
enable it.

<a name="section-128"></a>

#### August 24–28, 2026

<a name="section-129"></a>

#### Work with more websites

- **Use your browser:** Work in [Edge, Brave, Opera, or Vivaldi](chrome-extension.md)
  as well as Chrome from the ChatGPT desktop app. Bring an open tab into a
  ChatGPT Work or Codex chat and work with the website where you're already
  signed in. Opera supports browser control but doesn't have side chat.

- **Use a website's tools:** With [Site tools (WebMCP)](webmcp.md), ChatGPT
  Work and Codex can use actions offered by a website in the desktop app's
  built-in browser. For example, a document editor can provide tools to find
  a section or add a comment. Update the desktop app and use GPT-5.6 Sol or
  GPT-5.6 Terra. Site tools aren't available with GPT-5.6 Luna or in Enterprise
  or Edu workspaces.

- **Sign in through the cloud browser:** On eligible plans, continue a task
  that needs a website account in ChatGPT Work on the web, iOS, or Android.
  Follow the [sign-in request](browser.md#web-sign-in-to-a-website)
  and enter your details in the sign-in flow, not in the chat. This doesn't
  connect your local browser profile. Website sign-in isn't available for
  Enterprise or Edu workspaces.

Availability depends on rollout and workspace settings.

**Prompt:**

```text
Use @Edge to read the current page and turn it into a concise checklist.
```

[Read the August 25 browser release
notes](https://learn.chatgpt.com/docs/changelog#codex-2026-08-25-browser).

<a name="section-130"></a>

#### Run scheduled tasks from app events

[Scheduled tasks](automations.md#web-trigger-tasks-from-app-events) can now
start when a supported event occurs in Gmail, Slack, or GitHub. Use an event
trigger to triage new email, summarize channel activity, or act on pull request
feedback without polling on a fixed cadence.

Event-triggered tasks are available in ChatGPT on the web and mobile for
eligible plans. Connect the relevant app and approve its requested access first. In managed
workspaces, administrators can control access.

**Prompt:**

```text
When one of my pull requests in <owner>/<repository> receives new review feedback, summarize the feedback and prepare a revision plan.
```

[Read the August 25 release
notes](https://learn.chatgpt.com/docs/changelog#codex-2026-08-25-event-triggers).

<a name="section-131"></a>

#### August 17–21, 2026

<a name="section-132"></a>

#### Work with more of your apps and content

- **Apple Messages:** [Find chats, summarize messages, prepare replies, and send through Messages on your Mac](plugins.md#app-use-apple-messages-from-codex). The plugin is available on all plans in the ChatGPT desktop app for macOS. Use it in ChatGPT Work and Codex, not in regular ChatGPT chats. By default, ChatGPT sends messages only after you approve the message and its recipients.

- **Site co-editing:** Where available, [invite active members of your workspace as editors](sites.md#collaborate-on-a-site). Editors can refine the Site and publish updates after its owner publishes it for the first time. Invited editors can read the Site's live database data; owners retain control of sharing and settings.

- **Editable Site URLs:** Where available, [choose a new ChatGPT-hosted address for an existing Site](sites.md#change-a-site-url) without redeploying it. The previous address redirects to the new one.

- **Computer History in Europe:** Use [Computer History](customization/computer-history.md) in the EEA, Switzerland, and the United Kingdom. It remains off by default for ChatGPT Pro, Business, and Enterprise users on macOS. Business and Enterprise administrators must enable access first.

- **Shared thread snapshots:** [Share a read-only snapshot of a local Codex thread](get-started-with-chatgpt.md#share-a-read-only-snapshot-of-a-codex-thread) from the ChatGPT desktop app for macOS. Personal-account links are viewable by anyone with the link; workspace-account links are limited to the originating workspace. Codex redacts known secret patterns, but review the snapshot before sharing because sensitive content may remain.

- **Unified pinned threads:** Keep your [pinned chats](projects.md#app-organize-projects-and-chats) in sync between desktop and iOS.

**Prompt:**

```text
Find the latest Messages conversation about tomorrow's launch, summarize the open questions, and draft a reply without sending it.
```

[Read the August 20 release notes](changelog.md#codex-2026-08-20-app).

<a name="section-133"></a>

#### Work with GitLab projects in Codex cloud

[GitLab support](third-party/gitlab.md) is available in beta on all ChatGPT
plans. Connect a project, create a cloud environment, start tasks from issues
or merge requests with `@codex`, and request one-off or automatic merge request
reviews.

The integration runs in Codex cloud, and a managed workspace admin can disable
it. GitLab-triggered activity requires permission to configure the applicable
webhook. GitLab Self-Managed and GitLab Dedicated connections require
workspace admin setup; webhook activity requires GitLab 19.0 or later.

[Read the August 19 GitLab release
notes](https://learn.chatgpt.com/docs/changelog#codex-2026-08-19-gitlab).

<a name="section-134"></a>

#### Export public plugin metadata for review

Eligible ChatGPT Enterprise workspace owners and admins can download a CSV of
the public plugins visible to their workspace. In
[Admin > Plugins](https://chatgpt.com/admin/plugins), select **Public**, then
select the download icon (**Export CSV**).

The export lists plugin, app, and Chat skill names and descriptions, together
with developer, version, date added in UTC, and OpenAI verification metadata.
It uses a public-catalog snapshot that can be up to 48 hours old and excludes
plugins created for the workspace. The export isn't available in FedRAMP
workspaces.

[Read the August 17 admin export release
notes](https://learn.chatgpt.com/docs/changelog#codex-2026-08-17-admin-csv).

<a name="section-135"></a>

#### August 10–14, 2026

<a name="section-136"></a>

#### Find earlier work with Computer History

[Computer History](customization/computer-history.md) turns activity across
your apps and websites into a searchable timeline and memories that ChatGPT
and Codex can use. Turn it on only if you want to share that context, then
choose which apps and websites contribute, pause collection, and review or
delete your history at any time.

Computer History is available in the ChatGPT desktop app on macOS for ChatGPT
Pro, Business, and Enterprise customers. Business and Enterprise
administrators must first enable access. Initial availability excludes the
European Union, Switzerland, and the United Kingdom.

**Prompt:**

```text
Find the document and Slack thread I was reviewing earlier, then summarize the decisions I still need to act on.
```

<a name="section-137"></a>

#### Use the ChatGPT desktop app on Linux

The [ChatGPT desktop app for Linux](linux/linux-app.md) is now available in
preview. Install a `.deb` package on supported Ubuntu or Debian distributions,
or an `.rpm` package on Fedora. Packages are available for both x64 and ARM64
processors.

Sign in with your ChatGPT account to work with projects, local files, and
Codex. Some features, including Computer Use, aren't yet available in the
Linux preview.

<a name="section-138"></a>

#### Bring your existing agent setup and work with you

[Import instructions, settings, skills, plugins, projects, and recent
work](https://learn.chatgpt.com/docs/import) from **Claude Code**, Claude Cowork, or
**Cursor** into the ChatGPT desktop app. Turn on automatic updates in
**Settings > Import** to keep your imported work in sync.

In Codex CLI, use `/import` to bring supported setup and recent chats from
Claude Code or Cursor into your local session.

[Read the August 11 desktop and CLI release
notes](https://learn.chatgpt.com/docs/changelog#codex-2026-08-11-app).

<a name="section-139"></a>

#### Choose the right access for defensive security work

Daybreak now offers two tiers for approved defenders. **Daybreak Blue** supports
general defensive work, such as secure code review, incident response, and
patch validation. **Daybreak Red** requires its own approval and provides
access to purpose-trained models for authorized security assessments.

Access requires [Trusted Access for
Cyber](https://learn.chatgpt.com/docs/cyber-safety#trusted-access-for-cyber) and applies only to the
approved identity, workspace or organization, model, and product surface.

[Read the August 10 Daybreak
announcement](https://learn.chatgpt.com/docs/changelog#codex-2026-08-10-daybreak).

<a name="section-140"></a>

#### August 3–7, 2026

<a name="section-141"></a>

#### Talk through files and projects with ChatGPT Voice

[ChatGPT Voice](features/voice.md) now supports uploaded files and
[ChatGPT Projects](projects.md). Ask questions about a document during a
voice conversation, or continue a project using its recent chats, sources, and
instructions.

**Prompt:**

```text
Review the research brief I uploaded, explain the main tradeoffs out loud, and compare them with the sources already in this project.
```

<a name="section-142"></a>

#### Study and teach with dedicated education plugins

Three new [plugins](plugins.md) bring classroom-specific workflows to
ChatGPT Work and Codex. **College Student** creates study guides, practice
quizzes, flashcards, and interactive explanations. **College Educator** helps
develop course plans, materials, and assessments. **K–12 Educator** supports
lesson planning, classroom resources, and materials adapted for different
learners.

The plugins are available through ChatGPT Edu and ChatGPT for Teachers district
deployments. Schools control which tools and permissions are available. Read
the [education plugins
announcement](https://openai.com/index/learn-teach-chatgpt-work-codex/).

<a name="section-143"></a>

#### Reuse saved files and find past work faster

On the web, add a saved Library file to a conversation without uploading it
again, search within Library, and paste formatted text without losing headings,
links, or lists. Search also matches folders and conversation titles across the
web, iOS, and Android.

Pastes longer than 10,000 characters now become attachments on every ChatGPT
plan, including Enterprise and Edu. Select **Show in text field** if you want
to move the content back into your message.

Read the [ChatGPT release
notes](https://help.openai.com/en/articles/6825453-chatgpt-release-notes).

<a name="section-144"></a>

#### See your remaining ChatGPT Work usage

Eligible users on personal plans and ChatGPT Business can check their remaining
ChatGPT Work usage directly in the web sidebar. Available credit options depend
on your account and workspace permissions. ChatGPT Work and Codex continue to
share the same [usage limits and credits](pricing.md).

<a name="section-145"></a>

#### Choose how GPT-5.6 responds in ChatGPT

ChatGPT Plus and Pro users can adjust how much thought GPT-5.6 Sol puts into a
response with a new slider. The updated model also provides more reliable facts
and focused answers. GPT-5.6 Luna becomes the default ChatGPT model on the Free
and Go plans.

These changes apply to ChatGPT conversations. They don't change model behavior
in ChatGPT Work or Codex. Read the [ChatGPT release
notes](https://help.openai.com/en/articles/6825453-chatgpt-release-notes).

<a name="section-146"></a>

#### Organize work and switch agents in Codex CLI 0.147.0

[Codex CLI 0.147.0](https://github.com/openai/codex/releases/tag/rust-v0.147.0)
adds persistent, manually ordered chat sections and portable Agent Plugins.
Search across local, personal, workspace, and remote plugin catalogs, or
[import Cursor and Claude Code setup](import.md) without duplicating
synced conversations.

Use `--approve-for-me` to enable [automatic approval
review](https://learn.chatgpt.com/docs/sandboxing/auto-review) for eligible requests without expanding
filesystem or network permissions. Amazon Bedrock sessions also gain cached
web search and remote conversation compaction.

<a name="section-147"></a>

#### Follow and resume deeper security scans

Hosted Codex Security plugin versions `0.1.16` through `0.1.18` add live scan
progress, measured token usage, resumable deep scans, and configurable
discovery limits. The latest release also supports Amazon Bedrock
authentication for repository scans and their delegated workers.

Use the [Codex Security workbench](security/plugin/workbench.md) to review
scan progress and findings, or [configure a deep
scan](https://learn.chatgpt.com/docs/security/plugin/deep-scans) when you need a more thorough
assessment. Check the [plugin changelog](security/plugin/changelog.md) to
confirm which features your installed version supports.

<a name="section-148"></a>

#### Review GitHub pull requests for security risks

[Codex Security Review](security/security-review.md) analyzes pull-request
changes alongside repository context, threat models, and security guidance.
Configure automatic reviews when a pull request opens or receives new
commits, or request one directly with `@codex security review`.

The feature is available in research preview to eligible ChatGPT Enterprise,
Business, Edu, and Pro customers. It isn't available on Plus, and usage limits
can apply.

<a name="section-149"></a>

#### July 27–31, 2026

<a name="section-150"></a>

#### Use GPT-5.6 Terra and Luna at lower rates

GPT-5.6 Terra now costs 20% less, and GPT-5.6 Luna costs 80% less. Input,
cached input, and output rates decreased by the same proportions. The updated
[usage limits and rates](pricing.md) make Terra a stronger fit for everyday
work and Luna especially useful for focused coding and high-volume tasks.

<a name="section-151"></a>

#### Find useful context across your browser and open tabs

In the ChatGPT desktop app, the [built-in browser](browser.md) can find
pages from your browsing history or search Google directly from its address
bar. ChatGPT can also search your browsing history when a task needs earlier
context.

The [Chrome extension](chrome-extension.md) lets you mention open tabs,
bring selected page text into a side chat, ask questions about YouTube videos,
or select **Ask ChatGPT** from a page's context menu. Review and approve
requests to use browser history before ChatGPT includes that information in a
task.

<a name="section-152"></a>

#### Review changes across repositories

When a [local project contains more than one
folder](https://learn.chatgpt.com/docs/projects#use-local-projects-for-folders-and-codebases), the
desktop app shows every repository and the lines changed in each one. Select
**Review** to inspect their diffs together without switching between separate
review views.

**Prompt:**

```text
Review the changes across every repository in this project, identify integration risks, and summarize the fixes needed before I open a pull request.
```

<a name="section-153"></a>

#### Refine generated images in your conversation

Open a generated image in the expanded viewer, then switch between
**Focused view** and **Canvas view**. Add comments across images, select the
versions you want to keep, and ask for targeted edits without leaving the chat.
Learn more about [image generation](image-generation.md).

<a name="section-154"></a>

#### Find chats that need your attention

The desktop app's new **Activity view** brings together chats you recently
engaged with and work that needs your attention. Select the bell in the sidebar
to open the view.

[Read the July 30 desktop release
notes](https://learn.chatgpt.com/docs/changelog#codex-2026-07-30-app).

<a name="section-155"></a>

#### Connect partner tools with Sign in with ChatGPT

**Sign in with ChatGPT** is rolling out in beta to supported plugins and
partner sites, beginning with Airtable, GitLab, HubSpot, Notion, Supabase, and
Vercel. Use it to create or link a partner account with fewer steps, then start
working with that service in ChatGPT or Codex.

Partners receive only your name, email address, and profile picture when
available. Each plugin's requested access still requires a separate review
and approval. Read the [July 29 sign-in
announcement](https://learn.chatgpt.com/docs/changelog#codex-2026-07-29).

<a name="section-156"></a>

#### Collaborate in a dedicated academic research workspace

[ChatGPT for Academic Researchers](https://openai.com/index/chatgpt-for-academic-researchers/)
offers eligible faculty and postdoctoral researchers 12 months of complimentary
access to a dedicated ChatGPT workspace. Approved teams can include up to five
verified researchers from the same institution and receive business data
protections and ChatGPT Pro-level usage limits. Participants can use GPT-5.6
across ChatGPT, ChatGPT Work, and Codex for research and coding workflows.

The program covers ChatGPT access, not OpenAI API credits. Eligibility requires
[institutional verification and a qualifying research
paper](https://help.openai.com/en/articles/20001406).

<a name="section-157"></a>

#### Continue Codex tasks more reliably on iOS

ChatGPT for iOS 1.2026.202 reconnects to tasks more reliably when you return to
the app or unlock your device with Face ID. Voice conversations use your chosen
ChatGPT voice and show usage-limit warnings, while the composer now suggests
installed plugins and their skills consistently with the desktop app.

The release also improves pause and resume controls for goals, inline tables
and visual themes, large workspace diffs, selected-text references, and model
restoration. Read the [July 27 iOS release
notes](https://learn.chatgpt.com/docs/changelog#codex-2026-07-27-mobile).

<a name="section-158"></a>

#### Compare security scans and manage findings

Hosted Codex Security plugin releases `0.1.14` and `0.1.15` add scan comparisons,
false-positive feedback, scoped `SECURITY.md` policies, and clearer repository
and finding histories. You can select findings for tracking in Linear or GitHub
Issues, with Codex reviewing the proposed action before you approve it.

Use the existing [Codex Security
workbench](https://learn.chatgpt.com/docs/security/plugin/workbench) to review saved scans, findings,
repository history, and remediation in the desktop app. The hosted plugin
catalog offers version `0.1.15`, while the public CLI plugin marketplace
offers version `0.1.11`. Check the [Codex Security plugin
changelog](https://learn.chatgpt.com/docs/security/plugin/changelog) before relying on a new feature.

<a name="section-159"></a>

#### Run security scans from the terminal, CI, or TypeScript

The public `@openai/codex-security` CLI and TypeScript SDK reached version
`0.1.5`, with release numbers separate from the Codex Security plugin. Use the
package to [run scans from the CLI](security/cli.md), review pull-request
changes and upload SARIF results in [CI](security/cli/ci.md), or run
resumable [bulk scans](security/cli/bulk-scans.md) across GitHub
repositories or a pinned CSV inventory.

The [Codex Security TypeScript SDK](security/sdk.md) also lets you build
scanning, progress reporting, cost controls, and cancellation into your own
tools. The package is public, but running scans still requires Codex Security
access. Some full-repository scans also require Trusted Access for Cyber.

<a name="section-160"></a>

#### Organize sessions and extend Codex CLI 0.146.0

[Codex CLI 0.146.0](https://github.com/openai/codex/releases/tag/rust-v0.146.0)
lets you name a new chat with `/new release prep` or `/clear bug bash`, pin
important threads, and switch between side conversations without closing them.
It also adds temporary conversation forks, standalone web search for compatible
custom model providers, executor-provided skills, and support for Agent Plugins
manifests, workspace plugin publishing, and other plugin marketplaces.

For custom clients, the [app server](app-server.md) can filter pinned
threads, create in-memory forks, inspect installed connector state, and read
connector metadata. Experimental WebSocket support also connects app-server to
remote Code Mode hosts. Review the
[app-server security requirements](app-server.md#connect-the-cli-terminal-ui)
before exposing a remote connection. The release also improves proxy support,
MCP reconnection, terminal responsiveness, and Windows sandbox reliability.

<a name="section-161"></a>

#### Use GPT-5.6 Sol for hosted Codex work

[GPT-5.6 Sol](models.md#recommended-models) now powers Codex cloud code
review and quality assurance for eligible customers. Sol is the flagship
GPT-5.6 model for complex coding, research, computer use, and security work.
Codex cloud selects its model automatically; Terra and Luna remain available on
supported local and web surfaces.

<a name="section-162"></a>

#### Prepare for the GPT-5.4 model retirement

On August 31, GPT-5.4 and GPT-5.4 mini will retire from Codex for users signed
in with ChatGPT. Replace `gpt-5.4` with `gpt-5.6-terra` and `gpt-5.4-mini`
with `gpt-5.6-luna` in workspace defaults, saved model settings, managed
configurations, custom agents, and scheduled tasks.

The OpenAI API and Codex sessions authenticated with an API key are not
affected. Review the [deprecated Codex models](models.md#deprecated-codex-models)
and [workspace model
availability](https://learn.chatgpt.com/docs/enterprise/workspace-model-availability) before the
cutoff.

<a name="section-163"></a>

#### July 20–24, 2026

<a name="section-164"></a>

#### Talk through work with ChatGPT Voice

[ChatGPT Voice](features/voice.md), powered by GPT-Live, lets you talk
through work and coordinate tasks in Chat, Work, and Codex in the ChatGPT desktop
app. Start a new chat or task in voice mode, then ask ChatGPT to start, check, or
steer work in other threads.

On macOS, say, “Take a look at this” to share an [appshot](appshots.md) of
your frontmost window when **Screen context** is on.

Voice is available with Plus, Pro, Business, Edu, and Enterprise plans in the
desktop app and through [Remote on iOS](remote-connections.md#set-up-mobile-access).

<a name="section-165"></a>

#### Work across multiple folders in one local project

Local projects in the ChatGPT desktop app can now include multiple related
folders. Choose a primary folder for new chats, Git operations, and automatic
discovery of `AGENTS.md`, skills, and `config.toml`. Secondary folders remain
available for file search, reading, and editing.

Open **Edit project** to [add folders and choose the primary
folder](https://learn.chatgpt.com/docs/projects#use-local-projects-for-folders-and-codebases).

[Read the July 23 release notes](changelog.md#codex-2026-07-23-app).

<a name="section-166"></a>

#### July 13–17, 2026

<a name="section-167"></a>

#### Keep Work conversations and Projects together on desktop

The ChatGPT desktop app now keeps Chat and Work conversations together in the
ChatGPT view. Cloud Work conversations sync across web, mobile, and desktop;
local Work conversations stay on your computer. ChatGPT Projects are available
in the desktop app. Codex keeps its dedicated view and separate history for
developer workflows.

[Compare ChatGPT Work and Codex on
desktop](https://learn.chatgpt.com/docs/get-started-with-chatgpt#compare-chatgpt-work-and-codex-on-desktop) to choose the
view that fits your task.

**Prompt:**

```text
Open the Launch project, review its files and recent conversations, and continue the launch plan from the latest Work conversation.
```

<a name="section-168"></a>

#### Control parallel Codex work with Codex Micro

On July 15, OpenAI and Work Louder launched
[Codex Micro](features/codex-micro.md), a limited-run physical control
surface for Codex in the ChatGPT desktop app. Its Agent Keys show the status of
up to six chats and switch between them. Customizable Command Keys, an analog
stick, and a dial can trigger common actions or skills, start push-to-talk, and
adjust reasoning effort without leaving the keyboard.

<a name="section-169"></a>

#### Use GPT-5.6 through Amazon Bedrock

GPT-5.6 Sol, Terra, and Luna reached general availability through Amazon
Bedrock. Local ChatGPT Work and Codex surfaces can use the built-in
[`amazon-bedrock` provider](amazon-bedrock.md) with a Bedrock API key or the
AWS SDK credential chain. This includes Work and Codex in the ChatGPT desktop
app, Codex CLI, the IDE extension, and the Codex SDK.

<a name="section-170"></a>

#### Inspect Codex task visualizations on iOS

ChatGPT for iOS 1.2026.188 added inline visualizations to Codex tasks and
improved creating and managing tasks from conversations, including reliable
links to newly created tasks. Read the
[July 13 iOS release notes](changelog.md#codex-2026-07-13-mobile).

<a name="section-171"></a>

#### July 6–10, 2026

<a name="section-172"></a>

#### Take on ambitious work in ChatGPT

[ChatGPT Work](use-chatgpt-for-work.md) in ChatGPT can gather context from
your files and [plugins](plugins.md),
take action across workflows, and create reviewable documents, presentations,
spreadsheets, Sites, and other finished work. Powered by
[GPT-5.6](models.md), it can break a goal into steps and work for hours while
you follow its progress, answer questions, change direction, and approve
important actions.

[Scheduled tasks](automations.md) can keep that work moving when you're away
by running once, on a schedule, when an event occurs, or while monitoring for
changes.

**Prompt:**

```text
Create a launch brief from the attached research and campaign template. Show me the plan and flag missing information before you build the final document, then adapt the approved brief into assets for three markets.
```

<a name="section-173"></a>

#### Choose the right GPT-5.6 model

The [GPT-5.6 family](models.md#recommended-models) offers three recommended
models across ChatGPT Work, the ChatGPT desktop app, Codex CLI, and the Codex IDE
extension. Sol is the flagship for complex coding, computer use, research, and
security work. Terra balances capability and cost for everyday work, while Luna
is the fastest, lowest-cost option. The default **Power** setting uses Sol with
medium reasoning.

<a name="section-174"></a>

#### Use Codex in the ChatGPT desktop app

On July 9, the Codex app merged into the
[ChatGPT desktop app](app.md) for macOS and Windows. Codex keeps its
dedicated coding experience alongside ChatGPT's Chat and Work. The Codex
experience includes inline editing in diffs, pull request review in the side panel, faster
[Computer Use](computer-use.md) powered by GPT-5.6, and multi-repository
projects.

Existing Codex app users can update as usual. You can make Codex the default
view, use the Codex logo as the app icon, and access desktop Codex projects from
the ChatGPT mobile app. The updated desktop app is available globally on every
ChatGPT plan, including Free.

<a name="section-175"></a>

#### June 15–19, 2026

<a name="section-176"></a>

#### Turn demonstrated workflows into reusable skills

[Record & Replay](extend/record-and-replay.md) lets you show ChatGPT or
Codex a workflow on macOS and turn the demonstration into a reusable skill. Use
it for repetitive tasks that are easier to show than describe, then refine the
generated skill and replay it with new inputs. Initial availability excludes
the EEA, the United Kingdom, and Switzerland, and requires Computer Use.

<a name="section-177"></a>

#### Continue a chat on another host

[Chat handoff](remote-connections.md#hand-off-a-chat-between-hosts)
moves a chat and its Git state between your local computer and a connected
remote host. Codex can create or reuse a worktree on the destination, transfer
the chat, and continue from the matching project.

The same desktop release adds bulk actions to scheduled run history, so
you can mark every run as read or archive eligible runs together.

<a name="section-178"></a>

#### Browse and review workspaces from iOS

In the ChatGPT mobile app, **Remote** added a workspace file browser, a
directory picker for new chats, expand-and-collapse controls for diffs, and
per-chat or cross-chat MCP approval choices on iOS.

Computer Use, the Chrome extension, Memories, and Chronicle also began
rolling out to the EEA, the United Kingdom, and Switzerland. Memories remain
off by default in those regions, and Chronicle is an opt-in research preview
for ChatGPT Pro subscribers on macOS.

Read the [June 15 iOS](changelog.md#codex-2026-06-15-mobile),
[June 16 availability](changelog.md#codex-2026-06-16-app), and
[June 18 app](changelog.md#codex-2026-06-18-app) release notes.

<a name="section-179"></a>

#### June 8–12, 2026

<a name="section-180"></a>

#### Debug web apps with Browser Developer mode

[Developer mode](browser.md#app-developer-mode) gives Codex controlled
access to Chrome DevTools Protocol capabilities in Chrome and the built-in
browser. Codex can inspect network traffic, console output, runtime errors, and
page state while it profiles or debugs your app. Under **Developer mode** in
**Settings** > **Browser**, turn on **Enable full CDP access**. Codex asks for
explicit approval before it uses that access on a website.

Browser use is also up to twice as fast because CDP and DOM snapshot
optimizations reduce browser round trips.

**Prompt:**

```text
Use @Browser to reproduce the slow checkout. Inspect the network timing and console errors, fix the cause, and verify the result.
```

<a name="section-181"></a>

#### Bring your setup to Codex

New migration flows can import supported setup from other coding agents during
onboarding. The Codex app also added `/init` for creating project instructions,
plus improved plugin management, browser diagnostics, and completed-chat
summaries.

<a name="section-182"></a>

#### Set up Codex chats from iOS

Remote on iOS can now choose a branch, create a worktree, run an environment
setup script, manage goals, and add inline review comments.

Read the [June 9 app](changelog.md#codex-2026-06-09-app),
[June 9 iOS](changelog.md#codex-2026-06-09-mobile), and
[June 11 app](changelog.md#codex-2026-06-11-app) release notes.

<a name="section-183"></a>

#### June 1–5, 2026

<a name="section-184"></a>

#### Build and deploy websites with Sites

[Sites](sites.md) lets ChatGPT create, save, deploy, and inspect websites,
dashboards, internal tools, web apps, and games hosted by OpenAI. Sites has a
dedicated entry point in ChatGPT on the web and desktop, where you can return to
projects and manage hosted environment values and secrets without assembling a
separate deployment stack.

**Prompt:**

```text
Build a responsive launch dashboard from this project with Sites. Validate it at mobile and desktop sizes, then save a version for review. Do not deploy it until I approve the saved version.
```

<a name="section-185"></a>

#### Use Codex with Amazon Bedrock

You can [use Codex with Amazon Bedrock](amazon-bedrock.md) for local
workflows with AWS-managed authentication, account controls, and billing.
Remote on iOS also added an optional in-app lock, follow-up behavior settings,
line wrapping for diffs, and SSH connections to Windows machines. The desktop
app added terminal placement controls and activity insights in the profile
view.

[Read all June 2026 release notes](changelog.md#month-2026-06).

<a name="section-186"></a>

#### May 25–29, 2026

<a name="section-187"></a>

#### Use Windows apps and control Codex remotely

[Computer use](computer-use.md#windows-foreground-use) added support for
seeing, clicking, and typing in Windows desktop apps. Install the Computer Use
plugin before starting. On Windows, Codex uses the active desktop and takes
over the foreground while the task runs. Remote connections also support
Windows. In the ChatGPT mobile app, open **Remote** to start work on a Windows
device, or use a Mac running the ChatGPT desktop app and check progress from
elsewhere.

**Prompt:**

```text
Use @Computer to open the Windows app, reproduce the export failure, save a diagnostic file, and summarize the exact steps that trigger the problem.
```

Remote on iOS also added Spotlight and Shortcuts entry points, archived-chat
browsing, `/side`, and options to save or copy rendered images. The desktop app
added chat coordination for local projects and worktrees, content and
branch-name search for past chats, and consistent visual identifiers for
background subagents.

Read the [May 25 iOS](changelog.md#codex-2026-05-25-mobile) and
[May 29 app](changelog.md#codex-2026-05-28-app) release notes.

<a name="section-188"></a>

#### May 18–22, 2026

<a name="section-189"></a>

#### Give Codex context from any Mac app with Appshots

[Appshots](appshots.md) send the frontmost app window to Codex with a
screenshot and available text when you press both Command keys. Codex gets
working context from design tools, dashboards, documents, and other apps
without requiring you to copy, paste, or describe what's on screen.

**Prompt:**

```text
Use this appshot as the visual reference. Match the selected screen in the app, then open a preview and compare spacing, typography, and color.
```

<a name="section-190"></a>

#### Follow long-running goals

[Goal mode](prompting.md#goal-mode) left experimental status and is
available in the Codex app, IDE extension, and CLI for objectives that can take
hours or days. [Locked use](computer-use.md#locked-use) lets Codex
continue approved computer-use work after a Mac locks, including through
**Remote** in the ChatGPT mobile app. ChatGPT Business workspaces can also
[share reusable plugin bundles with workspace members](https://developers.openai.com/plugins/build/plugins#share-a-local-plugin-with-your-workspace).

[Read the May 21 launch notes](changelog.md#codex-2026-05-21).

<a name="section-191"></a>

#### May 11–15, 2026

<a name="section-192"></a>

#### Continue desktop work from mobile

In the ChatGPT mobile app, **Remote** connects to a Mac running the ChatGPT
desktop app. Because work runs on the connected host, your projects, files,
credentials, plugins, skills, and configuration remain available when you
continue from your phone. See [Remote connections](remote-connections.md)
to set up a host and pick up work from another device.

<a name="section-193"></a>

#### Automate trusted workflows

Hooks reached general availability for running custom commands at key points in
the agent lifecycle. ChatGPT Enterprise admins can also enable
[Codex access tokens](enterprise/access-tokens.md) for trusted scripts,
schedulers, and private CI runners. Enterprise guidance expanded to cover
managed setup and controls for Codex.

[Read the May 14 launch notes](changelog.md#codex-2026-05-13-app).

<a name="section-194"></a>

#### May 4–8, 2026

<a name="section-195"></a>

#### Work across browser tabs with the Chrome extension

The [Chrome extension](chrome-extension.md) can work in
parallel across tabs in the background without taking over your browser. You
control which websites Codex can use, making it practical to combine research,
data entry, and verification across web apps in one task.

**Prompt:**

```text
Compare the open product pages, collect the plan limits in a table, cite each source tab, and flag any differences that need a manual check.
```

The Codex app also added dictation cleanup and a custom dictionary for names,
file paths, and code symbols. ChatGPT Enterprise workspace owners can allow
members to create [Codex access tokens](enterprise/access-tokens.md) for
trusted, non-interactive local workflows.

Read the [May 5 app](changelog.md#codex-2026-05-05-app),
[May 5 access-token](changelog.md#codex-2026-05-05), and
[Codex for Chrome](changelog.md#codex-2026-05-07) launch notes.

<a name="section-196"></a>

#### April 20–24, 2026

<a name="section-197"></a>

#### Use GPT-5.5 for complex work

[GPT-5.5](models.md) arrived in Codex as the recommended model for most
tasks, with strengths across implementation, debugging, testing, computer use,
research, and finished knowledge-work outputs.

<a name="section-198"></a>

#### Let Codex operate the browser and review approvals

[Computer Use in the built-in browser](browser.md#app-computer-use-in-the-browser)
lets Codex click through local development servers and file-backed pages to
reproduce issues and verify fixes. Eligible approval requests can also go
through [automatic approval review](sandboxing/auto-review.md),
which shows the review status and risk before the action runs.

**Prompt:**

```text
Use @Browser to open the local app, reproduce the checkout failure, fix it, and verify the flow end to end.
```

[Read the April 23 launch notes](changelog.md#codex-2026-04-23).

<a name="section-199"></a>

#### April 13–17, 2026

<a name="section-200"></a>

#### Preview and operate work in one place

The [built-in browser](browser.md) added live previews and page
comments, while [Computer Use](computer-use.md) let Codex see and
operate macOS apps. Together, they made visual implementation and end-to-end
verification part of the same task as the code change.

<a name="section-201"></a>

#### Start with a chat and keep it moving

[Standalone chats](projects.md#start-without-a-project) made it
possible to begin without choosing a project folder. The same release added
[scheduled tasks inside a chat](automations.md#schedule-a-task-inside-a-chat),
pull-request context, richer file previews, and [Memories](customization/memories.md) for
work that spans chats.

[Read the April 16 Codex app release notes](changelog.md#codex-2026-04-16-app).

<a name="section-202"></a>

#### April 6–10, 2026

<a name="section-203"></a>

#### Review and ship pull requests in the app

The review experience added collapsible inline comments, inline and detached
review modes, and clearer Git and source context. Pull-request activity,
comments, and push choices then moved into the app alongside workspace file
tabs, so you could inspect a change and respond without switching tools.

Read the [April 9](changelog.md#codex-2026-04-09-app) and
[April 10](changelog.md#codex-2026-04-10-app) Codex app release notes, or
learn how to [review changes in the app](code-review.md).

<a name="section-204"></a>

#### March 23–27, 2026

<a name="section-205"></a>

#### Package workflows as plugins

[Plugins](plugins.md) launched as installable bundles of skills,
connectors, and MCP servers. They made complete workflows easier to discover,
install, and share, while redesigned plugin and skill pages made their contents
and status clearer. Search for past chats also arrived that week.

Read the [task search](changelog.md#codex-2026-03-24-app),
[plugins launch](changelog.md#codex-2026-03-25), and
[Codex app](changelog.md#codex-2026-03-25-app) release notes.

<a name="section-206"></a>

#### March 16–20, 2026

<a name="section-207"></a>

#### Branch earlier and choose tools from the composer

You could fork a chat from an earlier message, making it easier to try a new
approach without losing the original path. Model and reasoning commands became
available while drafting, enabled skills appeared in the `@` menu, and GPT-5.4
mini added a faster option for lighter tasks and subagents.

Read the [GPT-5.4 mini](changelog.md#codex-2026-03-17),
[chat control](changelog.md#codex-2026-03-18-app), and
[skill menu](changelog.md#codex-2026-03-19-app) release notes.

<a name="section-208"></a>

#### March 9–13, 2026

<a name="section-209"></a>

#### Schedule work with the right environment

[Scheduled tasks](automations.md) could run locally or in a worktree
with an explicit model and reasoning level. Reusable templates made common
tasks faster to configure, and custom themes made the workspace easier to
personalize.

<a name="section-210"></a>

#### Let Codex inspect terminal output

Codex also learned to read the [integrated terminal](integrated-terminal.md#run-and-validate-your-project)
for the current chat. It could inspect a running development server or build
output directly instead of asking you to paste it.

**Prompt:**

```text
Every weekday, inspect changes from the last 24 hours, find one likely regression, fix it in a worktree, run the smallest relevant tests, and report the evidence.
```

Read the [March 11](changelog.md#codex-2026-03-11-app) and
[March 12](changelog.md#codex-2026-03-12-app) Codex app release notes.

<a name="section-211"></a>

#### March 2–6, 2026

<a name="section-212"></a>

#### Run Codex natively on Windows

The Codex app launched on [Windows](windows/windows-app.md) with native PowerShell
and sandbox support, plus worktrees, scheduled tasks, and skills. WSL remained
available for developers who preferred a Linux environment.

<a name="section-213"></a>

#### Move chats between Local and Worktree

[Local and Worktree handoff](environments/git-worktrees.md#working-between-local-and-worktree)
made it possible to move an active chat while preserving its context. GPT-5.4
also arrived in Codex that week for coding, computer use, and longer-context
workflows.

Read the [Windows launch](changelog.md#codex-2026-03-04-app),
[worktree handoff](changelog.md#codex-2026-03-03-app), and
[GPT-5.4](changelog.md#codex-2026-03-05) release notes.

<a name="section-214"></a>

#### February 9–13, 2026

<a name="section-215"></a>

#### Iterate in real time and branch an approach

GPT-5.3-Codex-Spark entered research preview as a near-instant model for
real-time coding iteration. The app also added chat forking and a
floating, always-on-top chat window, so you could explore another approach or
keep Codex beside an editor or browser.

Read the [Spark](changelog.md#codex-2026-02-12) and
[Codex app](changelog.md#codex-2026-02-12-app) release notes, or see the
current [model guide](models.md).

<a name="section-216"></a>

#### February 2–6, 2026

<a name="section-217"></a>

#### The Codex app launches on macOS

The Codex app launched as a desktop workspace for parallel project chats,
built-in Git review, worktrees, skills, scheduled tasks, and voice dictation.
Those capabilities now live in Codex in the [ChatGPT desktop app](app.md).

<a name="section-218"></a>

#### Steer active work and add files

Mid-turn steering made it possible to redirect Codex without stopping an
active response, and file attachments expanded beyond images. These patterns
became the foundation for [steering and queuing](prompting.md#steering-and-queuing)
follow-ups with the context Codex needs.

Read the [Codex app launch notes](changelog.md#codex-2026-02-02) and
[February 5 app release notes](changelog.md#codex-2026-02-05-app).

### ChatGPT

Source: [ChatGPT](_home.md)

Use ChatGPT for ambitious work and software development

<a name="section-219"></a>

### Feature Maturity

Source: [Feature Maturity](feature-maturity.md)

Some ChatGPT and Codex features ship behind a maturity label so you can understand how reliable each one is, what might change, and what level of support to expect.

| Maturity          | What it means                                                                                                 | Guidance                                                                      |
| ----------------- | ------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------- |
| Under development | Not ready for use.                                                                                            | Don't use.                                                                    |
| Experimental      | Unstable and OpenAI may remove or change it.                                                                  | Use at your own risk.                                                         |
| Beta              | Ready for broad testing; complete in most respects, but some aspects may change based on user feedback.       | OK for most evaluation and pilots; expect small changes.                      |
| Stable            | Fully supported, documented, and ready for broad use; behavior and configuration remain consistent over time. | Safe for production use; removals typically go through a deprecation process. |
| Deprecated        | Still available for compatibility, but no longer recommended; OpenAI may remove it in a future release.       | Avoid new use and plan to migrate.                                            |

<a name="section-220"></a>

### Pricing

Source: [Pricing](pricing.md)

If your Plus, Pro, or Business plan shares an allowance between ChatGPT and
Codex, text replies on Instant don't count toward it. If ChatGPT switches
to higher reasoning or generates an image, that step counts even if you
started on Instant. Check **Settings** > **Usage** for your remaining
allowance and reset times.

- **Included usage:** Your ChatGPT plan includes a usage allowance. See
  [plan options](codex-manual.md#section-221) and [included usage](codex-manual.md#section-222).
- **Credits and pay-as-you-go:** Eligible plans can extend usage with credits
  or USD usage-based billing. See [token rates](codex-manual.md#section-224) and
  [speed multipliers](codex-manual.md#section-223).
- **API-key billing:** API-key sessions use separate [API pricing](https://developers.openai.com/api/docs/pricing),
  not your ChatGPT allowance. API prices don't estimate included tasks.

<a name="section-221"></a>

#### Pricing options

**Free** ($0 /month):

Explore Codex capabilities on quick coding tasks.

- GPT-6 Luna at Standard speed in the desktop app, subject to rollout

[Get Free](https://chatgpt.com/plans/free/)

**Go** ($8 /month):

Use Codex for lightweight coding tasks.

- GPT-6 Luna at Standard speed in the desktop app, subject to rollout

[Get Go](https://chatgpt.com/plans/go)

**Plus** ($20 /month):

Power a few focused coding sessions each week.

- Codex on the web, in the CLI, in the IDE extension, and on iOS
- Cloud-based integrations like automatic code review and Slack
  integration
- [Model options](codex-manual.md#section-234) include GPT-6.3 Astra,
  GPT-6.2 Sol, and GPT-6 Luna
- Flexibly extend usage with [ChatGPT credits](codex-manual.md#credits-overview)
- Other [ChatGPT features](https://chatgpt.com/pricing) as part of the
  Plus plan

[Get Plus](https://chatgpt.com/explore/plus?utm_internal_source=openai_developers_codex)

**Pro** (From $100 /month):

Choose the Pro plan that fits your usage.

Everything in Plus and:

- Plans at $100, $200, or $500 USD per month
- [Ultrafast](agent-configuration/speed.md#ultrafast-mode) (on eligible tiers)
- Other [ChatGPT features](https://chatgpt.com/pricing) as part of the
  Pro plan

[Get Pro](https://chatgpt.com/explore/pro?utm_internal_source=openai_developers_codex)

[Compare Pro plans and usage limits.](https://help.openai.com/en/articles/9793128-about-chatgpt-pro-plans)

**API Key**:

Great for automation in shared environments like CI.

- Codex in the CLI, SDK, or IDE extension
- No cloud-based features (GitHub code review, Slack, etc.)
- Model availability follows the API models available to your key
- Pay for Codex usage based on [API pricing](https://developers.openai.com/api/docs/pricing)

[Learn more](auth.md)

**Business** ($20 / user / month*):

Bring Codex into your startup or growing business.

- Access ChatGPT and Codex across desktop and mobile apps
- Larger virtual machines to run cloud chats faster
- Flexibly extend usage with [ChatGPT credits](codex-manual.md#credits-overview)
- A secure, dedicated workspace with essential admin controls, SAML SSO,
  and MFA
- No training on your business data by default. [Learn
  more](https://openai.com/business-data/)
- Other [ChatGPT features](https://chatgpt.com/pricing) as part of the
  Business plan

[Get Business](https://chatgpt.com/team-sign-up)

*2+ users, billed annually. $25 per user per month when billed monthly.

**Enterprise & Edu**:

Unlock Codex for your entire organization with enterprise-grade functionality.

Everything in Business and:

- Priority request processing
- Enterprise-level security and controls, including SCIM, EKM, user
  analytics, domain verification, and role-based access control
  ([RBAC](https://help.openai.com/en/articles/11750701-rbac))
- Audit logs and usage monitoring via the [Compliance
  API](https://chatgpt.com/public/admin/api-reference#tag/Codex%20Tasks)
- Data retention and data residency controls
- Other [ChatGPT features](https://chatgpt.com/pricing) as part of the
  Enterprise plan

[Contact sales](https://chatgpt.com/contact-sales?utm_internal_source=openai_developers_codex)

<a name="section-222"></a>

#### Included usage

The number of messages you can send depends on the model used, size and
complexity of your tasks, and whether you run them locally or in the cloud.
Small scripts or routine functions may consume only a fraction of your
allowance, while larger projects, long-running tasks, or extended sessions that
require the agent to hold more context will use significantly more per message.

Tasks that look similar can consume different amounts of your allowance. Model
choice, context, reasoning, tool use, retrieval, and caching all affect usage,
so prompt length alone isn't a reliable estimate.

Compare [GPT-6.3 Astra](models.md#app-gpt-63-astra) and
[GPT-6.2 Sol](models.md#app-gpt-62-sol), or see [all models](models.md).

The estimates below show local messages per five-hour period for Plus and
Standard Business. Pro plans currently have no five-hour limit. Cloud tasks
may use more of your allowance than local messages. Usage depends on the model
and task. These estimates are not fixed message limits; check your
[usage dashboard](codex-manual.md#section-231) for current limits
and reset times.

      Model

        Plus

        Standard Business

      GPT-6.3 Astra
      18-150
      18-150

      GPT-6.2 Astra
      6-50
      6-50

      GPT-6.2 Sol
      17-180
      17-180

      GPT-6 Astra
      5-45
      5-45

      GPT-6.1 Sol
      15-160
      15-160

      GPT-6.1 Terra
      35-285
      35-285

      GPT-6 Sol
      15-150
      15-150

      GPT-6 Luna
      350-3,000
      350-3,000

        Local messages and cloud chats share your plan's usage allowance. Weekly
        limits may also apply.

        Enterprise/Edu users with flexible pricing have no fixed rate limits.
        Usage scales with [credits](codex-manual.md#credits-overview).

        Enterprise and Edu plans without flexible pricing have the same per-seat
        usage limits as Plus for most features. GPT-6.3 Astra usage limits
        differ on these plans.

Usage limits are shared with other agentic features once pricing for those
features is effective. This currently includes [ChatGPT for
Excel](https://help.openai.com/articles/20001063) on Plus and Pro.

GPT-6.1 Sol usage drawn from your subscription has no long-context surcharge
in Codex or ChatGPT.

<a name="section-223"></a>

#### Speed multipliers

Speed multipliers are relative to Standard mode for the same model, where
available. Credits / PAYG means purchased credits and Enterprise pay-as-you-go
usage.

    Fast

On ChatGPT Business, Fast uses the Standard rate through December 31, 2026.

| Model         | Included usage | Credits / PAYG |
| ------------- | -------------- | -------------- |
| GPT-6.3 Astra | 2x             | 2x             |
| GPT-6.2 Astra |
| GPT-6.2 Sol   | 2x             | 2x             |
| GPT-6.1 Sol   |
| GPT-6.1 Terra | 2.5x           | 2x             |
| GPT-6 Astra   |
| GPT-6 Sol     |
| GPT-6 Luna    | 2.5x           | 2x             |

    Ultrafast

| Model         | Included usage | Credits / PAYG |
| ------------- | -------------- | -------------- |
| GPT-6.2 Astra |
| GPT-6.2 Sol   | 6x             | 3x\* / 6x      |
| GPT-6 Astra   | 8x             | 6x             |
| GPT-6.1 Sol   | 8x             | 6x             |

\* For GPT-6.2 Astra and GPT-6.2 Sol, eligible overages paid with purchased
credits and eligible Enterprise pay-as-you-go usage cost 3x the Standard rate
through February 28, 2027. Both cost 6x starting March 1, 2027 (Pacific time).
Included usage stays at 6x throughout.

Check your [usage dashboard](codex-manual.md#section-231) for
current limits and reset times. See [Speed](agent-configuration/speed.md)
for supported models, plan eligibility, and administrator controls.

<a name="section-224"></a>

#### Token rates

Tokens are small units of information that ChatGPT reads and writes. Your
prompt, files, chat history, tool results, and ChatGPT's response all
use tokens.

Credits are the unit used to pay for eligible usage on credit-based plans.
After you reach your included limits, available credits let you continue
working. Credit purchase prices and applicable discounts depend on your plan
or agreement.

The rates below are for Standard speed, quoted in credits per million input
tokens, cached input tokens, and output tokens. [Learn more about
tokens](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them).

GPT-6.2 Sol and GPT-6.2 Sol Work have the same token rates at Standard speed.

With GPT-6.3 Astra, audio and video use input tokens. For video, sampled frames
count as image input. Any audio processed counts as 20 input tokens per second.
There’s no separate video fee.

Codex credit billing has no separate cache-write charge. API-key usage follows
[API pricing](https://developers.openai.com/api/docs/pricing).

Check your [usage dashboard](codex-manual.md#section-231) for your
plan's current limits.

A small subset of Enterprise customers should continue using the legacy rate
card until we migrate you to the new token-based pricing. For more information,
[contact OpenAI
sales](https://chatgpt.com/contact-sales?utm_internal_source=openai_developers_codex).

        Credits per 1M tokens

          Input Tokens

          Cached input tokens

          Output Tokens

        GPT-6.3 Astra
        200 credits
        10 credits
        1,000 credits

        GPT-6.2 Astra
        200 credits
        10 credits
        1,000 credits

        GPT-6 Astra
        250 credits
        25 credits
        1,250 credits

        GPT-6.2 Sol
        50 credits
        2.5 credits
        250 credits

        GPT-6.1 Sol
        50 credits
        2.5 credits
        250 credits

        GPT-6.1 Terra
        25 credits
        1.25 credits
        125 credits

        GPT-6 Sol
        50 credits
        5 credits
        250 credits

        GPT-6 Luna
        2.5 credits
        0.25 credits
        12.5 credits

        GPT-5.6 Sol
        125 credits
        12.5 credits
        750 credits

        Daybreak Blue
        125 credits
        12.5 credits
        750 credits

        Daybreak Red
        312.5 credits
        31.25 credits
        1875 credits

        GPT-5.6 Terra
        50 credits
        5 credits
        300 credits

        GPT-5.6 Luna
        5 credits
        0.5 credits
        30 credits

        GPT-6 Rosalind Research *
        250 credits
        25 credits
        1,250 credits

        GPT-5.5 Rosalind Research
        125 credits
        12.5 credits
        625 credits

        GPT-5.5 Rosalind Discovery
        125 credits
        12.5 credits
        625 credits

        GPT-Image-2 (image)
        200 credits
        50 credits
        750 credits

        GPT-Image-2 (text)
        125 credits
        31.25 credits
        250 credits

          A typical Codex task with GPT-6.2 Sol may use 2–15 credits.

          For USD usage-based billing at Standard speed, GPT-6.3 Astra and
          GPT-6.2 Astra each cost $8 per million input tokens, $0.40 per million
          cached input tokens, and $40 per million output tokens. GPT-6.2 Sol
          costs $2, $0.10, and $10 per million input, cached input, and output
          tokens, respectively. See
          [Speed](agent-configuration/speed.md) for availability
          and billing details.

          Daybreak access requires [Trusted Access for
          Cyber](https://learn.chatgpt.com/docs/cyber-safety#trusted-access-for-cyber) approval.
          Daybreak Blue uses GPT-5.6 Sol credit rates. Daybreak Red requires
          separate approval and provisioning.

\* GPT‑6 Rosalind Research promotional pricing is available at least through December 31, 2026.

The GPT-5.6 Sol promotion for purchased credits ran at least through
November 21, 2026, and has now ended. For past usage, the rates in effect at
the time still apply.

[Learn more about credits in ChatGPT Plus and
Pro.](https://help.openai.com/en/articles/12642688)

[Learn more about credits in ChatGPT Business, Enterprise, and
Edu.](https://help.openai.com/en/articles/11487671-flexible-pricing-for-the-enterprise-edu-and-business-plans)

For Business and Enterprise/Edu credit billing, use the [credit-based rate card](https://help.openai.com/en/articles/11481834-chatgpt-rate-card-business-enterpriseedu-credit-based-pricing). If your Enterprise agreement specifies usage-based billing in USD, use the [Enterprise USD rate card](https://help.openai.com/en/articles/20001415-chatgpt-rate-card-enterprise-token-based-pricing) and your agreement instead. Workspace administrators can also review [ChatGPT usage and cost](enterprise/chatgpt-work-usage-and-cost.md#understand-tokens-and-credits).

<a name="section-225"></a>

#### Invite friends and coworkers

Eligible users can send Codex invitations from the profile menu in the
lower-left corner of the app. Choose **Invite a friend** on an eligible personal
plan or **Invite a coworker** in an eligible Business workspace, enter the
recipient's email address, and send the invitation.

The invitation dialog shows the current reward, recipient requirements, invite
limits, and when rewards expire for your plan or promotion. Personal and
Business referral programs have separate rewards and eligibility rules.
Referrals aren't currently available for ChatGPT Enterprise.

Business referrals use separate shared-workspace credit rewards; review the
[current terms](https://help.openai.com/en/articles/20001271) before you send an
invitation.

<a name="section-226"></a>

#### Frequently asked questions

<a name="section-227"></a>

#### How much does Sites cost?

Sites is available in public beta on eligible plans. Availability depends on your region and workspace settings.

We plan to show your Sites hosting usage in the app starting January 1, 2027. Hosting is free through January 31, 2027. We plan to start charging Plus, Pro, and Business customers for hosting usage above their monthly allowance on February 1, 2027. Enterprise billing follows your organization’s agreement.

See [Sites usage and cost](sites/usage-and-cost.md) for plan allowances, hosting rates, and a monthly cost estimate.

<a name="section-228"></a>

#### How much does Voice cost?

Voice in Desktop uses your existing Codex usage budget at $0.05 per
minute.

GPT-Live manages the live conversation. The model handling your task is billed
separately at its applicable token rates. Voice and tasks share your plan's usage
limits.

For Business, Edu, and Enterprise workspaces with credit-based billing, desktop
voice costs 1.25 credits per minute. This rate also applies when Plus and Pro
users spend additional credits. ChatGPT Voice in Desktop isn't available via API
key.

<a name="section-229"></a>

#### What happens when you hit usage limits?

If you reach a limit during a Codex turn, check your [usage
dashboard](https://chatgpt.com/codex/settings/usage) to see when the limit
resets. If you use up your shared allowance on Plus, Pro, or Business, you
can still start a text chat on Instant in ChatGPT.

On Plus and Pro, if you keep using Codex after you reach your included
limit, eligible requests can automatically use [credits you already
have](https://help.openai.com/en/articles/12642688). You can also buy more
credits without changing plans.

Business, Edu, and Enterprise plans with [flexible
pricing](https://help.openai.com/en/articles/11487671-flexible-pricing-for-the-enterprise-edu-and-business-plans)
can purchase additional workspace credits to continue working.

All users may also run extra local chats using an API key, with usage charged at
[standard API rates](https://platform.openai.com/docs/pricing).

<a name="section-230"></a>

#### How does image generation count toward usage limits?

Built-in image generation in Codex counts toward the same limits as local
messages and cloud chats. On average, generating an image uses 3–5 times as
much of your allowance as a similar turn without an image, depending on image
quality and size. After you reach your included limits, you can use
[credits](codex-manual.md#credits-overview) on eligible plans.

The Free plan doesn't include built-in image generation in Codex. You can
still [create images in ChatGPT](https://help.openai.com/en/articles/9275245-chatgpt-free-tier-faq)
with separate limits.

If you use Codex with an API key, [API pricing](https://developers.openai.com/api/docs/pricing) applies
instead of your ChatGPT limits.

<a name="section-231"></a>

#### Where can I see my current usage limits?

You can find your current limits in the [usage
dashboard](https://chatgpt.com/codex/settings/usage). If you want to see your
remaining limits during an active Codex CLI session, you can use `/status`.

Check the dashboard every week or two to understand your pace and remaining
capacity. If usage is higher than expected, consider whether a smaller model or
tighter task scope would still produce a useful result.

<a name="section-232"></a>

#### What counts as Code Review usage?

Code Review usage applies only when Codex runs reviews through GitHub, for
example, when you tag `@Codex` for review in a pull request or enable automatic
reviews on your repository. Reviews run locally or outside of GitHub count
toward your general usage limits.

<a name="section-233"></a>

#### What can I do to make my usage limits last longer?

The local-message counts above are estimates; the token table lists credit
rates per million tokens. To make your usage allowance last longer, try these
tips:

- **Control the size of your prompts.** Be precise with the instructions you
  give the agent, but remove unnecessary context.
- **Limit source material.** Provide only relevant files and, when possible,
  narrow the sources or date range.
- **Match the output to the need.** Define the audience, format, and length, and
  separate required work from optional improvements.
- **Reduce the size of your AGENTS.md.** If you work on a larger project, you
  can control how much context you inject through AGENTS.md files by [nesting
  them within your repository](https://learn.chatgpt.com/docs/agent-configuration/agents-md#layer-project-instructions).
- **Limit the number of MCP servers you use.** Every
  [MCP](extend/mcp.md) server adds more context to your messages and uses
  more of your limit. Disable MCP servers when you don’t need them.

For guidance on choosing and scoping tasks, see [Use ChatGPT
efficiently](https://learn.chatgpt.com/docs/prompting#use-work-efficiently).

<a name="section-234"></a>

#### Feature availability

GPT-6.3 Astra and GPT-6.2 Sol are available on Plus, Pro, Business, Enterprise,
and Edu in ChatGPT on the web, mobile, and desktop, and in the Codex app
and CLI. As GPT-6.3 Astra rolls out, check the model picker or use `/model` in
the Codex CLI to see which models you can use.

In managed workspaces, access depends on [workspace model settings](enterprise/workspace-model-availability.md).
API-key access follows [API model availability](https://developers.openai.com/api/docs/models).

[GPT-6.1 Terra](models.md#app-gpt-61-terra) is available for supported tasks in ChatGPT and Codex on
Plus, Pro, Business, Enterprise, and Edu plans. It does not support
UAE inference residency. The models you can select depend on your workspace and administrator controls.

- Feature is currently limited to only specific regions. Check the
  individual feature documentation to learn more about geographic restrictions.

† Some first party plugins are not available.

<a name="section-235"></a>

### Quickstart

Source: [Quickstart](quickstart.md)

import {
CompareArrows,
OpenBook,
} from "@components/react/icons/openai/index.react";

<a name="section-236"></a>

#### Where to use ChatGPT

Start [on the web](https://chatgpt.com) or in the [ChatGPT desktop app](app.md).
On a phone, use the [ChatGPT app for iOS or Android](quickstart.md#setup-mobile-sign-in).

<a name="section-237"></a>

#### Setup

Choose your device below. For a first task you can try in the same chat,
see [Use ChatGPT for work](use-chatgpt-for-work.md).

The models and tools you see in the message box depend on your plan and
workspace settings.

The ChatGPT desktop app is available for macOS, Windows, and Linux. Use it for
projects, local files, longer tasks, and quick chats. For supported Linux
distributions and package installation, see the
[Linux desktop app guide](linux/linux-app.md).

1. Install the ChatGPT desktop app

   Choose the version for your operating system:

   2. Open the ChatGPT desktop app and sign in

   Open the app, then sign in with your ChatGPT account.

   You may also use Codex with an API key. [Some features might not be available](pricing.md#feature-availability).

2. Choose a project or folder

   For a task that needs local files, open a folder you want ChatGPT to use.
   You can also create a project to keep related chats and files together. [Learn more about chats and projects](projects.md).

3. Start a chat

               - Select **ChatGPT** in the product selector, then start a new chat.
               - For a quick reply, try **Instant**. To give ChatGPT more time to reason,
                 choose a higher setting in the message box.
               - To work on code with developer tools, select **Codex** in the product selector.

               Learn more about [using ChatGPT](get-started-with-chatgpt.md).

4. Send your first message

   Describe your goal and add any files or context ChatGPT needs. Open an
   example in the desktop app, review the draft, and send it when you’re ready.

   Explore more [use cases](https://learn.chatgpt.com/use-cases).

You can start in your browser and return to the conversation later.

1. Open ChatGPT and sign in

   Go to [ChatGPT](https://chatgpt.com) and sign in with your ChatGPT account.

2. Start a chat or choose a project

   Start a chat or select a project. Projects can include chats, files, and instructions.

3. Adjust reasoning if needed

               Try **Instant** for a quick reply. ChatGPT may use higher reasoning
               for a more involved request. To choose a setting yourself, open
               the model or reasoning control in the message box.

               Learn more about [using ChatGPT](get-started-with-chatgpt.md).

4. Send your first message

   Open an example in ChatGPT, edit the draft, and add any files or context
   it needs before you send it.

5. Open the ChatGPT app

   On iOS or Android, sign in and start a new chat.

6. Adjust reasoning if needed

   Tap the message box. If you see an effort dial, tap it to review your
   choices. Try **Instant** for a quick answer or a higher setting for a
   task such as creating slides from your notes.

7. Send your message

   Describe what you need and attach any source files. In a supported
   conversation you can change effort again before sending a follow-up.

#### Next steps

For development in a terminal or editor, try [Codex CLI](codex/cli.md) or the
[Codex IDE extension](codex/ide.md). For remote coding tasks, select **Work in** >
**Cloud** on the web or desktop, or open **Codex** on mobile. Use the default
environment if available, or [prepare a reusable cloud environment](environments/cloud-environments.md#create-and-publish-an-environment).

[

    Use the ChatGPT desktop app to work with your local projects.

](/codex/app)
[

    Bring supported setup, projects, and recent work into ChatGPT.

](/codex/import)

<a name="section-238"></a>

## Execution Model and Workflows

<a id="execution-model-and-workflows"></a>

How Codex reasons through work, tasks, prompting, speed, and multi-agent coordination.

<a name="section-239"></a>

### Best practices

Source: [Best practices](https://learn.chatgpt.com/guides/best-practices.md)

If you’re new to Codex or coding agents in general, this guide will help you get better results faster. It covers the core habits that make Codex more effective across the [CLI](codex/cli.md), [IDE extension](codex/ide.md), and the [ChatGPT desktop app](app.md), from prompting and planning to validation, MCP, skills, and scheduled tasks.

Codex works best when you treat it less like a one-off assistant and more like a teammate you configure and improve over time.

A useful way to think about this: start with the right context for the task, use `AGENTS.md` for durable guidance, configure Codex to match your workflow, connect external systems with MCP, turn repeated work into skills, and automate stable workflows.

<a name="section-240"></a>

#### Strong first use: Context and prompts

Codex is already strong enough to be useful even when your prompt isn't perfect. You can often hand it a hard problem with minimal setup and still get a strong result. Clear [prompting](prompting.md) isn't required to get value, but it does make results more reliable, especially in larger codebases or higher-stakes tasks.

If you work in a large or complex repository, the biggest unlock is giving Codex the right context for the task and a clear structure for what you want done.

A good default is to include four things in your prompt:

- **Goal:** What are you trying to change or build?
- **Context:** Which files, folders, docs, examples, or errors matter for this task? You can @ mention certain files as context.
- **Constraints:** What standards, architecture, safety requirements, or conventions should Codex follow?
- **Done when:** What should be true before the task is complete, such as tests passing, behavior changing, or a bug no longer reproducing?

This helps Codex stay scoped, make fewer assumptions, and produce work that's easier to review.

If GPT-6.2 Sol is available to you, start there for most tasks. For a change
that spans packages, choose GPT-6.3 Astra from the model picker.
With either model, start with the reasoning effort your client selects. For GPT-6 Luna,
start with **High**. For GPT-6 Astra, start with **Light** (`low` in
configuration). See [Models](models.md) for available reasoning levels.

- Low for faster, well-scoped tasks
- Medium or High for more complex changes or debugging
- Extra High for long, agentic, reasoning-heavy tasks

To provide context faster, try using speech dictation inside the ChatGPT
desktop app to dictate what you want Codex to do rather than typing it.

<a name="section-241"></a>

#### Plan first for difficult tasks

If the task is complex, ambiguous, or hard to describe well, ask Codex to plan before it starts coding.

A few approaches work well:

**Use Plan mode:** For most users, this is the easiest and most effective option. Plan mode lets Codex gather context, ask clarifying questions, and build a stronger plan before implementation. Toggle with `/plan` or Shift+Tab.

**Ask Codex to interview you:** If you have a rough idea of what you want but aren't sure how to describe it well, ask Codex to question you first. Tell it to challenge your assumptions and turn the fuzzy idea into something concrete before writing code.

**Use a PLANS.md template:** For more advanced workflows, you can configure Codex to follow a `PLANS.md` or execution-plan template for longer-running or multi-step work. For more detail, see the [execution plans guide](https://developers.openai.com/cookbook/articles/codex_exec_plans).

<a name="section-242"></a>

#### Make guidance reusable with `AGENTS.md`

Once a prompting pattern works, the next step is to stop repeating it manually. That's where [AGENTS.md](agent-configuration/agents-md.md) comes in.

Think of `AGENTS.md` as an open-format README for agents. It loads into context automatically and is the best place to encode how you and your team want Codex to work in a repository.

A good `AGENTS.md` covers:

- repo layout and important directories
- How to run the project
- Build, test, and lint commands
- Engineering conventions and PR expectations
- Constraints and do-not rules
- What done means and how to verify work

The `/init` slash command in the CLI is the quick-start command to scaffold a starter `AGENTS.md` in the current directory. It's a great starting point, but you should edit the result to match how your team actually builds, tests, reviews, and ships code.

You can create `AGENTS.md` files at different levels: a global `AGENTS.md` for personal defaults that sits in `~/.codex`, a repo-level file for shared standards, and more specific files in subdirectories for local rules. If there’s a more specific file closer to your current directory, that guidance wins.

Keep it practical. A short, accurate `AGENTS.md` is more useful than a long file full of vague rules. Start with the basics, then add new rules only after you notice repeated mistakes.

If `AGENTS.md` starts getting too large, keep the main file concise and reference task-specific markdown files for things like planning, code review, or architecture.

When Codex makes the same mistake twice, ask it for a retrospective and update
`AGENTS.md`. Guidance stays practical and based on real friction.

<a name="section-243"></a>

#### Configure Codex for consistency

Configuration is one of the main ways to make Codex behave more consistently across sessions and surfaces. For example, you can set defaults for model choice, reasoning effort, sandbox mode, approval policy, profiles, and MCP setup.

A good starting pattern is:

- Keep personal defaults in `~/.codex/config.toml` (**Settings > Configuration > Open config.toml** in the ChatGPT desktop app)
- Keep repo-specific behavior in `.codex/config.toml`
- Use command-line overrides only for one-off situations (if you use the CLI)

[`config.toml`](config-file/config-basic.md) is where you define durable preferences such as MCP servers, multi-agent setup, and feature flags. Profile-specific overrides live in separate `$CODEX_HOME/profile-name.config.toml` files.

Codex ships with operating level sandboxing and has two key knobs that you can control. Approval mode determines when Codex asks for your permission to run a command and sandbox mode determines if Codex can read or write in the directory and what files the agent can access.

If you're new to coding agents, start with the default permissions. Keep approval and sandboxing tight by default, then loosen permissions only for trusted repos or specific workflows once the need is clear.

Note that the CLI, IDE extension, and ChatGPT desktop app all share the same configuration layers. Learn more on the [sample configuration](config-file/config-sample.md) page.

Configure Codex for your real environment early. Many quality issues are
really setup issues, like the wrong working directory, missing write access,
wrong model defaults, or missing tools and connectors.

<a name="section-244"></a>

#### Improve reliability with testing and review

Don't stop at asking Codex to make a change. Ask it to create tests when needed, run the relevant checks, confirm the result, and review the work before you accept it.

Codex can do this loop for you, but only if it knows what “good” looks like. That guidance can come from either the prompt or `AGENTS.md`.

That can include:

- Writing or updating tests for the change
- Running the right test suites
- Checking lint, formatting, or type checks
- Confirming the final behavior matches the request
- Reviewing the diff for bugs, regressions, or risky patterns

Toggle the diff panel in the ChatGPT desktop app to directly [review
changes](https://learn.chatgpt.com/docs/code-review?surface=app) locally. Click on a specific row to
provide feedback that gets fed as context to the next Codex turn.

A useful option here is the slash command `/review`, which gives you a few ways to review code:

- Review against a base branch for PR-style review
- Review uncommitted changes
- Review a commit
- Use custom review instructions

If you and your team have a `code_review.md` file and reference it from `AGENTS.md`, Codex can follow that guidance during review as well. This is a strong pattern for teams that want review behavior to stay consistent across repositories and contributors.

Codex shouldn't just generate code. With the right instructions, it can also help **test it, check it, and review it**.

If you use GitHub Cloud, you can set up Codex to run [code reviews for your PRs](third-party/github.md). At OpenAI, Codex reviews 100% of PRs. You can enable automatic reviews or have Codex reactively review when you @Codex.

<a name="section-245"></a>

#### Use MCPs for external context

Use MCPs when the context Codex needs lives outside the repo. It lets Codex connect to the tools and systems you already use, so you don't have to keep copying and pasting live information into prompts.

[Model Context Protocol](extend/mcp.md), or MCP, is an open standard for connecting Codex to external tools and systems.

Use MCP when:

- The needed context lives outside the repo
- The data changes frequently
- You want Codex to use a tool rather than rely on pasted instructions
- You need a repeatable integration across users or projects

Codex supports both STDIO and Streamable HTTP servers with OAuth.

In the ChatGPT desktop app, go to **Settings > MCP servers** to see custom and recommended servers. Often, Codex can help you install the needed servers. All you need to do is ask. You can also use the `codex mcp add` command in the CLI to add your custom servers with a name, URL, and other details.

Add tools only when they unlock a real workflow. Do not start by wiring in
every tool you use. Start with one or two tools that clearly remove a manual
loop you already do often, then expand from there.

<a name="section-246"></a>

#### Turn repeatable work into skills

Once a workflow becomes repeatable, stop relying on long prompts or repeated back-and-forth. Use a [skill](build-skills.md) to package the instructions in a `SKILL.md` file, context, and supporting logic Codex should apply consistently. Skills work across the CLI, IDE extension, and ChatGPT desktop app.

Keep each skill scoped to one job. Start with 2 to 3 concrete use cases, define clear inputs and outputs, and write the description so it says what the skill does and when to use it. Include the kinds of trigger phrases a user would actually say.

Don't try to cover every edge case up front. Start with one representative task, get it working well, then turn that workflow into a skill and improve from there. Include scripts or extra assets only when they improve reliability.

A good rule of thumb: if you keep reusing the same prompt or correcting the same workflow, it should probably become a skill.

Skills are especially useful for recurring jobs like:

- Log triage
- Release note drafting
- PR review against a checklist
- Migration planning
- Telemetry or incident summaries
- Standard debugging flows

The `$skill-creator` skill is the best place to start to scaffold the first version of a skill. Keep the first version local while you iterate. When it's ready to share broadly, package it as a [plugin](https://developers.openai.com/plugins/build/plugins). One of the most important parts of a skill is the description. It should say what the skill does and when to use it.

Personal skills are stored in `$HOME/.agents/skills`, and shared team skills
can be checked into `.agents/skills` inside a repository. This is especially
helpful for onboarding new teammates.

<a name="section-247"></a>

#### Use scheduled tasks for repeated work

Once a workflow is stable, you can schedule Codex to run it in the background for you. In the ChatGPT desktop app, [scheduled tasks](automations.md) let you choose the project, prompt, cadence, and execution environment for recurring work.

Create a scheduled task from the **Scheduled** page. Choose the project, prompt,
cadence, and whether the task runs in a dedicated Git worktree or in your local
environment. The prompt can invoke skills. Learn more about
[Git worktrees](environments/git-worktrees.md).

Good candidates include:

- Summarizing recent commits
- Scanning for likely bugs
- Drafting release notes
- Checking CI failures
- Producing standup summaries
- Running repeatable analysis workflows on a schedule

A useful rule is that skills define the method and scheduled tasks define the schedule. If a workflow still needs a lot of steering, turn it into a skill first. Once it's predictable, scheduling it can save time.

Use scheduled tasks for reflection and maintenance, not just execution. Review
recent chats, summarize repeated friction, and improve prompts, instructions,
or workflow setup over time.

<a name="section-248"></a>

#### Organize long-running chats

Chats accumulate context, decisions, and actions over time, so managing them well has a big impact on quality.

The ChatGPT desktop app lets you pin chats and create worktrees. If you use the
CLI, these [slash commands](developer-commands--cli.md) are especially useful:

- `/experimental` to toggle experimental features and add to your `config.toml`
- `/resume` to resume a saved chat
- `/fork` to create a new chat while preserving the original transcript
- `/compact` when the chat is getting long and you want a summarized version of earlier context. Codex also compacts chats automatically
- `/subagents` to switch between the current chat’s subagent threads
- `/theme` to choose a syntax highlighting theme
- `/apps` to use ChatGPT apps directly in Codex
- `/status` to inspect the current session state

Keep one chat per coherent unit of work. If the work is still part of the same
problem, staying in the same chat is often better because it preserves the
reasoning trail. Fork only when the work truly branches.

Use Codex’s [subagent](agent-configuration/subagents.md) workflows to
offload bounded work from the main thread. Keep the main agent focused on the
core problem, and use subagents for tasks like exploration, tests, or triage.

<a name="section-249"></a>

#### Common mistakes

A few common mistakes to avoid when first using Codex:

- Overloading the prompt with durable rules instead of moving them into `AGENTS.md` or a skill
- Not letting the agent see its work by not giving details on how to best run build and test commands
- Skipping planning on multi-step and complex tasks
- Giving Codex full permission to your computer before you understand the workflow
- Running live tasks on the same files without using Git worktrees
- Scheduling a recurring task before it's reliable manually
- Treating Codex like something you have to watch step by step instead of using it in parallel with your own work
- Using one chat for an entire project instead of one chat per coherent outcome. This leads to bloated context and worse results over time

<a name="section-250"></a>

### Fast and Ultrafast modes

Source: [Fast and Ultrafast modes](agent-configuration/speed.md)

In ChatGPT and Codex, **Fast** and **Ultrafast** generate tokens faster
than **Standard** on the same model. Both can use more of your plan's
allowance or credits.

<a name="section-251"></a>

#### Choose a speed in the composer

To use Fast or Ultrafast with Sol in ChatGPT, select the model name above
the slider, open **Older Models**, and choose **GPT-6.2 Sol Work**. The
default **GPT-6.2 Sol** in ChatGPT uses Standard speed. If your workspace
only gives you **Work Local** access, the Sol settings on the slider already
use GPT-6.2 Sol Work.

In ChatGPT on the web or in the Codex desktop app, open the model or effort
picker in the composer. The speeds you see depend on your plan and permissions.

- If **Ultrafast** is available to you, select the lightning bolt to open the
  speed menu, then choose a speed.
- If your only options are **Standard** and **Fast**, selecting the lightning
  bolt switches between them immediately.

In the advanced picker, select **Speed**. In ChatGPT on mobile, open the
model picker and use the speed setting.

Try switching speeds in the desktop picker below.

<a name="section-252"></a>

## Fast mode

Fast mode is available with GPT-6.3 Astra, GPT-6.2 Sol in Codex, and
GPT-6.2 Sol Work in ChatGPT. For the full list of supported models and their
usage rates, see
[Fast pricing](pricing.md#speed-multipliers).

With ChatGPT sign-in, you can also use Fast in the Codex CLI and IDE extension.

<a name="section-253"></a>

#### Ultrafast mode

On GPT-6.2 Astra and supported versions of GPT-6.2 Sol, Ultrafast generates
tokens at up to 4.5 times the speed of Standard on the same model. For Sol,
use **GPT-6.2 Sol Work** in ChatGPT or **GPT-6.2 Sol** in Codex. Choose Ultrafast in the
[composer](codex-manual.md#section-251) in ChatGPT or the Codex app,
or use the [Codex CLI](codex-manual.md#section-255).

- **Pro.** On Pro $200, Ultrafast is available only with GPT-6.2 Sol in Codex.
  On Pro $500, both models are available. Ultrafast uses your included
  allowance first, then any available credits.
  [Compare ChatGPT Pro tiers](https://help.openai.com/en/articles/9793128-about-chatgpt-pro-tiers).
- **Enterprise and Edu.** Both models support Ultrafast in eligible workspaces.
  If you don't see it, ask your workspace owner to check
  [model access and Ultrafast permissions](codex-manual.md#section-254).

Usage depends on your plan and the speed you select. See
[Ultrafast pricing](pricing.md#speed-multipliers)
for included usage, purchased credits, and eligible pay-as-you-go rates.

GPT-6 Astra and GPT-6.1 Sol also support Ultrafast on Pro $500 and eligible
Enterprise and Edu plans. In Codex, GPT-6 Astra generates tokens at up to
eight times its Standard speed with Ultrafast.

<a name="section-254"></a>

#### Ultrafast plan and workspace requirements

Enterprise workspaces need a credit-based or USD usage-based agreement. Edu
workspaces need a credit-based plan.

Workspace owners must enable [the GPT-6.2 models they want members to use](enterprise/workspace-model-availability.md#gpt-62-astra-and-gpt-62-sol-in-enterprise-and-edu).
Ultrafast is a separate permission and is off by default. Owners can enable it
for selected users or the whole workspace in
[workspace permissions](enterprise/roles-and-workspace-permissions.md).
[Per-user spend controls](enterprise/usage-limits.md) apply.

For GPT-6.2 Astra, GPT-6.2 Sol, and GPT-6 Astra, Ultrafast supports inference
residency only in the United States. For GPT-6.1 Sol, it also supports Europe
(EEA and Switzerland).

<a name="section-255"></a>

#### Codex CLI controls

In the CLI, type `/` to see which commands are available for your model.
Use `/fast` or `/ultrafast` to choose a speed. Repeat the active command to
return to Standard. The CLI saves your selection. To show Fast mode in the
footer, use `/statusline`.

<a name="section-256"></a>

#### API billing

When you sign in to Codex with an API key, you pay API token rates. ChatGPT credit
multipliers apply only when you sign in with ChatGPT. See
[Ultrafast mode in the API](https://developers.openai.com/api/docs/guides/ultrafast-mode) for supported
models, request configuration, and pricing.

<a name="section-257"></a>

#### Retirement and migration

[GPT-5.5 retired from Codex](models.md#gpt-55-retirement) for users signed
in with ChatGPT on October 14, 2026, at noon PDT (19:00 UTC).

<a name="section-258"></a>

### From concept art to editable SVGs and 3D scenes

Source: [From concept art to editable SVGs and 3D scenes](https://learn.chatgpt.com/guides/svg-3d-design.md)

In October 2024, Simon Willison asked 16 language models to [draw a pelican riding a bicycle](https://simonwillison.net/2024/Oct/25/pelicans-on-a-bicycle/) as an SVG. Models have come a long way since then, and with GPT-6.2 Astra you can now create beautiful vector graphics and 3D models from a simple prompt.

To take those capabilities further, Astra can ask GPT Image for a reference suited to the medium, refine it, and use it as concept art for everything from editable app icons to detailed parametric CAD. [SVG & 3D Design](https://chatgpt.com/plugins/Plugin_13c5903473e081919917a1070fad1dd1?open_in_app) is a Codex plugin that guides Astra through this workflow so you can create richer, more ambitious assets with just a few words of direction.

<a name="section-259"></a>

#### Designing app icons for light and dark mode

Designing an app icon means thinking about how it will look everywhere from a high-resolution app listing to a tiny square on a home screen. You also need to consider light and dark mode, which can require rethinking the entire color palette.

When asking Astra for a moth field guide icon, tell it how small the icon will get. That constraint carries through to the reference it asks GPT Image to make and helps it decide which wing markings are worth turning into curves. The light and dark themes can then share the same SVG and use different palettes.

<a name="section-260"></a>

#### Creating vector illustrations for the web

The tricky part of a web illustration is getting the richness of the art into a file you’d actually want to ship. When asking Astra for a tide pool in SVG, a color woodcut is a useful direction for the reference. Each area of ink has an edge Astra can draw as a path. Fine photographic texture takes many more paths to reproduce.

Explore the original SVGs [without the skill](https://cdn.openai.com/devhub/docs/codex/svg-3d-design/tide-pool-without-skill.svg) and [with the skill](https://cdn.openai.com/devhub/docs/codex/svg-3d-design/tide-pool-with-skill.svg).

<a name="section-261"></a>

#### Animating SVG curves and colors with code

One of the other benefits of SVG is that it’s all just math. You can compose shapes in layers and animate their curves and colors with code.

For a seascape that reacts to the weather, ask Astra to make wind speed a value you can set in JavaScript. That one value can change the height and speed of the waves and bend the foam along each crest. A separate daylight control lets you change the palette while the sea keeps moving.

<a name="section-262"></a>

#### Building editable 3D models

GPT-6 Astra can create detailed 3D models, particularly buildings. GPT-6.2 Astra builds on that strength. Organic shapes are harder to specify in words, which is where a visual reference becomes especially useful.

With a simple prompt like “A miniature woodland just after the rain,” Astra has a lot of details to fill in on its own. Ask GPT Image the same thing and you get a much richer picture of that little woodland. Even the moss has a pattern to it, growing thick between the wet stones and creeping into cracks in the stump. This is where a picture is worth a thousand words. It gives GPT-6.2 Astra all that detail to work from, and the model can now bring it to life in 3D.

Here’s Simon’s pelican on a bicycle again, this time in 3D, with and without the skill.

<a name="section-263"></a>

#### Art direction for game environments and effects

While you can create beautiful standalone assets with this workflow, you can also bring an entire world to life from a concept image. Here, Astra was asked to create a graphics museum on a hilltop, where visitors could explore exhibits showcasing beautiful materials and rich visual effects. GPT Image’s first concept was gorgeous, and it gave Astra a direction for everything from the layout of the gallery to the way afternoon light would fall across the polished stone floor.

A little more steering pushed the exhibits further. One idea was a miniature volcano that would erupt inside a glass case. A single image could capture the most dramatic moment, but Astra also needed to work out how to get there. GPT Image was prompted to imagine the eruption in three stages, from the first flash at the vent to the plume at its peak and finally the embers cooling in the crater.

Try [SVG & 3D Design](https://chatgpt.com/plugins/Plugin_13c5903473e081919917a1070fad1dd1?open_in_app) on a site or app you’re building. Pick an asset you’d love to give more personality, whether it’s an icon that changes with the theme or an illustration that moves as someone scrolls. Tell Codex where it will live and what it needs to do there, and give it room to explore the art direction.

<a name="section-264"></a>

### Multi-agent operations

Source: [Subagents](agent-configuration/subagents.md)

ChatGPT and Codex can run subagent workflows by spawning specialized
agents in parallel and then collecting their results in one response. This can
be particularly helpful for complex tasks that are highly parallel, such as
codebase exploration or implementing a multi-step feature plan.

In local Codex clients, you can also define custom agents with different model
configurations and instructions for different tasks.

<a name="section-265"></a>

#### Availability

ChatGPT exposes subagent workflows and activity to eligible accounts.

Current Codex releases enable subagent workflows by default. Subagent activity
appears in the ChatGPT desktop app, Codex CLI, and the IDE extension.

Because each subagent does its own model and tool work, subagent workflows
consume more tokens than comparable single-agent runs.

Ask ChatGPT to delegate independent work to subagents. The
agents run in ChatGPT's hosted environment, and the chat shows their
activity and results. At most intelligence levels, ask for delegation
explicitly. With Ultra, ChatGPT can proactively delegate work when parallel
agents would materially improve speed or quality.

Ask Codex in an app chat to delegate independent parts of the work to
subagents. Current local Codex releases delegate when you ask directly or when
applicable `AGENTS.md` or skill instructions request it. The app surfaces each
subagent thread so you can inspect its work and the summary returned to the main
chat.

Ask Codex in an interactive CLI session to use subagents. Codex can also follow
applicable `AGENTS.md` or skill instructions that request delegation. Use
`/subagents` to inspect and switch between agent threads while they run. The main
thread collects the subagent results into its final response.

Ask Codex in an IDE chat to delegate independent parts of the work to subagents.
Codex can also follow applicable `AGENTS.md` or skill instructions that request
delegation. When the background-agent UI is available, active subagents appear
above the composer. Expand the panel to see their status, stop all active
subagents, or open an individual subagent thread.

<a name="section-266"></a>

#### Why subagent workflows help

Even with large context windows, models have limits. If you flood the main chat (where you're defining requirements, constraints, and decisions) with noisy intermediate output such as exploration notes, test logs, stack traces, and command output, the session can become less reliable over time.

This is often described as:

- **Context pollution**: useful information gets buried under noisy intermediate output.
- **Context rot**: performance degrades as the chat fills up with less relevant details.

For background, see the Chroma writeup on [context rot](https://research.trychroma.com/context-rot).

Subagent workflows help by moving noisy work off the main thread:

- Keep the **main agent** focused on requirements, decisions, and final outputs.
- Run specialized **subagents** in parallel for exploration, tests, or log analysis.
- Return **summaries** from subagents instead of raw intermediate output.

They can also save time when the work can run independently in parallel, and
they make larger-shaped tasks more tractable by breaking them into bounded
pieces. For example, Codex can split analysis of a multi-million-token
document into smaller problems and return distilled takeaways to the main
thread.

As a starting point, use parallel agents for read-heavy tasks such as
exploration, tests, triage, and summarization. Be more careful with parallel
write-heavy workflows, because agents editing code at once can create
conflicts and increase coordination overhead.

<a name="section-267"></a>

#### Core terms

Codex uses a few related terms in subagent workflows:

- **Subagent workflow**: A workflow where Codex runs parallel agents and combines their results.
- **Subagent**: A delegated agent that Codex starts to handle a specific task.
- **Agent thread**: The thread where a subagent does its work. Supported clients let you open these threads to inspect progress or results.

<a name="section-268"></a>

#### Triggering subagent workflows

At most intelligence levels, ask for subagents or parallel agent work
directly. Ultra enables proactive delegation, so ChatGPT can delegate suitable
independent work without a separate request.

Ask for subagents or parallel agent work directly. Codex can also delegate when
applicable project or skill instructions request it.

In practice, manual triggering means using direct instructions such as
"spawn two agents," "delegate this work in parallel," or "use one agent per
point." Subagent workflows consume more tokens than comparable single-agent runs
because each subagent does its own model and tool work.

A good subagent prompt should explain how to divide the work, whether Codex
should wait for all agents before continuing, and what summary or output to
return.

```text
Review this branch with parallel subagents. Spawn one subagent for security risks, one for test gaps, and one for maintainability. Wait for all three, then summarize the findings by category with file references.
```

<a name="section-269"></a>

#### Choosing models and reasoning

Different agents need different model and reasoning settings.

In ChatGPT, choose a supported model and reasoning level in the message box.
Available intelligence levels can include **Light**, **Medium**, **High**,
**Extra High**, and **Max**, depending on the selected model. **Ultra** is
available only to eligible accounts and supported models. It uses maximum
reasoning and lets ChatGPT proactively delegate suitable work to subagents.

At other intelligence levels, ask for subagents explicitly when you want work
delegated in parallel.

If you don't configure a subagent model or `model_reasoning_effort`, the
subagent inherits the parent agent's model and reasoning effort. If an explicit
spawn request or an `[agents]` default selects a model without an
explicit or configured reasoning effort, the subagent uses that model's default
reasoning effort. To balance intelligence, speed, and price for each task,
request a specific model or reasoning effort in your prompt,
configure `[agents]` defaults in `config.toml`, or set `model` and
`model_reasoning_effort` directly in the custom agent file.
For example, use `gpt-6-luna` for fast scans or increase Sol’s reasoning effort for a more demanding task.

Start with Sol for everyday tasks when your [plan and
client](https://learn.chatgpt.com/docs/pricing#feature-availability) support it. Otherwise, choose a
model from your model picker. Use `gpt-6-luna` for lighter, lower-cost work.

<a name="section-270"></a>

#### Model choice

- **`gpt-6.3-astra`**: Use Astra for complex investigations that span several services.
- **`gpt-6.2-sol`**: Use Sol for everyday agents that plan, use tools, and check their work.
- **`gpt-6-luna`**: Use for fast, narrowly scoped agents handling clear, repeatable, or high-volume work.

<a name="section-271"></a>

#### Reasoning effort (`model_reasoning_effort`)

When the parent agent uses GPT-6.3 Astra or GPT-6.2 Sol, start with the same
model and reasoning effort for its subagents. Raise the effort for a subtask
that needs deeper investigation, or lower it for a quick scan. If you select
GPT-6 Luna explicitly, start with `high`.

- **`ultra`**: Use for the deepest reasoning when the selected model supports
  it.
- **`max`** and **`xhigh`**: Use for especially demanding reasoning when the
  selected model supports these levels.
- **`high`**: Use when an agent needs to trace complex logic, check assumptions, or work through edge cases (for example, reviewer or security-focused agents).
- **`medium`**: Balances speed and depth.
- **`low`**: Use when the task is straightforward and speed matters most.

Higher reasoning effort increases response time and token usage, but it can improve quality for complex work. For details, see [Models](models.md), [Config basics](config-file/config-basic.md), and [Configuration Reference](config-file/config-reference.md).

<a name="section-272"></a>

#### Orchestration and thread controls

ChatGPT or Codex handles orchestration across agents, including spawning new
subagents, routing follow-up instructions, waiting for results, and closing
agent threads.

When many agents are running, Codex waits until all requested results are
available, then returns a consolidated response.

At most intelligence levels, ChatGPT spawns agents after a direct request. With
Ultra, ChatGPT can also delegate proactively when parallel work is useful.

Current local Codex releases spawn agents after a direct request or applicable
project or skill instruction.

To see it in action, try the following prompt on your project:

```text
I would like to review the following points on the current PR (this branch vs main). Spawn one agent per point, wait for all of them, and summarize the result for each point.
1. Security issue
2. Code quality
3. Bugs
4. Race
5. Test flakiness
6. Maintainability of the code
```

<a name="section-273"></a>

#### Managing subagents

Open **Subagents** to see read-only **Active** and **Done** lists. Select a
completed subagent to inspect its details and result. The web sidebar reports
subagent activity; it doesn't provide controls to stop or steer an individual
subagent.

- Open a subagent thread from the activity shown in the main thread to inspect
  its work.
- Ask Codex directly to steer a running subagent, stop it, or close completed
  subagent threads.

- Use `/subagents` in the CLI to switch between active agent threads and inspect the ongoing thread.
- Ask Codex directly to steer a running subagent, stop it, or close completed agent threads.

- When the background-agent panel is available, expand it to inspect status,
  stop active subagents, or open a subagent thread.
- Ask Codex directly to steer a running subagent, stop it, or close completed
  subagent threads.

<a name="section-274"></a>

#### Approvals and sandbox controls

Subagents inherit your current sandbox policy.

For cloud tasks, ChatGPT runs subagents in its hosted environment and doesn't expose a
local Codex sandbox or approval-mode control. Subagents use the tools available
to the parent chat. Website and connector permissions remain
tool-specific.

Subagents inherit the permission mode selected beneath the composer. Choose the
permission mode for the parent turn before you ask Codex to delegate work.

In interactive CLI sessions, approval requests can surface from inactive agent
threads even while you are looking at the main thread. The approval overlay
shows the source thread label, and you can press `o` to open that thread before
you approve, reject, or answer the request.

In non-interactive flows, or whenever a run can't surface a fresh approval, an
action that needs new approval fails and Codex surfaces the error back to the
parent workflow.

Subagents inherit the parent turn's current sandbox and approval settings,
including changes made with `/permissions` or `--yolo`. A custom agent file
can't replace those settings.

Subagents inherit the permission mode selected beneath the composer. Choose
the permission mode for the parent turn before you ask Codex to delegate work.

Set sandbox and approval controls on the parent session. Custom agent
instructions can ask an agent to avoid edits, but they don't create a separate
read-only sandbox.

<a name="section-275"></a>

#### Custom agents

Codex ships with built-in agents:

- `default`: general-purpose fallback agent.
- `worker`: execution-focused agent for implementation and fixes.
- `explorer`: read-heavy codebase exploration agent.

To define your own custom agents, add standalone TOML files under
`~/.codex/agents/` for personal agents or `.codex/agents/` for project-scoped
agents.

Each file defines one custom agent. Custom agents can change model settings and
instructions or disable supported capabilities. They inherit the parent's
permissions, provider, and MCP servers; a custom agent file can't override those
settings.

Every standalone custom agent file must define:

- `name`
- `description`
- `developer_instructions`

If a custom agent file sets `model` or `model_reasoning_effort`, the value in
the file takes precedence. Before applying the file, Codex resolves each setting
from an explicit spawn value, then the corresponding `[agents]` default, then
the parent's value. If an explicit spawn request or an `[agents]` default
selects a model and neither supplies a reasoning effort, Codex uses
that model's default effort. A custom agent file that sets only `model`
preserves this previously resolved effort. Set `model_reasoning_effort` in the
file too if the selected model doesn't support that effort or you want a
different one. Skills inherit from the parent, and a custom agent can disable
individual skills with `skills.config`.

<a name="section-276"></a>

#### Global settings

Global subagent settings still live under `[agents]` in your [configuration](config-file/config-basic.md#configuration-precedence).

| Field                                       | Type    | Required | Purpose                                                             |
| ------------------------------------------- | ------- | :------: | ------------------------------------------------------------------- |
| `agents.enabled`                            | boolean |    No    | Enable or disable multi-agent tools.                                |
| `agents.max_concurrent_threads_per_session` | number  |    No    | Cap concurrently open spawned-agent threads, excluding the primary. |
| `agents.default_subagent_model`             | string  |    No    | Set the default model for spawned agents.                           |
| `agents.default_subagent_reasoning_effort`  | string  |    No    | Set the default reasoning effort for spawned agents.                |
| `agents.interrupt_message`                  | boolean |    No    | Record a model-visible message when an agent turn is interrupted.   |

**Notes:**

- `agents.enabled` defaults to `true`. Set it to `false` to disable multi-agent tools.
- When you leave `agents.max_concurrent_threads_per_session` unset, Codex chooses the default. Existing configurations can keep using `agents.max_threads` as a legacy alias.
- Explicit spawn values override `agents.default_subagent_model` and `agents.default_subagent_reasoning_effort`.
- `agents.interrupt_message` defaults to `true`. Set it to `false` to omit the model-visible interruption message from the agent's context.
- If a custom agent name matches a built-in agent such as `explorer`, your custom agent takes precedence.

<a name="section-277"></a>

#### Custom agent file schema

| Field                    | Type   | Required | Purpose                                                         |
| ------------------------ | ------ | :------: | --------------------------------------------------------------- |
| `name`                   | string |   Yes    | Agent name Codex uses when spawning or referring to this agent. |
| `description`            | string |   Yes    | Human-facing guidance for when Codex should use this agent.     |
| `developer_instructions` | string |   Yes    | Core instructions that define the agent's behavior.             |

Use `model`, `model_reasoning_effort`, `model_reasoning_summary`, and
`model_verbosity` to customize model behavior.
See the [configuration reference](config-file/config-reference.md) for their
accepted values.

To reduce a custom agent's capabilities, set supported feature keys to `false`:
`features.shell_tool`, `features.apps`, `features.plugins`,
`features.memories`, or `features.request_permissions_tool`. Disable individual
skills with `skills.config` or bundled skills with
`skills.bundled.enabled = false`. Set `skills.include_instructions = false` to
omit the automatic skills instructions block. Managed requirements still apply.

Other session settings, including `sandbox_mode`, `approval_policy`,
`model_provider`, and `mcp_servers`, don't override the parent configuration
when placed in a custom agent file. The service tier also follows the root
session's preference. Configure MCP servers in the parent session so the agent
can use them.

Codex identifies the custom agent by its `name` field. Matching the filename to
the agent name is the simplest convention, but the `name` field is the source
of truth.

<a name="section-278"></a>

#### Example custom agents

The best custom agents are narrow and opinionated. Give each one clear job, a
tool surface that matches that job, and instructions that keep it from
drifting into adjacent work.

The reviewer and browser debugger examples use Sol in the app or CLI. For a
custom agent you also run in the IDE extension, choose a `model` available in
each client.

<a name="section-279"></a>

#### Example 1: PR review

This pattern splits review across three focused custom agents:

- `pr_explorer` maps the codebase and gathers evidence.
- `reviewer` looks for correctness, security, and test risks.
- `docs_researcher` checks framework or API documentation through a dedicated MCP server.

Project config (`.codex/config.toml`):

```toml
[agents]
max_concurrent_threads_per_session = 8

[mcp_servers.openaiDeveloperDocs]
url = "https://developers.openai.com/mcp"
```

`.codex/agents/pr-explorer.toml`:

```toml
name = "pr_explorer"
description = "Read-only codebase explorer for gathering evidence before changes are proposed."
model = "gpt-6-luna"
model_reasoning_effort = "high"
developer_instructions = """
Stay in exploration mode.
Do not edit files.
Trace the real execution path, cite files and symbols, and avoid proposing fixes unless the parent agent asks for them.
Prefer fast search and targeted file reads over broad scans.
"""
```

`.codex/agents/reviewer.toml`:

```toml
name = "reviewer"
description = "PR reviewer focused on correctness, security, and missing tests."
model = "gpt-6.2-sol"
model_reasoning_effort = "medium"
developer_instructions = """
Review code like an owner.
Do not edit files.
Prioritize correctness, security, behavior regressions, and missing test coverage.
Lead with concrete findings, include reproduction steps when possible, and avoid style-only comments unless they hide a real bug.
"""
```

`.codex/agents/docs-researcher.toml`:

```toml
name = "docs_researcher"
description = "Documentation specialist that uses the docs MCP server to verify APIs and framework behavior."
model = "gpt-6-luna"
model_reasoning_effort = "high"
developer_instructions = """
Use the docs MCP server to confirm APIs, options, and version-specific behavior.
Return concise answers with links or exact references when available.
Do not make code changes.
"""

```

This setup works well for prompts like:

```text
Review this branch against main. Have pr_explorer map the affected code paths, reviewer find real risks, and docs_researcher verify the framework APIs that the patch relies on.
```

<a name="section-280"></a>

#### Example 2: Frontend integration debugging

This pattern is useful for UI regressions, flaky browser flows, or integration bugs that cross application code and the running product.

Project config (`.codex/config.toml`):

```toml
[agents]
max_concurrent_threads_per_session = 6

[mcp_servers.chrome_devtools]
url = "http://localhost:3000/mcp"
startup_timeout_sec = 20
```

`.codex/agents/code-mapper.toml`:

```toml
name = "code_mapper"
description = "Read-only codebase explorer for locating the relevant frontend and backend code paths."
model = "gpt-6-luna"
model_reasoning_effort = "high"
developer_instructions = """
Map the code that owns the failing UI flow.
Do not edit files.
Identify entry points, state transitions, and likely files before the worker starts editing.
"""
```

`.codex/agents/browser-debugger.toml`:

```toml
name = "browser_debugger"
description = "UI debugger that uses browser tooling to reproduce issues and capture evidence."
model = "gpt-6.2-sol"
model_reasoning_effort = "medium"
developer_instructions = """
Reproduce the issue in the browser, capture exact steps, and report what the UI actually does.
Use browser tooling for screenshots, console output, and network evidence.
Do not edit application code.
"""
```

`.codex/agents/ui-fixer.toml`:

```toml
name = "ui_fixer"
description = "Implementation-focused agent for small, targeted fixes after the issue is understood."
model = "gpt-6-luna"
model_reasoning_effort = "high"
developer_instructions = """
Own the fix once the issue is reproduced.
Make the smallest defensible change, keep unrelated files untouched, and validate only the behavior you changed.
"""

[[skills.config]]
path = "/Users/me/.agents/skills/docs-editor/SKILL.md"
enabled = false
```

This setup works well for prompts like:

```text
Investigate why the settings modal fails to save. Have browser_debugger reproduce it, code_mapper trace the responsible code path, and ui_fixer implement the smallest fix once the failure mode is clear.
```

<a name="section-281"></a>

### Projects and chats

Source: [Projects and chats](projects.md)

Use a project to organize related chats and give ChatGPT the context it needs.
The **Projects** view in the ChatGPT desktop app includes ChatGPT projects and
local projects that connect to folders on your computer.

<a name="section-282"></a>

#### Choose a project or start without one

Create a project when work will continue over time, produce more than one
output, or depend on the same files and sources. Start a chat without a project
when the work is self-contained and doesn't need shared project context.

Use a project to keep related chats, files, instructions, and sources together.

<a name="section-283"></a>

#### Choose a project or chat without one

Create a project when work will continue over time, produce more than one
output, or depend on the same files and sources. Start a chat without a project
when the work is self-contained and doesn't need shared project context.

Each project has a **Chats** section that lists project chats and a **Sources**
section for uploaded files and connected context. Project instructions apply
across its chats. A ChatGPT project doesn't provide direct access to a folder on
your computer, so upload or connect the sources you want ChatGPT to use.

With either option, start a new chat from the project to use its shared files and
instructions, then return to it under **Chats**.

Codex CLI treats the directory where you start it as the project for the chat.
Run `codex` from the directory you want Codex to work in, or pass
`--cd ` (`-C`) to set it explicitly. The CLI doesn't expose the
ChatGPT Projects view.

The IDE extension treats the folder or workspace open in your IDE as the local
project. In a multi-root workspace, select the workspace root for the chat. The
extension doesn't expose the ChatGPT Projects view from the web or desktop app.

<a name="section-284"></a>

#### Work in a project

The **Projects** view brings ChatGPT projects and local projects into one place.
ChatGPT projects carry project files and context across related chats. A local
project gives chats access to one or more folders on your computer, such as a
collection of source files or a codebase.

Start a separate chat for each distinct outcome so its messages and results stay
focused while the project keeps related work organized.

#### Work in a project

A ChatGPT project gives its chats access to the same uploaded files, project
instructions, and connected sources. Find your conversations in the project's
**Chats** section. Start a separate chat for each distinct outcome so its
messages and results stay focused while the project preserves shared context.

<a name="section-285"></a>

#### Work in a project directory

Start Codex from the directory that should provide the chat's file context. Use
`/new` to start a separate chat for each distinct outcome. Use `/resume` while
Codex is open, or run `codex resume`, to continue a saved chat.

The chat keeps its transcript and recorded working directory, while Codex reads
files from the current working tree. Keep durable project guidance in
`AGENTS.md` or checked-in documentation so it is available to future chats.

<a name="section-286"></a>

#### Work in a workspace

Open the folder or workspace that should provide the chat's file context. Start
a new chat for each distinct outcome, then select it from **Recent chats** to
continue it. Chats in the same project can work with the same files, while each
chat keeps its own transcript.

The current selection and open files provide context for the current turn. Keep
durable project guidance in `AGENTS.md` or checked-in documentation so it is
available to future chats.

<a name="section-287"></a>

#### Organize projects and chats

Keep active work visible and move finished work out of the way:

- **Pin a project** to keep it near the top of the sidebar. You can also pin it
  from the Projects view.
- **Pin a chat** when you return to it often, even if newer chats appear in the
  project.
- **Rename a chat** with a short title that describes its outcome, such as “Q3
  launch brief” or “Checkout accessibility review.”
- **Search projects** from the Projects view. Open **Search chats** from the
  sidebar to find a past chat when you remember a phrase or branch name but not
  the title. Search chats doesn't have a default shortcut, but you can assign
  one under **Settings > Keyboard Shortcuts**.
- **Archive a chat** when you finish the work. From a project's menu, select
  **Archive chats** to archive its chats together.

Pinning doesn't add context or change what ChatGPT can access. It only changes
where the project or chat appears in the sidebar.

Restore archived chats from **Settings > Archived chats**.

#### Organize projects and chats

Keep active work visible and move finished work out of the way:

- **Pin a project** to keep it near the top of the sidebar. You can also pin it
  from the Projects view.
- **Pin a chat** when you return to it often, even if newer chats appear in the
  project.
- **Rename a chat** with a short title that describes its outcome, such as “Q3
  launch brief” or “Checkout accessibility review.”
- **Search projects** from the Projects view. Search past chats with
  Cmd/Ctrl+K when you remember a phrase or
  branch name but not the title.
- **Archive a chat** when you finish the work.

Pinning doesn't add context or change what ChatGPT can access. It only changes
where the project or chat appears in the sidebar.

Restore archived chats from **Settings > Data Controls > Archived chats**.

<a name="section-288"></a>

#### Use locked chats

Locked chats keep conversations out of your normal history and search. You can return to them
with your account PIN when you're ready.

For example, you might lock a chat to:

- Think through a career change before you're ready to discuss it.
- Prepare for a difficult conversation.
- Plan a surprise gift or celebration.

You can lock eligible cloud chats in ChatGPT. Local ChatGPT tasks and Codex
conversations aren't supported.

1. Open the chat's more menu (…), select **Lock chat**, confirm, and create or enter
   your account PIN.
2. Go to **Projects > Locked chats** and enter your PIN for temporary
   access.
3. Select **Lock now** when finished. Check other devices before screen sharing;
   titles or content can remain visible until you refresh ChatGPT on those devices.

Locking a project chat removes it from the project, so the chat no longer has
access to project instructions, files, or memory. **Unlock chat** restores normal
history.

If you forget your PIN, resetting it permanently deletes locked chats and content
protected only by that PIN.

See [Using locked chats](https://help.openai.com/en/articles/20001411-using-locked-chats-in-chatgpt)
for availability, sharing, files, memory, and PIN settings.

<a name="section-289"></a>

#### Use local projects for folders and codebases

To use an approved project folder while you [continue a chat across devices](use-chatgpt-for-work.md#continue-work-across-devices),
start a new cloud task after your workspace enables local computer access.
Keep the computer that holds the folder online and connected.

Conversation sync and project-file access are separate:

- Syncing a conversation doesn't upload the entire local folder or make it available to another computer.
- When you continue a task, review the sources and tools it can access.
- ChatGPT conversation history remains separate from Codex history.

Add a local project when ChatGPT needs to read or change files on your computer.
Projects don’t need a folder, but you can attach folders as needed.

To add or change folders, open the project's menu and select **Edit project**.
Select **Add folder** to attach multiple folders. ChatGPT can read and change files
in every attached folder. To change the default working directory, point to a
folder and select **Make primary**.

New chats start in the primary folder. Codex also uses that folder as the
default for Git operations and automatic discovery of `AGENTS.md`, skills, and
`config.toml`. Secondary folders remain available for file search, reading, and
editing, but Codex doesn't automatically discover those project files from
secondary folders.

Use multiple folders when related work lives in different places, like an app and
its documentation or a website and its backend. Create separate projects for
unrelated work or when each chat should access only one part of a repository.
This keeps the working context focused. Remote projects currently support one
folder.

Use [local environments](environments/local-environment.md) to define setup
actions and common commands for a project. The [review
pane](https://learn.chatgpt.com/docs/code-review?surface=app) can show changes across repositories
attached to the same project. Pull request and
[worktree](environments/git-worktrees.md) actions target the primary
repository. When you start a chat in a worktree, the other folders remain
attached.

Projects and worktrees organize work, but the [sandbox](sandboxing.md)
enforces what local commands can read, change, or access over the network.

<a name="section-290"></a>

#### Start a chat without a project

In Codex, select **New chat** beside **Recents** to start without a project.
Use this for self-contained work that doesn't need shared project files,
instructions, or folder access. Create a project first when several chats will
depend on the same context.

#### Start a chat without a project

Start a chat from ChatGPT Home when the chat doesn't need shared project
files, instructions, or sources.

If the work grows, move it into a project and use clear chat names for each
outcome. A project can hold parallel chats for research, drafting, review, and
follow-up without mixing every message into one context.

<a name="section-291"></a>

#### Ask a quick question in ChatGPT

Select **ChatGPT** in the desktop app, then select **New chat**. Use
**Instant** in the message box for a quick answer. To return to your coding
projects, select **Codex**.

<a name="section-292"></a>

#### Bring in other tools and context

- Attach files or [image inputs](image-inputs.md) directly to a chat
  when they apply only to that request.
- Install [plugins](plugins.md) to bring in context and actions from other
  services.
- Configure [MCP](extend/mcp.md) servers when your organization or developer setup
  exposes tools through Model Context Protocol.
- Use [memories](customization/memories.md), where available, to carry useful context from
  past work into future chats.

- Pass [image inputs](image-inputs.md) to a chat when visual context applies
  only to that request.
- Install [plugins](plugins.md) to bring in context and actions from other
  services.
- Configure [MCP](extend/mcp.md) servers when your organization or developer setup
  exposes tools through Model Context Protocol.
- Use [memories](customization/memories.md), where available, to carry useful context from
  past work into future chats.

- Reference open files or select code in the editor to add context for the
  current turn.
- Configure [MCP](extend/mcp.md) servers when your organization or developer setup
  exposes tools through Model Context Protocol.
- Use [memories](customization/memories.md) from the connected Codex host, where
  available, to carry useful context into future chats.

- Add files and connected sources to the project's **Sources** section when they
  should be available across its chats.
- Attach files or [image inputs](image-inputs.md) directly to a chat when
  they apply only to that chat.
- Install [plugins](plugins.md) to bring in context and
  actions from other services.
- Use [memories](customization/memories.md), where available, to carry useful context from
  past work into future chats.

#### Next steps

- [Learn how to write and refine prompts](prompting.md)
- [Learn how to use ChatGPT](get-started-with-chatgpt.md)
- [Continue long-running work](long-running-work.md)

<a name="section-293"></a>

### Prompting GPT-6.2 in Codex

Source: [Prompting GPT-6.2 in Codex](https://learn.chatgpt.com/guides/prompting-gpt-6-2-astra.md)

Compared with GPT-6 Astra, GPT-6.2 Astra often gives you a first pass that’s closer to something you’d be happy to use. Its code is easier to read and review, and its writing gets to the point sooner. Its visual work is richer, too. On a slide, the layout draws your eye to the comparison that matters. In a 3D scene, details like texture and lighting give the work more character.

These prompting techniques apply across the GPT-6.2 model family, including GPT-6.2 Astra and GPT-6.2 Sol. Describe what you need the way you’d ask a colleague who knows the project, then tell Codex **what you’ll look for when you review the work**. If an icon needs to be recognizable in a 24-pixel toolbar, say so. Codex can pick up the style from the existing icons and work out how much detail will still read at that size.

<a name="section-294"></a>

#### Match reasoning effort to the task

Higher reasoning effort can help the model stick with a long-running task through the final checks, even when the answer you need is only a few lines. Tell it what counts as finished and where you want it to be exhaustive. If the team needs a recommendation, that might mean following a promising lead far enough to test it against competing explanations.

Choose [reasoning effort](models.md#app-pick-a-reasoning-effort) based on the depth of the investigation. A quick survey can use **Medium**. Tracing even one suspected cause across several systems can warrant **High**. Consider **Extra High** when several causes may interact and the investigation needs to account for each one.

<a name="section-295"></a>

#### Use subagents for parallel work

When a task has several parts that can move ahead independently, tell Codex to [**use subagents as needed**](agent-configuration/subagents.md#triggering-subagent-workflows). That gives Codex permission to decide when parallel work will help and how to divide the task.

If the same kind of work comes up regularly, put that instruction in the relevant [skill](build-skills.md) or `AGENTS.md` and say when it applies. For a research skill, for example, it might apply to requests with several independent questions.

With [**Ultra**](models.md#app-know-when-to-use-max-or-ultra), Codex decides on its own when to bring in subagents. Save it for especially ambitious work that splits cleanly, such as an open-ended research project with several questions that each warrant a deep investigation. Each agent can keep its own working context as it follows one of those questions.

<a name="section-296"></a>

#### Give Codex a visual reference and room to iterate

When you have a particular look in mind, a reference image can show how the shapes fit together, which colors stand out, and where the eye should go first. Share one from your design software or ask Codex to create one with [GPT Image](image-generation.md#generate-or-edit-an-image). Once the reference captures the look you want, ask it to build the asset, render it, and refine it against the reference.

Have Codex review the result **at the size people will actually see it**. Details that look good in a large render can disappear in the finished product. If the result is interactive, ask it to try the actions it’s meant to support.

The [SVG &amp; 3D Design plugin](https://chatgpt.com/plugins/Plugin_13c5903473e081919917a1070fad1dd1) includes a skill that guides Codex through this process for editable illustrations and 3D models.

<a name="section-297"></a>

#### Keep your `AGENTS.md` lean

Use [`AGENTS.md`](agent-configuration/agents-md.md) for project requirements and conventions that Codex can’t infer from the code, tests, or docs. Include a workflow when the project depends on it. Leave routine decisions about how to do the work to Codex.

Each task in [Codex Cloud](environments/cloud-environments.md#start-a-task-in-codex-cloud) has a virtual machine to itself. If you keep using your computer while Codex works, use your personal `~/.codex/AGENTS.md` to steer it toward tools that let you carry on with your work. For a quick email lookup, for example, encourage Codex to use an available mail connector so your active app keeps focus.

When several agents share the machine, ask each to consider how many builds or tests it needs to run at once and to leave CPU and memory available for other work where possible. Give a demanding job room to use the full machine when it needs it. When wrapping up, have each agent stop the background jobs it started and remove the temporary files it created once they’re no longer needed.

<a name="section-298"></a>

### Connect computers and apps to your dot

Source: [Connect computers and apps to your dot](dots/computers-and-apps.md)

Your dot lives in the cloud and has its own computer and browser. It stays
available when your computer is off. Connecting your own computer and apps
gives it access to more of your work. These connections are separate from
the [channels you use to message your dot](dots/channels.md). You can send
a request from your phone while your dot works in the cloud or coordinates
work on a connected computer.

<a name="section-299"></a>

#### Use the cloud computer

Open your dot's profile and look under **Computers** to inspect its cloud
computer. You can also select **Open computer** when your dot offers a browser
handoff.

Opening the computer doesn't give you control. Select **Take over** to use its
mouse and keyboard, then **Return control** when your dot can continue.

Use the cloud computer for research, documents, data analysis, or software
work. Cloud work can continue while your devices are off, and the computer can
keep its state between periods of use. It has its own files, software, and
browser sessions. Signing in to a website on your computer doesn't sign your
dot in to that website.

<a name="section-300"></a>

#### Annotate a browser page or file

Browser and file annotations are rolling out in the ChatGPT desktop app for Pro, Business Premium, and Enterprise. Use an annotation to show your dot which part of a page or file you want it to work on.

For a browser page, use the annotation tool in the in-app browser toolbar. Select the part of the page you want to discuss, add a comment, and send it to your dot.

For a file, open a PDF, document, presentation, or spreadsheet in your own dot. Select the part you want to discuss, add a comment, and select **Send** in the file viewer.

<a name="section-301"></a>

#### Cloud threads

Your dot can start separate threads for cloud work. These appear in your desktop, web, and mobile apps, where you can review results and give further instructions while your dot continues coordinating. For coding work, it can use a Codex cloud environment you’ve set up with the repository and configuration it needs.

Your dot can work on several things in parallel, and you can keep talking to it while those threads run. See [Tasks and memory](dots/tasks-and-memory.md#assigned-work).

<a name="section-302"></a>

#### Sign in to a website

You can [sign in with 1Password](browser.md#web-sign-in-with-1password) in your dot’s cloud browser.

When a website needs a login, your dot can send you a request with a private form. Enter your
credentials there and complete any verification the website requires, such as
a verification code. The form sends this information to the remote browser
outside your conversation.

You can also choose to sign in on the website instead. This opens your dot's
browser in takeover mode so you can complete the steps yourself. Return control
when you're ready for your dot to continue.

<a name="section-303"></a>

#### Staying signed in

A website session can remain available for later work until you sign out or
the website expires it. Your dot's cloud browser has its own sessions; it doesn't
inherit logins from your personal browser. Some websites block cloud browsers
or require further verification.

<a name="section-304"></a>

#### Saving and reusing a login

When offered, **Save to Passwords** lets you save a login for future
sign-ins. Saving is optional. If a matching saved login is available for a new
sign-in request, you can confirm that you want to use it or enter another account.

A saved login and an active website session are different. Your dot can continue
using a valid session without signing in again. Reusing a saved login to sign in
requires your confirmation.

<a name="section-305"></a>

#### Connect your computers

Connect your computer once to make its local files, code, and apps available
for your dot’s work:

1. Open your dot's profile in the ChatGPT app on that computer.
2. Under **Computers**, find the computer you’re using and select **Allow**.
3. Review the confirmation and select **Allow access** to connect it.

To connect another computer, repeat these steps in the ChatGPT app on that computer. Ask your dot to start a separate thread on each computer for independent tasks. Each thread uses one computer at a time.

Your dot’s cloud computer stays connected. Access to your computer applies
wherever you message the same dot, including from your phone.

Your dot can create local ChatGPT or Codex tasks and continue existing local Codex
tasks. A task can be managed
in the cloud while using files and tools on your connected computer. Open the
task to inspect where the work is happening or give instructions directly. See
[Tasks and memory](dots/tasks-and-memory.md#assigned-work) for task types
and connection requirements.

If a website blocks the cloud browser, ask your dot to try your connected
computer. This may create a separate local task. It doesn't transfer the cloud
browser's session or guarantee that a particular local browser is supported.

The connection persists between tasks. Keep your computer online and the
ChatGPT app open while your dot uses it.
An **Offline** status means the computer is unavailable; it doesn't revoke
the connection. Select **Revoke access** to remove access. Your dot's
local-computer permission is separate from connecting a computer to Codex or
enabling Work Sync. Neither connection alone gives your dot access.

<a name="section-306"></a>

#### Connect apps

Your dot can use supported [plugins](plugins.md) installed and enabled for your account. Access depends on the plugin’s connected account, permissions, and the environment where the work runs. Local skills require a connected computer.

For example, connect Gmail to find relevant email, Google Drive to read and update documents, or GitHub to investigate an issue and prepare a pull request. Install and connect each plugin you want your dot to use. On iOS, supported Gmail message links from your dot open the referenced email in the Gmail app when available, or in your browser.

Review
the connected account and its allowed actions. Your existing ChatGPT app
permissions apply to your dot. For example, you can allow it to read email
without allowing it to send email. If a connection expires, open the request
to reconnect it before continuing.

Adding a contact method doesn't grant access to your apps or computer. For
example, messaging your dot in Slack doesn't connect your inbox.

<a name="section-307"></a>

#### Use Contacts, Reminders, Apple Home, and Alarms on iPhone

With ChatGPT Plus or Pro, you can ask your dot to look up a contact and remind you to call them tomorrow.

1. On your iPhone, open your dot’s profile in ChatGPT and go to **Customize** > **Plugins**.
2. On the main **Plugins** screen, search for a name below, such as **Apple Contacts**.
3. Open the plugin and select **Install plugin** if prompted.

Go back to your chat on the same iPhone and try a request below. If asked, choose what to allow.

| Search for          | Try asking your dot                                          |
| ------------------- | ------------------------------------------------------------ |
| **Apple Contacts**  | “What’s Sam’s phone number?”                                 |
| **Apple Reminders** | “Add ‘Call Jordan’ to Apple Reminders for tomorrow at 9 AM.” |
| **Apple Home**      | “Turn off the living room lights.”                           |
| **Alarms**          | “Set an alarm for 7 AM tomorrow.”                            |

Alarms require iOS 26 or later. You can manage them in the Alarms plugin settings. They won’t appear in the Clock app, and your dot can’t see or change alarms you set there.

<a name="section-308"></a>

### Control your dot

Source: [Control your dot](dots/controls.md)

You can check what your dot is doing, give it new instructions, and set rules
for when it should ask for your approval. Built-in safeguards and your existing
app permissions apply automatically.

<a name="section-309"></a>

#### Review work

Use **Activity** to catch up on your dot's one-off tasks and ongoing work.

To open Activity from your dot's conversation:

- **Web and desktop app:** Select your dot's avatar at the top.
- **iOS and Android:** Select your dot's name or avatar.

Select an activity to see a summary and a dated **Progress** timeline. You can
see what your dot has done and whether it needs approval, sign-in, or other
input. Respond to requests or give corrections in your conversation.

    The dot first confirmed the delivery, then flagged a delay and revised the
    installation schedule.

Activity can show updates from scheduled tasks. Open **Scheduled** to review or
change a schedule and its completion notifications. See
[recurring tasks](dots/tasks-and-memory.md#recurring-tasks).

Look for completed results and files in the original task where your dot created
them. Local tasks appear in the sidebar on the connected computer. See
[assigned work](dots/tasks-and-memory.md#assigned-work).

<a name="section-310"></a>

#### How action review works

Before your dot takes an action that could affect your accounts or share
information, an automatic review checks it against your instructions,
permissions, custom rules, and built-in safety requirements. The review
determines whether the action can proceed, needs your approval, or includes a
step you must do yourself. For example, you must change a password yourself.

Give ongoing instructions a clear scope: who can take part, what should happen,
and when. Asking your dot to draft replies doesn't give it permission to send
them. A specific instruction can cover future actions within that scope; an
action outside it needs another decision.

If you use Wallet, you’ll review and approve each payment using biometrics.

Your dot can also research information from apps you've connected to look for
ways to help. The tools it uses for that research can't send messages, change
app content, or control your browser or computer. Any follow-up action is
subject to the same permissions and safety requirements.

<a name="section-311"></a>

#### Set custom instructions

Custom instructions are specific to your dot. Use them to set how your dot
works, such as your preferred writing style, how often it checks in, or when it
asks before taking an action. Your dot's instructions are separate from your
ChatGPT custom instructions.

Tell your dot in chat what you'd like it to remember as an ongoing instruction.
For example, “When you finish a task, link to the result and tell me what needs
my attention.” You can also ask your dot to update an instruction later.

On mobile, when **Behavior** is available, you can review your dot's
instructions in **Customize** and edit them if editing is enabled:

1. Open the sidebar and select **Customize** > **Behavior**.
2. If you see tabs for ChatGPT and your dot, select your dot's name.
3. Enter your preferences under **How [your dot's name] handles tasks**.
4. Select the checkmark (**Save**).

Return to **Customize** > **Behavior** to edit your instructions and save your
changes. If your mobile app
doesn't show **Behavior**, update the app or use your dot's chat on desktop or
web.

Custom rules, where available, let you choose how your dot handles specific
actions and approvals. See [Set custom rules](codex-manual.md#section-312).

<a name="section-312"></a>

#### Set custom rules

Custom rules are optional controls for specific ongoing boundaries. Start with
clear instructions in your conversation; you don’t need to create a rule for
every approval.

After setting up your dot, open custom rules for your app:

- **Desktop and web:** Open **Settings** > **Personalization** and select
  **Custom rules** under **Permissions**.
- **iOS and Android:** Open the sidebar, then select **Customize** > **Custom rules**.
  This option appears when **Behavior** is unavailable.

Select **Add**, describe the action, choose how your dot should handle it,
and select **Add rule**. The choices are:

| Rule                        | Intended behavior                                                                        |
| --------------------------- | ---------------------------------------------------------------------------------------- |
| Take action without asking  | Take the specified action without asking for approval.                                   |
| Take action when you say so | Proceed when you explicitly request the action; otherwise ask immediately before acting. |
| Ask before taking action    | Ask for approval before taking the specified action.                                     |
| Hand off to you             | Ask you to take the action instead.                                                      |

For example, you could choose **Ask before taking action** for sending messages
to customers, or **Hand off to you** for deleting shared project files. Use your
conversation or [custom instructions](codex-manual.md#section-311) for preferences
such as writing style or how you like updates;
custom rules control when your dot can take an action.

Saved custom rules apply to your dot in the same account. They can give your
dot permission for particular actions, require it to check with you, or prevent
it from taking an action. They are instructions your dot tries to follow, and
it can make mistakes. They don't grant access to an app or computer, override
built-in safety requirements, or remove required confirmations such as approval
to use a saved login.

Use a rule's menu to edit or delete it. Select **Open Plugins** to review
**Plugin permissions**, which control app actions separately from custom rules.
If your workspace disables custom rules, you can't edit saved rules, and they
don't apply. See [Configure dots permissions](codex-manual.md#for-workspace-admins).

**For workspace admins:** See [Set up dots for work](enterprise/dots-admin-guide.md) for workspace permissions, setup, and security and governance guidance.

<a name="section-313"></a>

#### Manage data settings

Your ChatGPT data controls also apply to eligible conversations with your dot
and the work it carries out. OpenAI doesn't train models directly on proactive
research or its private notes. If information from that research becomes part
of an eligible conversation or task, your data settings apply. See [data controls in ChatGPT](https://help.openai.com/en/articles/7730893-data-controls-in-chatgpt).

<a name="section-314"></a>

#### Stop work

Pausing your dot, stopping a delegated task, and canceling a schedule have
different effects:

- **Pause** stops your dot's current main task. It doesn't stop every delegated
  task or cancel future scheduled runs.
- Open the original delegated task to inspect and stop its work. See
  [assigned work](dots/tasks-and-memory.md#assigned-work).
- Open **Scheduled** to disable or delete the recurring task you want to end.

Use **Resume** to continue a paused dot. Stopping work doesn't undo completed
actions. Review active tasks and schedules separately.

<a name="section-315"></a>

#### Delete your dot

Use **Delete** to delete your dot. Read the confirmation for how deletion handles conversations, memories, and scheduled tasks. Save any results you need before confirming; the action cannot be undone.

Deleting your dot doesn’t undo changes already made in connected apps or recall messages already delivered to other people.

<a name="section-316"></a>

### Developers

Source: [Developers](developers.md)

Use Codex with codebases, development environments, automation, and your team's tools.

Codex supports everyday code work and deeper integrations across local and cloud environments. Its developer workflows span code review, the integrated terminal, reusable skills and plugins, automation with the SDK and App Server, team tools, and reference material for each surface.

[Explore workflows](code-review.md)

<a name="section-317"></a>

#### Development workflows

Review changes and work with development tools in ChatGPT.

- [Code review](code-review.md): Review changes and address feedback before you ship.

- [Integrated terminal](integrated-terminal.md): Run commands and inspect output inside the ChatGPT desktop app.

<a name="section-318"></a>

#### Extend and automate

Package development workflows and run deterministic automation.

- [Build skills](build-skills.md): Package instructions and resources for repeatable tasks in ChatGPT and Codex.

- [Build plugins](build-plugins.md): Package skills and MCP servers for ChatGPT and Codex.

- [Site tools (WebMCP)](webmcp.md): Use WebMCP to give AI agents a direct way to work with your website.

- [Annotations Extensibility](annotations-extensibility.md): Customize website selection, context, and controls for browser annotations.

- [Hooks](hooks.md): Run custom commands when Codex emits lifecycle events.

<a name="section-319"></a>

#### Environments

Choose where development work runs and how it is isolated.

- [Environments](environments/modes.md): Compare local, cloud, and other ways to run a task.

- [Local environments](environments/local-environment.md): Configure setup scripts and actions for projects and worktrees.

- [Git worktrees](environments/git-worktrees.md): Isolate parallel changes in separate working trees.

- [Dev box](environments/dev-box.md): Connect Codex to a private development host over SSH.

<a name="section-320"></a>

#### Codex Cloud

Run coding tasks in the cloud with your project tools and service access.

- [Cloud environments](environments/cloud-environments.md): Create, configure, and share reusable setups for cloud tasks.

<a name="section-321"></a>

#### Build with Codex

Add Codex to products, systems, and automated workflows.

- [Codex SDK](codex-sdk.md): Control Codex programmatically from your application.

- [App Server](app-server.md): Integrate with the protocol that powers Codex clients.

- [GitHub Action](github-action.md): Run Codex from GitHub Actions workflows.

- [Non-interactive mode](non-interactive-mode.md): Run Codex from scripts and other automated systems.

<a name="section-322"></a>

#### Third-party integrations

Delegate and track work from tools your team already uses.

- [GitHub](third-party/github.md): Assign work, review changes, and move toward a pull request.

- [GitLab (Beta)](third-party/gitlab.md): Connect projects, delegate work, and review merge requests.

- [Slack](third-party/slack.md): Start requests with ChatGPT in Slack and delegate repository work to Codex Cloud.

- [Linear](third-party/linear.md): Assign issues to Codex and follow work through delivery.

#### Reference

Find commands, settings, and plugin submission errors for developer surfaces.

- [CLI customization](cli-customization.md): Adjust syntax highlighting, themes, and shell behavior.

- [Developer commands](https://learn.chatgpt.com/docs/developer-commands?surface=app): Use commands and slash commands in the desktop app, Codex CLI, and IDE extension.

- [Developer settings](developer-settings.md): Configure the desktop app, Codex CLI, and IDE extension for development.

<a name="section-323"></a>

### Get started with your dot

Source: [Get started with your dot](dots/getting-started.md)

Create your dot in the ChatGPT mobile app, desktop app, or a desktop browser. You can give it more than one ongoing responsibility.

<a name="section-324"></a>

#### Create your dot

1. Open dots in the ChatGPT mobile app, desktop app, or a desktop browser, and follow the introduction.
2. Give your dot a name and customize its appearance. You can keep the defaults and change them later.
3. Connect plugins for the apps you want your dot to use, such as email, calendar, and files. You can skip this step and add them later.

<a name="section-325"></a>

#### Set up on mobile or desktop

Choose whichever device works best for you: the ChatGPT mobile app, desktop app, or a desktop browser. After setup, you can continue with the same dot across devices.

If you prefer to set up on your phone, use the latest version of the ChatGPT mobile app. You can name your dot, customize its appearance, and connect plugins there. You can also choose to have ChatGPT open directly to your dot’s conversation. Mobile web is not supported. See [access and preview limits](dots.md#access) if dots is not available to your account.

<a name="section-326"></a>

#### Connect your computer

Connecting your own computer lets your dot work there when it’s helpful: using files on your computer, working with the context of your signed-in browser, or starting and managing your local Codex tasks. Keep your computer online with the ChatGPT app open while your dot uses it.

This connection is optional. Your dot has its own cloud computer and can work without access to your device. You can [connect your computer](dots/computers-and-apps.md#connect-your-computer) from the desktop app during setup or later, whether you created your dot on mobile or desktop.

<a name="section-327"></a>

#### Connect tools and contact methods

Connect what your dot needs:

- **Apps:** Connect services through [plugins](plugins.md) so your dot can use their information and tools.
- **Messaging:** Open your dot's profile and select **Add** to connect a contact method, such as Slack. See [Message your dot](dots/channels.md).
- **Your computer:** Connect it once from your dot’s profile to make local files, code, and apps available for future work. Keep it online with the ChatGPT app open while your dot uses it.

These connections are separate. Connecting a messaging channel doesn't automatically grant access to an inbox, other apps, or your computer. Your dot lives in the cloud and has its own computer and browser for work that doesn't need your device.

<a name="section-328"></a>

#### Your first conversation

Your dot introduces itself and uses the context and connected apps available
to it to learn about your work and suggest where it can help. You can start
talking to it while it gathers that context. If it needs more information or
access, it can ask. Its suggestions depend on the information available to it.

It starts with relevant ChatGPT memory and keeps notes as you work together.
See [Tasks and memory](dots/tasks-and-memory.md#context-and-memory).

<a name="section-329"></a>

#### Start working together

Start with work you want your dot to keep track of, rather than treating each conversation as a fresh request. Describe what matters, share the relevant sources, and explain which decisions need your input. Built-in safeguards and approval checks apply alongside your existing app permissions. For example:

Review the result and correct missing details. Your dot can delegate parts of a request to ChatGPT or Codex. Use [Activity](dots/controls.md#review-work) to follow progress and see which tasks need your input.

For a guided walkthrough of sharing context, setting expectations, and giving feedback, see [Personalize your dot](https://developers.openai.com/training/walkthroughs/personalize-your-dot).

<a name="section-330"></a>

#### Keep the work moving

Your dot can decide when to follow up and use background agents to work on several things at once. Keep talking to it to add context, change priorities, or make a decision. You don’t need to restart the work in a new conversation.

Tell it where to send updates and when to interrupt you. You can also request a fixed schedule when the timing matters. Include the time zone and duration:

Where a connected source supports it, you can also ask your dot to act when a specified event occurs, such as when a new bug report appears in a Slack channel. Ask it to confirm what it set up. You can revise a responsibility or cancel a recurring task later. Ending a conversation or voice call doesn't necessarily stop assigned work.

<a name="section-331"></a>

### Long-running work

Source: [Long-running work](long-running-work.md)

<a name="section-332"></a>

#### Use Persistent mode

**Persistent mode** lets Codex keep working toward your goal over time. When Codex sees an opportunity to improve its work, it can continue iterating without waiting for another prompt.

**Persistent mode can use substantially more tokens on some tasks.** You may reach your [usage limits](pricing.md) sooner.

<a name="section-333"></a>

#### Get started

Persistent mode is off by default. In the ChatGPT desktop app, go to **Settings > General** and turn on **Persistent mode**. This adds the infinity button (∞) to the model picker.

1. Return to your chat, open the model picker below the prompt, and select **GPT-6.3 Astra**.
2. Select the infinity button next to the reasoning slider. The picker shows **Persistent**. Reasoning effort is fixed while Persistent mode is active.
3. Describe what you want Codex to accomplish and then send your prompt.

<a name="section-334"></a>

#### Long-running tasks

Use Persistent mode when you want Codex to work through several stages of a task without waiting for you to start each one.

You can ask Codex to rebuild a React Native app as two native apps, one in Kotlin for Android and one in Swift for iOS. Codex can use the existing app as a reference and work through the migration feature by feature.

<a name="section-335"></a>

#### `/persistent` vs `/goal`

The original `/goal` workflow relied on reminders between turns to resume unfinished work. In Persistent mode, Codex can act on feedback about one feature and continue with the rest of the migration in the same turn.

On supported models, `/persistent` and `/goal` both turn on Persistent mode. You can keep typing `/goal` followed by your request. There’s no separate goal to manage.

Your usual [permissions and approvals](sandboxing.md) still apply.

<a name="section-336"></a>

#### Wait for new input

Persistent mode can keep a task open while Codex waits for new input. Tell Codex what to check, what to do when something changes, and when to stop.

When the app shows **Resting**, Codex is waiting between checks and uses no model tokens. It resumes on its own and uses tokens to check for changes and act on them.

For example, while you review a [page in ChatGPT Space](space/pages.md#comment-and-collaborate), Codex can check for new comments, make the edits you request, and reply in each thread. Between comments, it waits for your next revision without a new prompt in chat.

<a name="section-337"></a>

#### Iterate on visual work

For a 3D scene, you can specify what the viewer should see and leave creative decisions to Codex. Changing the camera angle might reveal an area that needs more detail. Codex can inspect the render, adjust the geometry or lighting, and render the scene again to see how the changes work together.

These clips show two results from the same request to animate a proof about the Navier–Stokes equations. Codex spent about 25 minutes in Persistent mode (left) and 7 minutes in Ultra mode (right).

<a name="section-338"></a>

#### Steer Codex while it works

Persistent mode helps Codex stay focused on your original goal through extended conversations. As you [steer Codex](prompting.md#steering-and-queuing), it can incorporate your feedback and return to unfinished work within the same turn.

If you ask Codex what caused a bug while it’s fixing it, Codex can explain what it found and continue working on the fix without waiting for another prompt.

For work that may take many steps, give ChatGPT a clear outcome, constraints,
and definition of done. Keep related work in the same chat so
ChatGPT can use the same context to choose the next step and decide when the
work is complete.

For a long-running task in ChatGPT on the web, consider a higher reasoning setting. Include the outcome,
constraints, and review criteria in your prompt.

Continue in the same web chat to add context, change constraints, or
ask for a status update. Use separate chats when independent tasks can run in
parallel, and avoid giving two tasks write access to the same connected source.
For related work, keep the chats and source files together in a
[project](projects.md).

In an interactive Codex CLI session, enter `/goal` to start Goal mode. Continue
the same session to steer the work or ask for a status update.

In the IDE extension chat, enter `/goal` to start Goal mode for the open
workspace. Continue the same chat to steer the task while it runs.

<a name="section-339"></a>

#### Use Goal mode on other models

If Persistent mode isn't available, enter `/goal` to start Goal mode. The
progress row lets you pause, resume, edit, or clear the goal while ChatGPT works.

<a name="section-340"></a>

#### Start a goal

Type `/goal` in the ChatGPT desktop app, Codex CLI, or the IDE extension. The
goal text becomes both the first prompt and the completion criteria for the
task.

If the outcome is still unclear, start with `/plan`. Ask ChatGPT to interview you,
identify constraints, and turn the result into a goal with measurable success
criteria. Then start the refined goal with `/goal`.

<a name="section-341"></a>

#### Define what done means

Write a goal that lets ChatGPT verify its own progress. Include three things when
they apply:

| Goal element     | What to include                                                               |
| ---------------- | ----------------------------------------------------------------------------- |
| **Outcome**      | Describe the result you want, not only the activity ChatGPT should perform.   |
| **Constraints**  | Name required tools, boundaries, compatibility needs, or approaches to avoid. |
| **Verification** | Add tests, measurements, or review criteria that prove the work is complete.  |

For example:

```text
Migrate this codebase from JavaScript to TypeScript. Preserve existing behavior,
compile in strict mode without explicit `any` types, and make the full test suite pass.
```

<a name="section-342"></a>

#### Steer a running goal

In Goal mode, use the progress row above the composer to pause or resume work,
edit the goal, or clear it. You can also send follow-up messages while the goal
runs to add context or adjust constraints.

Use a side chat when you want a status recap or an explanation without
interrupting the main chat. Pause the goal before you expect to lose
connectivity, then resume it when you're ready for ChatGPT to continue.

<a name="section-343"></a>

#### Steer running work

Continue in the same chat to add context, adjust constraints, or ask
for a status recap. Start a separate chat when another task can run
independently.

#### Steer a running goal

Send a follow-up message in the same interactive session to add context or
adjust constraints. Ask for a status recap when you want Codex to summarize
progress before it continues.

#### Steer a running goal

Continue in the same IDE chat to add context, adjust constraints, or ask for a
status recap. Keep the workspace available while the goal is running.

Starting a goal doesn't grant ChatGPT broader access. It keeps the same
[sandbox and approval policy](sandboxing.md) and pauses when it
needs a decision. With [automatic approval
reviews](https://learn.chatgpt.com/docs/sandboxing/auto-review), a separate reviewer can
evaluate eligible requests without expanding those boundaries.

<a name="section-344"></a>

#### Run goals in parallel

Each chat keeps its own context, messages, results, and goal. Run chats
concurrently, but avoid letting two chats change the same files. Use
[worktrees](environments/git-worktrees.md) to give parallel coding chats separate
checkouts.

For local work, turn on **Prevent sleep while running** in settings so your Mac
stays awake. Use [Pets](pets.md) or [system
notifications](https://learn.chatgpt.com/docs/notifications?surface=app) to see when a chat needs input
or is ready for review.

<a name="section-345"></a>

#### Related docs

- [Projects and chats](projects.md)
- [Goal mode and prompting](prompting.md#goal-mode)
- [Git worktrees](environments/git-worktrees.md)

#### Related docs

- [Projects and chats](projects.md)
- [Scheduled tasks](automations.md)
- [Sandbox and permissions](sandboxing.md)

<a name="section-346"></a>

### Meet dots

Source: [Meet dots](dots.md)

Your dot is an always-on agent that keeps work moving across your tools and projects. You can keep talking to it while it works, and it reaches out with results or decisions that need you.

New to delegating work to an agent? Start with [Working with agents](working-with-agents.md).

We’re expanding the family of frontier models that power dots to include GPT-6.1 Terra. Your dot can draw on different models for different parts of its work. GPT-6.1 Terra builds on the GPT-6 series’ alignment improvements and uses safeguards developed for GPT-6 Astra.

Your dot lives in the cloud and has its own computer and browser. You can reach it and it can keep working even when your computer is off. It can research, analyze data, prepare documents, and build software, using relevant context from past conversations and your preferences.

See [availability and access](codex-manual.md#section-361) for plan, region, and workspace requirements.

<a name="section-347"></a>

#### Make it your own

Create your dot in the ChatGPT mobile app, desktop app, or a desktop browser. On your phone, you can give it a name, customize its appearance, and connect plugins. In the desktop app, you can also connect your computer. See [Getting started](dots/getting-started.md#create-your-dot) for setup steps.

Your dot introduces itself and uses the context available to it to suggest ways it can help. You can start talking to it while it gets to know your work.

Give your dot a name and choose its shape, color, eyes, glasses, and accessories. You can change these anytime.

Your dot starts with a handle such as @yourname-dot. Naming it updates the handle, for example, @tibo-alfred for a dot named Alfred.

<a name="section-348"></a>

#### Message or call your dot

Create and talk to your dot in the ChatGPT mobile app, desktop app, or a desktop browser. You can start on any of these and continue with the same dot on another device. Mobile web is not supported.

You can message your dot or call it to discuss work, change priorities, or make a decision. In ChatGPT, select the phone button in your dot’s conversation to start a call. You can also type messages while you’re talking. Work you’ve assigned can continue after the call ends.

You reach the same dot in ChatGPT, Slack, or a call. Changing where you talk to it doesn’t start a new dot or reset its memory. Messages stay in their respective channels, while your dot can use relevant context across them. Before sharing information from a private conversation with other people, your dot checks that you’ve allowed it.

Tell your dot where to send different kinds of updates. For example, ask it to keep routine progress in ChatGPT and bring decisions to you in Slack. Explain which changes need your attention, such as a deadline at risk.

Open your dot's profile and select **Add** to connect an available contact method. Texting is rolling out in beta to ChatGPT Pro users in the U.S., Canada, and Mexico. See how to [set up texting](dots/channels.md#texting) with iMessage or RCS on Android. See [Message your dot](dots/channels.md) for other ways to reach it.

In Slack, you can DM your dot or mention it in a channel you’ve added it to. By default, it responds to you; you can instruct it to engage with others. Existing permissions and safeguards still apply to what it shares and does. Tell it which channels and events to watch for. Adding it to a channel alone doesn’t start monitoring. See [Message your dot in Slack](dots/channels.md#section-7) for setup instructions.

<a name="section-349"></a>

#### How dots work

Your dot works between conversations. It tracks progress, works out what needs to happen next, and follows through as things change. Once you’ve asked it to handle something, you can return with new information or priorities without restarting the work. Your dot brings back results and turns to you for decisions that need your judgment.

Your dot can decide when to pause and wake up to continue work; you don’t need a fixed schedule for every follow-up. It can use background agents to work on several things in parallel while you keep talking to it. It also researches connected information to suggest useful next steps.

For example, if your dot is helping organize an offsite, it can update the headcount as people confirm and ask before sending a request for revised pricing.

<a name="section-350"></a>

#### Memory and context

Your dot draws on the conversation, relevant ChatGPT memory, and its own saved notes about your preferences, decisions, and ongoing work. These notes carry forward across conversations and contact methods, so it can build on what you’ve discussed as your work changes.

It can also research connected information and keep private notes to identify useful next steps. That research is read-only; follow-up actions require the applicable permissions. See [Tasks and memory](dots/tasks-and-memory.md).

<a name="section-351"></a>

#### Its computer and yours

Your dot has its own computer and browser in the cloud for research, files, and running software. Cloud work can continue while your devices are off. When you need to inspect the browser or do a step yourself, open its computer and select **Take over**. Select **Return control** when you’re ready for your dot to continue. See [computers and apps](dots/computers-and-apps.md) for connection details.

Connect your computer once through your dot’s profile to make its local files, code, and apps available for your dot’s work. You can [connect more than one computer](dots/computers-and-apps.md#connect-your-computer) and tell your dot which one to use for a task. The connection stays in place between tasks. Your computer must be online with the ChatGPT app open for your dot to use it. This permission is separate from connecting your computer to Codex or enabling Work Sync.

Your dot can use supported [plugins](plugins.md) installed and enabled for your account, with their connected accounts and existing permissions. For example, use Gmail to find relevant email, Google Drive to work with documents, and GitHub to investigate code and prepare changes. Each plugin must be connected and permitted to perform the actions you request. Local skills require a connected computer. Connecting a messaging channel doesn’t automatically grant access to your apps or computer.

Each connection serves a different purpose:

| Connection              | What it enables                                                        |
| ----------------------- | ---------------------------------------------------------------------- |
| Messaging channel       | Talk to your dot and receive updates there.                            |
| Connected app or plugin | Use that service's information and tools within its permissions.       |
| Local computer          | Work with that computer's files, apps, and tasks while it's available. |

Connecting a messaging channel doesn't also connect your inbox, other apps,
or local computer. Your dot's cloud computer is separate from your devices
and their signed-in browser sessions.

<a name="section-352"></a>

#### Signing in to websites

When your dot needs to sign in to a website, it sends you a request. You can [sign in with 1Password or enter your credentials securely](browser.md#web-sign-in-to-a-website).

<a name="section-353"></a>

#### Tasks and conversations

Your dot can use background agents, start new cloud threads, and create ChatGPT or Codex tasks on a connected computer. It can also continue existing local Codex tasks. For cloud coding work that needs your repository and setup, it can use a Codex cloud environment you’ve created.

Cloud threads appear as separate conversations in the desktop, web, and mobile apps, where you can review results and give further instructions. Local Codex tasks appear on the connected computer. You can keep talking to your dot while these tasks run.

[Activity](dots/controls.md#review-work) shows recent progress and requests for input across your dot’s work. Open the original task to review its files and results. Your dot can check results and send follow-up instructions to tasks it created. See [Tasks and memory](dots/tasks-and-memory.md#assigned-work) for where tasks run and how to continue them.

Connecting your computer lets your dot work with its tasks and files. It doesn't give your dot access to every conversation in every app.

<a name="section-354"></a>

#### Permissions and approvals

Built-in safeguards, your existing ChatGPT app permissions, and automatic approval checks apply from the start. Before an action affects your accounts or shares information, review determines whether your dot can proceed, needs your approval, or must hand a step over to you.

You can add instructions for how you want your dot to work, such as asking it to show you drafts before sending them. Custom rules are optional controls for more specific ongoing boundaries. Neither instructions nor custom rules override built-in safety requirements. See [Control your dot](dots/controls.md).

<a name="section-355"></a>

#### When to use ChatGPT, Codex, or a dot

| Experience | When to use it                                                                                                                                                                                                                      |
| ---------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| ChatGPT    | Use **Instant** for a quick answer. Choose a higher thinking effort for research, analysis, or creating a file.                                                                                                                     |
| Codex      | When you want to build, debug, test, or review software and work directly with code and developer tools.                                                                                                                            |
| Your dot   | When you want an agent to keep track of an ongoing responsibility, figure out next steps as things change, and follow up between conversations. It can keep you updated in ChatGPT or Slack and delegate tasks to ChatGPT or Codex. |

<a name="section-356"></a>

#### Work with your dot

Start with work you regularly need to check or update. Describe the responsibility and share the source material it needs, then review its work and explain what needs to change.

<a name="section-357"></a>

#### Give it a responsibility

For an offsite, share the plan and venue emails, then ask your dot to identify upcoming decisions and deadlines.

Review the first result and correct any missing details before expanding the responsibility.

<a name="section-358"></a>

#### Choose when and where to hear from it

Tell your dot what to keep current and which changes deserve your attention. It can decide when to follow up. If you want an update at a specific time, include a time zone and a duration or end date, and ask it to confirm the schedule.

<a name="section-359"></a>

#### Review and redirect

When priorities change, tell your dot what to change in the work already underway.

Open [Activity](dots/controls.md#review-work) to catch up on your dot’s one-off tasks and ongoing work. You can also ask your dot what it’s working on, what needs your input, and what’s scheduled.

Use **Pause** to stop your dot’s current main task. Stop delegated work in the original task and cancel recurring tasks in **Scheduled** separately. Ending a voice call doesn’t necessarily stop assigned work. See [Stop work](dots/controls.md#stop-work).

Review important results and their sources. Your dot can make mistakes, and stopping a task doesn't undo actions it has already completed.

<a name="section-360"></a>

#### Ways to work with your dot

Give your dot access to the relevant sources and tell it what to keep track of. For example:

- **Keep a sales proposal current.** Share the proposal and customer requirements. As the requested seat count or terms change, have your dot update the figures, track outstanding security and technical reviews, and bring you the next decisions.
- **Prepare content from each interview.** Share the interview material and photos. Ask your dot to draft a caption, show notes, and clip ideas for review. You can refine the title or tone from your phone before publishing.
- **Keep launch materials aligned with the product.** Connect the launch channel and share the brief, deck, and approved visuals. Have your dot flag product changes that affect the campaign and prepare revised copy, slides, and speaker notes for your review.
- **Update a study as results arrive.** Share the study and new measurements. Have your dot update the comparison chart, explain where repeat results differ from the first batch, and draft a findings summary and proposed next tests for review.
- **Follow up on software feedback.** Connect the feedback source and code project. Ask your dot to investigate reported problems, such as a missing item in a sidebar, and prepare a fix for code review before merging.

<a name="section-361"></a>

#### Access

**For workspace admins:** See [Set up dots for work](enterprise/dots-admin-guide.md) for workspace setup, permissions, and security and governance guidance.

Access depends on your plan, region, and workspace settings.

- **Pro 100, Pro 200, and Pro 500:** Available to users aged 18 and older in supported ChatGPT regions, including the European Economic Area, United Kingdom, and Switzerland.
- **Plus:** Rolling out gradually to users aged 18 and older in supported ChatGPT regions, including the European Economic Area, United Kingdom, and Switzerland. Eligible accounts may not have access yet.
- **Business Premium:** Available in supported ChatGPT regions, subject to workspace eligibility.
- **Business Standard:** Dots are available to eligible ChatGPT Business Standard members in supported regions. Each member can create one personal dot in their Business workspace. Usage limits apply.
- **Enterprise, Edu, and Healthcare:** Generally available in eligible workspaces. For current workspace eligibility and regional availability, see [Getting started with your dot](https://help.openai.com/en/articles/20001530-getting-started-with-your-dot) and [Data residency and inference residency for ChatGPT](https://help.openai.com/en/articles/9903489-data-residency-and-inference-residency-for-chatgpt). During the admin preview, your admin can enable access for your role. Starting November 18, 2026, access is on by default unless your workspace opts out.

For Pro and Business Premium, conversations with your dot don’t count toward your ChatGPT usage limits. Tasks your dot starts or manages in ChatGPT or Codex count toward those products’ usage limits as usual. Your plan includes an allowance for deeper work. For Enterprise pricing and delegated task charges, see [Enterprise preview and billing](enterprise/dots-admin-guide.md#enterprise-preview-and-billing).

You can create your dot in the ChatGPT mobile app, desktop app, or a desktop browser. Use the latest version of the mobile app for mobile setup. Mobile web is not supported.

#### Reference

| Guide                                                | Covers                                                           |
| ---------------------------------------------------- | ---------------------------------------------------------------- |
| [Getting started](dots/getting-started.md)       | Setup, your first conversation, and assigning work.              |
| [Messaging](dots/channels.md)                    | ChatGPT, calls, texting, and Slack.                              |
| [Meetings](dots/meetings.md)                     | Take notes, ask questions privately, and follow up.              |
| [Tasks and memory](dots/tasks-and-memory.md)     | Assigned work, recurring tasks, context, and proactive research. |
| [Computers and apps](dots/computers-and-apps.md) | Cloud work, local access, plugins, and website sign-in.          |
| [Controls](dots/controls.md)                     | Review activity, manage permissions, and stop work.              |

<a name="section-362"></a>

### Message your dot

Source: [Message your dot](dots/channels.md)

You reach the same dot through each connected contact method. Changing channels doesn’t reset its memory. Slack conversations show the messages exchanged there; they don’t mirror every message from other channels. Your dot can use relevant context across those conversations. Before sharing information from a private conversation with other people, it checks that you’ve allowed it. See [Context and memory](dots/tasks-and-memory.md#context-and-memory).

Open your dot's profile and select **Add** to see and connect the contact methods available to you. Connect apps and your computer separately to make them available for your dot’s work.

<a name="section-363"></a>

#### ChatGPT and voice

Create, message, or call your dot in the ChatGPT mobile app, desktop app, or a desktop browser. Mobile web is not supported.

To call your dot, open its conversation and select the phone button. In the desktop app, you can also select **Call** in its profile. Talk through a request, clarify a decision, or ask for a progress update. You can type messages while you’re talking, and your dot can also message you with progress or a question. Ending a call ends the voice conversation; work you've assigned can continue. Calls initiated by your dot are planned for after launch.

#### Use your dot on Apple Watch

Use watchOS 26 or later and the latest ChatGPT app on your paired iPhone. Only your dot is available on Apple Watch.

You need Plus, Pro, or Business and must be 18 or older in a [supported region](dots.md#access). Advanced Account Security and workspaces requiring single sign-on aren’t supported.

<a name="section-364"></a>

#### Set up your watch

1. Sign in to ChatGPT on your iPhone and set up your dot.
2. In the iPhone **Watch** app, go to **My Watch** > **Available Apps**. Tap **Install** next to ChatGPT if needed.
3. In ChatGPT on your watch, tap **Sign in with iPhone**. Approve the request in ChatGPT on your iPhone, then choose a workspace on your watch if prompted.

If your watch asks for extra verification, complete it on your iPhone and sign in again on your watch.

Tap the chat button to read messages. Tap the microphone and speak. Tap Send to send your message or Cancel to discard it. To call, tap the phone button if available.

<a name="section-365"></a>

#### Add your dot to your watch face

Add one or more shortcuts (complications) to a supported watch face.

1. Touch and hold the watch face, tap **Edit**, then swipe left to **Complications**.
2. Tap a slot and turn the Digital Crown to find **ChatGPT**. Choose **Open Chat**, **Start Dictation**, or **Call Dot**.
3. Press the Digital Crown to save, then tap the watch face.

On faces with labels, **Start Dictation** appears as **Message**. Dictation works even when calls are unavailable.

<a name="section-366"></a>

#### Notifications

Your watch works over Wi-Fi or cellular. For alerts, keep your iPhone online. Notifications usually go to your unlocked watch when your iPhone is locked or asleep. Manage alerts in **Watch** > **My Watch** > **Notifications**.

<a name="section-367"></a>

#### Email your dot

If email is available, forward a thread to your dot and ask, “Can you get rolling on a draft proposal based on what we agreed to here?” You don’t need to connect Gmail or Outlook. Giving your dot an address doesn’t give it access to the rest of your inbox.

1. In a desktop browser or the ChatGPT desktop app, open your dot’s profile and select **Email**. If you don’t see it, check **Customize** > **Contact info**.
2. Choose a handle or review the address your workspace assigns. Check the full address (`@dotmail.com` or a workspace subdomain such as `@acme.dotmail.com`) before you select **Connect email**. You can’t change it later.
3. From the address you use for ChatGPT, send your dot a request or reply to its welcome email. Only you can give your dot tasks by email.

On eligible ChatGPT Plus, Pro, and Business accounts, your dot can receive emails and replies from other people. This capability rolls out separately from address setup, so you may not have it yet. For example, ask your dot to get an updated quote from a vendor and summarize the reply. Your dot needs your permission to contact the vendor.

With the updated Enterprise email experience, only your messages reach your dot, and it sends email only to you from its own address, even if you include other people in **To** or **Cc**. Forward other people’s replies to your dot and tell it what to do.

On Plus, Pro, and Business, if your dot can email other people, it may reply to you and a teammate you include in **To** or **Cc**. Workspace settings can limit who your dot can email. If your dot can’t receive email from others yet, forward their replies yourself.

To keep the whole exchange private, forward the thread to your dot alone. Other recipients you include still receive your original message, even if your dot replies only to you.

<a name="section-368"></a>

#### Slack

Connect Slack in your dot’s profile. You can then send your dot a direct message or add it to a channel and mention it in a thread.

By default, your dot responds to you in Slack. You can instruct it to engage with others. Existing permissions and safeguards still apply to what it shares and does. Your dot can message you privately to ask what you're comfortable sharing before it replies in a channel.

Tell your dot where you want different updates. For example, keep routine progress in ChatGPT and ask it to bring decisions to you in Slack.

For monitoring, specify which channels to check, what to watch for, and when to notify you. Ask your dot to confirm the recurring task. Adding it to a channel doesn't establish a monitoring schedule.

<a name="section-369"></a>

#### Use your dot from the Mac menu bar

On macOS 26 or later, you can message your primary dot without switching apps.

1. In the ChatGPT desktop app, select your primary dot’s avatar, then choose **Customize** > **Menu bar**.
2. Turn on **Show in menu bar**.
3. In the menu bar, select the icon shaped like your dot and type a message. To call instead, select the phone button if it’s available.

Closing the panel doesn’t end the call. Reopen it from the menu bar, then select **End call**.

If the menu bar is full and you can’t see your dot’s icon, switch to another app and press Command+&nbsp;.&nbsp; to open the panel at the top center of your screen.

If the shortcut doesn’t work, check **Open your dot** under **Settings** > **Keyboard shortcuts** > **Dots**. The shortcut for sharing a window with your dot is separate. Change it under **Settings** > **Appshots**.

If your dot disappears from the menu bar after you open Mini, turn **Show in menu bar** back on in your dot’s settings.

<a name="section-370"></a>

#### Reply and share on iOS

To reply from a notification, touch and hold the notification from your dot, type your reply, and tap **Send**.

To share a photo with your dot, open the photo, tap **Share**, and choose your dot. Review the photo in the composer, add a message if you want, and tap **Send**. You can also share content from other apps that use the iOS share sheet.

<a name="section-371"></a>

#### iOS widgets and shortcuts

Open your dot from your iPhone Home Screen, or use Apple Shortcuts to choose how to start a conversation. Use the latest ChatGPT iOS app and sign in to the account where you set up your dot. These features are rolling out with ChatGPT for iOS 1.2026.279 and require [dot access](dots.md#access).

<a name="section-372"></a>

#### Add the Your dot widget

The **Your dot** widget shows your dot's name and appearance in a small Home Screen widget.

1. Touch and hold an empty area of your Home Screen, then select **Edit** > **Add Widget**.
2. Find **ChatGPT**, choose **Your dot**, and select **Add Widget**.
3. Place the widget, then select **Done**.

Tap your dot to open its conversation with the message composer ready. For example, open it after a meeting to add a decision to work you're already doing together.

To add message and call controls, touch and hold the widget, select **Edit Widget**, and turn on **Show shortcut buttons**. This setting is off by default. The message button opens the composer. The phone button appears when calling is available and starts a call or returns to an active one.

If the widget asks you to sign in or set up your dot, open ChatGPT and complete that step. Adding a widget doesn't grant dot access to an account that doesn't have it.

<a name="section-373"></a>

#### Create an Apple shortcut

ChatGPT provides one **Open your dot** action with three **Mode** choices:

| Mode          | What it does                                                             |
| ------------- | ------------------------------------------------------------------------ |
| **Messaging** | Opens your dot's conversation for typing a message. This is the default. |
| **Dictation** | Starts speech-to-text input for a message to your dot.                   |
| **Call**      | Starts a live voice conversation or returns to an active call.           |

1. Open Apple's **Shortcuts** app and create a new shortcut.
2. Add an action, search for **Open your dot**, and select the ChatGPT action.
3. Select your dot and choose a **Mode**.
4. Name and save the shortcut, then run it to open ChatGPT in that mode.

For example, save a shortcut named “Talk to my dot” with **Call** mode for a spoken progress check. Use **Dictation** for a quick spoken note instead. Dictation isn't available during an active call.

On an iPhone with an Action button, open **Settings** > **Action Button**, choose **Shortcut**, then **Choose a Shortcut** and select your saved shortcut. You can also run a saved shortcut from Apple's Shortcuts Home Screen widget.

The action opens ChatGPT and requires authentication. If you switch accounts and a saved shortcut says the dot is no longer available, sign in to the account that owns it.

<a name="section-374"></a>

#### Texting

Reach your dot through iMessage or RCS on Android. Texting supports one-to-one conversations. It’s rolling out in beta to ChatGPT Pro users in the U.S., Canada, and Mexico.

Your dot can use relevant context from your conversations in ChatGPT and other connected channels, along with the plugins you’ve connected.

<a name="section-375"></a>

#### Set up texting

1. Open your dot’s profile in the ChatGPT mobile app, desktop app, or a desktop web browser and select **Texting**.
2. Enter your phone number and follow the steps to verify it.
3. Save your dot’s contact card when you receive it. Send your dot a message to start chatting.

For iMessage, make sure you’re sending from the phone number you verified. On Android, enable RCS in your messaging app.

You can send text, photos, and voice messages. If your dot needs approval, it sends you a link to review the request in ChatGPT.

Your dot uses context from your conversations to choose where to reach you. You can also ask it to use a particular channel, such as texting you when something needs your attention and keeping routine updates in ChatGPT.

Your dot can only text you, and you’re the only one who can text your dot. Setting up texting doesn’t give your dot or OpenAI access to your other text conversations.

Group chats, phone calls, and FaceTime aren’t currently supported through texting. You can call your dot in ChatGPT.

<a name="section-376"></a>

### Model selection

Source: [Model selection](model-selection.md)

import {
ModelOverview,
ModelRecommender,
} from "@components/react/models/ModelSelection.react";

<a name="section-377"></a>

#### Meet the models

Availability, tools, reasoning settings, and usage limits differ by product and
model version. Check the [models available in ChatGPT](models.md) or the
[API model catalog](https://developers.openai.com/api/docs/models).

<a name="section-378"></a>

#### How to think about models and reasoning effort

- For most API workflows, start with **GPT-6.2 Sol** at medium reasoning effort.
- Choose **GPT-6.3 Astra** to trace a bug across services, build an interface from a mockup, or test a research hypothesis with code.
- Use **GPT-6 Luna** for small, repeatable tasks.
- Choose **GPT-6.1 Terra** to interpret visual information, such as charts and screenshots.

For tasks that need many rounds of testing, use [persistent reasoning](https://developers.openai.com/api/docs/guides/persistent-reasoning) in the Responses API instead of setting a fixed reasoning effort. This gives GPT-6.3 Astra up to 24 hours to work.

- For most tasks in ChatGPT or Codex, start with **GPT-6.2 Sol**.
- If **GPT-6.3 Astra** appears in your model picker, try it for complex projects. For example, ask it to build a screen from a mockup and test how it works in your app.
- Use **GPT-6 Luna** for small, repeatable tasks, especially simple automations that run frequently.
- Choose **GPT-6.1 Terra** when the task requires visual reasoning, such as navigating browser or desktop apps.

If your picker shows **Light**, use it for the **Low** effort suggestions below.

You can find more details on recommended tasks per model and reasoning effort below.

<a name="section-379"></a>

#### Find the right model for your workflow

Choose a task and a priority to see a suggested model and reasoning effort.

<a name="section-380"></a>

#### Experiment

Treat the guidance on this page as a starting point. The best way to find the right
model for your workflow is to experiment with different models and reasoning
settings to see what works.

Start by considering:

- **How often does your workflow run?** A frequent automation makes usage and cost
  add up faster than an occasional project.
- **How quickly do you need the result?** A task you're waiting on may need a
  faster setting than one that runs overnight.
- **How will you use the output?** A draft for your review may need less polish
  than something you'll share externally.
- **How important is the quality of the result?** Depending on your use case or
  industry, you might want to use a stronger model to put an emphasis on quality.

If you can, experiment using the same inputs to compare results and keep the
lightest setting that meets your quality bar.

Try the same model at two reasoning settings on a few tasks you do often.
Which setting gets you to a usable result sooner, including the time you spend
checking and editing it?

Whenever a new model comes out, try revisiting your previous settings.

<a name="section-381"></a>

### Prompting

Source: [Prompting](prompting.md)

<a name="section-382"></a>

#### Prompting overview

Prompting is how you tell ChatGPT what you want to know, make, or change. A prompt
can be a question, an instruction, or a goal. You don't need technical syntax or
a rigid formula. Start in your own words, review the response, and use follow-up
messages to shape the result.

A short prompt is often enough. For larger or more important tasks, include the
parts that matter:

- **Goal:** What should ChatGPT do?
- **Context:** What information or sources will help?
- **Output:** What format, length, or level of detail do you need?
- **Boundaries:** What must stay unchanged? What should ChatGPT avoid or check
  with you before it acts?

Use only the parts that help. You don't need to fill in every item or follow a
required format.

<a name="section-383"></a>

#### Describe the result you need

Start with the result, not a detailed list of steps. Include the audience or
format when those details change what ChatGPT should produce.

```text
Turn these meeting notes into a short update for the project team.
Put the decisions and next steps first.
```

This prompt explains what to create and who will read it. Describe a process when
the process itself matters. Otherwise, leave ChatGPT room to search, compare
information, and adjust its approach.

<a name="section-384"></a>

#### Add useful context

Share the information that could change the result. Add only the sources that
matter, and explain what ChatGPT should take from each one.

- Attach documents, spreadsheets, presentations, or PDF files when you want
  ChatGPT to summarize, compare, transform, or [create files for review](artifacts-viewer.md).
- Add a screenshot, diagram, or other [image input](image-inputs.md) when the
  task depends on visual context. Point out the area that matters instead of
  relying on the image alone.
- Ask ChatGPT to use [web search](web-search.md) when the answer depends on
  current information, and ask for sources when you need to check the result.
- Use a [project](projects.md) when related chats should share files,
  sources, or a local folder.

<a name="section-385"></a>

#### Use connected sources

When ChatGPT has access to connected sources, name where it should look and what
it should find. You don't need to describe every search it should run.

```text
Use the latest project plan in Drive and relevant decisions and updates from
the project's Slack channel to prepare a status update.
```

Connected sources require the matching plugin, and availability can depend on
your plan and workspace settings.

<a name="section-386"></a>

#### Use plugins

Plugins give ChatGPT and Codex reusable instructions and connections to tools
such as Google Drive, Gmail, Slack, and GitHub. Both products draw public
plugins from the same universal directory. Ask for the result you need and let
the active surface choose from the tools available to it. In ChatGPT, type `@`
in the composer to choose a specific plugin.

[

    Find, install, and use plugins in ChatGPT and Codex.

](/codex/plugins)

<a name="section-387"></a>

#### Personalize ChatGPT

Put preferences that should apply across chats in **Settings > Personalization**
as custom instructions. Keep details that matter only to the current chat in the
prompt.

[

    Set a default personality, custom instructions, and other app preferences.

](/codex/app/settings#personalization)

<a name="section-388"></a>

#### Set boundaries that prevent real problems

Boundaries are the few instructions ChatGPT needs to avoid creating extra work
or taking an action you didn't intend. Add one when changing the wrong detail
would make the result unusable, or when you want to review something before it
affects other people.

- Keep the approved dates and budget figures unchanged.
- Use only the supplied sources. Flag missing information instead of guessing.
- Keep recommendations within the stated budget.
- Prepare the message as a draft. Don't send it.

Focus on the one or two boundaries that matter most. You don't need to control
every step ChatGPT takes.

#### Make the result ready to use

Tell ChatGPT how you plan to use the result. This helps it choose the right
length, level of detail, and organization.

- Make this a one-page summary a director can scan before the meeting. Put the
  decision and next steps first.
- Turn these notes into a follow-up email with the decisions, owners, and due
  dates.
- Create a clear table of planned versus actual spending and highlight any
  difference over 10%.

For important work, ask ChatGPT for a final check, such as confirming every
action item has an owner and due date or flagging information it couldn't
verify. Then review the result yourself before you use or share it.

<a name="section-389"></a>

#### Improve the result with follow-up messages

Your first prompt doesn't need to be perfect. Review the result, then ask for
the specific change you want.

```text
Make the opening more direct, keep the evidence, and move the recommendation
above the background section.
```

You can add a missing source, correct the direction, ask for another option, or
change the level of detail without starting over.

<a name="section-390"></a>

#### Steering and queuing

When Codex is already working, you can send another message without waiting for
the current run to finish:

- **Steer** adds the message to the current run. Use it to change direction, add
  a missing detail, or share new information.
- **Queue** saves the message for the next run. Use it for a follow-up that should
  wait until the current work finishes.

In the ChatGPT desktop app, choose the default under
[**Settings > General > Follow-up behavior**](reference/settings.md#section-1).
Queued messages appear above the composer, where you can edit, reorder, send, or
delete them. The setting also shows the shortcut for using the other behavior
for one message without changing your default.

In Codex CLI, press Enter while Codex is working to steer the current
turn, or press Tab to queue the message for the next turn. See the
[interactive shortcuts](developer-commands--cli.md#cli-interactive-shortcuts)
for details.

<a name="section-391"></a>

#### Put the pieces together

For a project update that uses connected sources, a complete prompt might look
like this:

```text
Prepare a one-page project status update for Monday's leadership meeting. Use
the latest project plan in Drive and relevant decisions and updates from the
project's Slack channel.

Lead with the decisions leadership needs to make and the next steps. Summarize
progress, risks, owners, and due dates. Keep approved dates and budget figures
unchanged. Flag any conflicting or missing information, and don't send or
publish anything.

Before you finish, check that every next step has an owner and due date.
```

This prompt covers the **Goal**, **Context**, **Output**, and **Boundaries**, then
asks for a final check without spelling out every step.

<a name="section-392"></a>

#### Use voice dictation

In the ChatGPT desktop app, select **Dictate** in the composer, then start
talking. ChatGPT transcribes your speech into the composer
so you can review and edit it before sending the prompt.

<a name="section-393"></a>

#### Ask for a quick answer

Use **Instant** for questions, ideas, drafts, and everyday decisions. Start with the
outcome you want, then add detail only when it changes the answer.

<a name="section-394"></a>

#### Understand a topic

```text
Explain how compound interest works for someone who has never invested.
Use one concrete example and define any financial terms you introduce.
```

<a name="section-395"></a>

#### Draft and refine writing

```text
Draft a friendly email declining this invitation because I will be traveling.
Keep it under 120 words and leave the door open for a future event.
```

<a name="section-396"></a>

#### Compare options

```text
Compare these two phone plans for one person who travels internationally twice
a year. Show the important differences in a table, then recommend one and explain
the tradeoff.
```

<a name="section-397"></a>

#### Make a practical plan

```text
Plan five weekday dinners that take less than 30 minutes. Avoid peanuts, reuse
ingredients across meals, and finish with one consolidated shopping list.
```

<a name="section-398"></a>

#### Give ChatGPT a multi-step task

Consider a higher [reasoning setting](get-started-with-chatgpt.md#choose-how-you-want-to-work)
for tasks that draw on different sources or tools, involve a
sequence of steps, or produce a file you want to use.

Describe the result you need, provide the source material, name
the audience, and explain how you'll review the work. Ask ChatGPT to plan,
gather the needed information, create files, and check them before it finishes.

<a name="section-399"></a>

#### Scope the task

Higher effort is useful for time-consuming or recurring tasks, or for finished files you
can reuse. A task that uses more credits can still be worthwhile if it saves
time, improves quality, or helps you make an important decision.

Start with one result you can review:

- Include only relevant sources and limit the date range when appropriate.
- Define the audience, output format, and desired length.
- Separate required work from optional improvements or polish.
- Ask for a plan when the approach matters. Require your approval before ChatGPT
  sends, publishes, or changes information other people rely on.
- Narrow or stop the task if it starts doing work you no longer need.

Review the first result, refine the instructions, and reuse the workflow when
it works.

<a name="section-400"></a>

#### Turn source material into finished files

```text
Use the attached quarterly reports to create a leadership brief and a six-slide
presentation.

The audience is the executive team. Lead with the three decisions they need to
make, distinguish reported facts from your analysis, cite each number to its
source file, and check that the brief and slides agree before you finish.
```

<a name="section-401"></a>

#### Research a decision

```text
Research three customer-support platforms for a 50-person company. Compare
pricing, security, integrations, and migration effort using current sources.
Deliver a recommendation memo with links, assumptions, and the questions we
should answer before signing a contract.
```

<a name="section-402"></a>

#### Coordinate a launch

```text
Create a launch plan for the attached product brief. Include the timeline,
owners, dependencies, risks, announcement draft, customer FAQ, and a checklist
for launch day. Flag any missing decisions before producing the final files.
```

For recurring work, first refine the prompt in a normal chat. After the output is
reliable, [schedule a task inside that chat](automations.md#schedule-a-task-inside-a-chat).
Create a standalone scheduled task instead when each scheduled run should start
a new chat.

<a name="section-403"></a>

#### Prompting Codex

Use Codex when you want ChatGPT to work with code, a codebase, or developer tools.
A useful Codex prompt names the behavior you want, points to the relevant code or
reproduction steps, preserves important constraints, and says how to verify the
change.

Start with [GPT-6.2 Sol](models.md#app-gpt-62-sol) for everyday coding.
For a bug that spans several services, try [GPT-6.3 Astra](models.md#app-gpt-63-astra)
and ask it to trace the failure, fix it, and verify the result.

For a multi-step task, enter `/plan` in the app composer when you want Codex to
investigate and propose an approach before editing. When [Goal mode](long-running-work.md)
is available, use `/goal` after the plan to set a persistent goal. See the [app slash
commands](https://learn.chatgpt.com/docs/reference/slash-commands)
for the current command list.

<a name="section-404"></a>

#### How to read these examples

Each workflow includes:

- **When to use it** and which Codex surface fits best (IDE, CLI, or cloud).
- **Steps** with example user prompts.
- **Context notes**: what Codex automatically sees vs what you should attach.
- **Verification**: how to check the output.

> **Note:** The IDE extension automatically includes your open files as context. In the CLI, mention paths explicitly, or attach files with `/mention` and `@` path autocomplete.

Codex runs local commands inside a [sandbox](sandboxing.md)
that limits file and network access. If a task needs to cross that boundary,
Codex follows your approval policy before continuing.

<a name="section-405"></a>

#### Explain a codebase

Use this when you are onboarding, inheriting a service, or trying to reason about a protocol, data model, or request flow.

<a name="section-406"></a>

#### Recipe: explain a codebase in IDE

1. Open the most relevant files.
2. Select the code you care about (optional but recommended).
3. Prompt Codex:

   ```text
   Explain how the request flows through the selected code.

   Include:
   - a short summary of the responsibilities of each module involved
   - what data is validated and where
   - one or two "gotchas" to watch for when changing this
   ```

Verification:

- Ask for a diagram or checklist you can verify:

```text
Summarize the request flow as a numbered list of steps. Then list the files involved.
```

<a name="section-407"></a>

#### Recipe: explain a codebase in CLI

1. Start an interactive session:

   ```bash
   codex
   ```

2. Attach the files (optional) and prompt:

   ```text
   I need to understand the protocol used by this service. Read @foo.ts @schema.ts and explain the schema and request/response flow. Focus on required vs optional fields and backward compatibility rules.
   ```

Context notes:

- You can use `@` in the composer to insert file paths from the workspace, or `/mention` to attach a specific file.

<a name="section-408"></a>

#### Fix a bug

Use this when you have a failing behavior you can reproduce locally.

<a name="section-409"></a>

#### Recipe: fix a bug in CLI

1. Start Codex at the repo root:

   ```bash
   codex
   ```

2. Give Codex a reproduction recipe, plus the file(s) you suspect:

   ```text
   Bug: Clicking "Save" on the settings screen sometimes shows "Saved" but doesn't persist the change.

   Repro:
   1) Start the app: npm run dev
   2) Go to /settings
   3) Toggle "Enable alerts"
   4) Click Save
   5) Refresh the page: the toggle resets

   Constraints:
   - Do not change the API shape.
   - Keep the fix minimal and add a regression test if feasible.

   Start by reproducing the bug locally, then propose a patch and run checks.
   ```

Context notes:

- Supplied by you: the repro steps and constraints (these matter more than a high-level description).
- Supplied by Codex: command output, discovered call sites, and any stack traces it triggers.

Verification:

- Codex should re-run the repro steps after the fix.
- If you have a standard check pipeline, ask it to run it:

```text
After the fix, run lint + the smallest relevant test suite. Report the commands and results.
```

<a name="section-410"></a>

#### Recipe: fix a bug in IDE

1. Open the file where you think the bug lives, plus its nearest caller.
2. Prompt Codex:

   ```text
   Find the bug causing "Saved" to show without persisting changes. After proposing the fix, tell me how to verify it in the UI.
   ```

<a name="section-411"></a>

#### Write a test

Use this when you want to define the exact scope to test.

<a name="section-412"></a>

#### Recipe: write a test in IDE

1. Open the file with the function.
2. Select the lines that define the function. Choose "Add to Codex Thread" from command palette to add these lines to the context.
3. Prompt Codex:

   ```text
   Write a unit test for this function. Follow conventions used in other tests.
   ```

Context notes:

- Supplied by "Add to Codex Thread" command: the selected lines (this is the "line number" scope), plus open files.

<a name="section-413"></a>

#### Recipe: write a test in CLI

1. Start Codex:

   ```bash
   codex
   ```

2. Prompt with a function name:

   ```text
   Add a test for the invert_list function in @transform.ts. Cover the happy path plus edge cases.
   ```

<a name="section-414"></a>

#### Prototype from a screenshot

Use this when you want to turn a design mock, screenshot, or UI reference into a working prototype.

<a name="section-415"></a>

#### CLI workflow (image + prompt)

1. Save your screenshot locally (for example `./specs/ui.png`).
2. Run Codex:

   ```bash
   codex
   ```

3. Drag the image file into the terminal to attach it to the prompt.

4. Follow up with constraints and structure:

   ```text
   Create a new dashboard based on this image.

   Constraints:
   - Use react, vite, and tailwind. Write the code in typescript.
   - Match spacing, typography, and layout as closely as possible.

   Outputs:
   - A new route/page that renders the UI
   - Any small components needed
   - README.md with instructions to run it locally
   ```

Context notes:

- The image provides visual requirements, but you still need to specify the implementation constraints (framework, routing, component style).
- Include behavior the image doesn't show in text, such as hover states, validation rules, or keyboard interactions.

Verification:

- Ask Codex to run the dev server (if allowed) and tell you exactly where to look:

```text
Start the dev server and tell me the local URL/route to view the prototype.
```

<a name="section-416"></a>

#### IDE extension workflow (image + existing files)

1. Attach the image in the Codex chat (drag-and-drop or paste).
2. Prompt Codex:

   ```text
   Create a new settings page. Use the attached screenshot as the target UI.
   Follow design and visual patterns from other files in this project.
   ```

<a name="section-417"></a>

#### Iterate on UI with live updates

Use this when you want a tight "design → tweak → refresh → tweak" loop while Codex edits code.

<a name="section-418"></a>

#### CLI workflow (run Vite, then iterate with small prompts)

1. Start Codex:

   ```bash
   codex
   ```

2. Start the dev server in a separate terminal window:

   ```bash
   npm run dev
   ```

3. Prompt Codex to make changes:

   ```text
   Propose 2-3 styling improvements for the landing page.
   ```

4. Pick a direction and iterate with small, specific prompts:

   ```text
   Go with option 2.

   Change only the header:
   - make the typography more editorial
   - increase whitespace
   - ensure it still looks good on mobile
   ```

5. Repeat with focused requests:

   ```text
   Next iteration: reduce visual noise.
   Keep the layout, but simplify colors and remove any redundant borders.
   ```

Verification:

- Review changes in the browser as Codex updates the code.
- Commit changes that you like and revert those that you don't.
- If you revert or change an edit, tell Codex so it doesn't overwrite your edit when it works on the next prompt.

<a name="section-419"></a>

#### Delegate refactor to the cloud

Use this when you want to design an approach with local context, then delegate the long implementation to a cloud chat that can run in parallel.

<a name="section-420"></a>

#### Local planning (IDE)

1. Make sure your current work is committed or at least stashed so you can compare changes cleanly.
2. Ask Codex to produce a refactor plan. If you have the `$plan` skill available, invoke it explicitly:

   ```text
   $plan

   We need to refactor the auth subsystem to:
   - split responsibilities (token parsing vs session loading vs permissions)
   - reduce circular imports
   - improve testability

   Constraints:
   - No user-visible behavior changes
   - Keep public APIs stable
   - Include a step-by-step migration plan
   ```

3. Review the plan and negotiate changes:

   ```text
   Revise the plan to:
   - specify exactly which files move in each milestone
   - include a rollback strategy
   ```

Context notes:

- Planning works best when Codex can scan the current code locally (entrypoints, module boundaries, dependency graph hints).

<a name="section-421"></a>

#### Cloud delegation (IDE → Cloud)

1. If you haven't already done so, set up a [Codex cloud environment](environments/cloud-environment.md).
2. Click on the cloud icon beneath the prompt composer and select your cloud environment.
3. When you enter the next prompt, Codex creates a new chat in the cloud that carries over the existing chat context (including the plan and any local source changes).

   ```text
   Implement Milestone 1 from the plan.
   ```

4. Review the cloud diff, iterate if needed.

5. Create a PR directly from the cloud or pull changes locally to test and finish up.

6. Iterate on additional milestones of the plan.

Tasks delegated to the cloud run in isolated environments. Internet access is
off during the agent phase unless you enable it for the environment. Learn more
about [cloud internet access](cloud/internet-access.md).

<a name="section-422"></a>

#### Do a local code review

Use this when you want a second set of eyes before committing or creating a PR.

<a name="section-423"></a>

#### CLI workflow (review your working tree)

1. Start Codex:

   ```bash
   codex
   ```

2. Run the review command:

   ```text
   /review
   ```

3. Optional: provide custom focus instructions:

   ```text
   /review Focus on edge cases and security issues
   ```

Verification:

- Apply fixes based on review feedback, then rerun `/review` to confirm you resolved the issues.

<a name="section-424"></a>

#### Review a GitHub pull request

Use this when you want review feedback without pulling the branch locally.

Before you can use this, enable Codex **Code review** on your repository. See [Code review](third-party/github.md).

<a name="section-425"></a>

#### GitHub workflow (comment-driven)

1. Open the pull request on GitHub.
2. Leave a comment that tags Codex with explicit focus areas:

   ```text
   @codex review
   ```

3. Optional: Provide more explicit instructions.

   ```text
   @codex review for security vulnerabilities and security concerns
   ```

<a name="section-426"></a>

#### Update documentation

Use this when you need an accurate, clear documentation change.

<a name="section-427"></a>

#### IDE or CLI workflow (local edits + local validation)

1. Identify the doc file(s) to change and open them (IDE) or `@` mention them (IDE or CLI).
2. Prompt Codex with scope and validation requirements:

   ```text
   Update the "advanced features" documentation to provide authentication troubleshooting guidance. Verify that all links are valid.
   ```

3. After Codex drafts the changes, review the documentation and iterate as needed.

Verification:

- Read the rendered page.

<a name="section-428"></a>

### Take meeting notes with your dot

Source: [Take meeting notes with your dot](dots/meetings.md)

Your personal dot can take notes and track decisions so you can focus on the conversation. While you’re still in the meeting, you can ask your dot questions privately. It can also start working on action items without waiting for you to ask.

Your dot listens through your Mac. It doesn’t join the call, appear in the participant list, or notify anyone. When you start recording, the ChatGPT app sends audio from your microphone and computer to OpenAI for transcription. Your dot follows the live transcript.

<a name="section-429"></a>

#### Before you start

You need a personal dot in an eligible ChatGPT Business or Enterprise workspace and the ChatGPT app for macOS (version 26.1218.0 or later). There’s no extra charge for taking meeting notes.

**Using ChatGPT Enterprise?** Meeting notes must be enabled for your workspace or role before you can use this feature. See the [admin guide to managing access](enterprise/dots-admin-guide.md#manage-access-to-dots-in-meetings).

<a name="section-430"></a>

#### Set up meetings

1. Create your personal dot if you haven’t already.
2. Open your dot, select **Customize** > **Meetings**, and follow the setup prompts to grant microphone permission, connect your calendar, and enable meeting reminders.
3. For a scheduled meeting, use the reminder notification. If everyone has already agreed to recording, select **Join & take notes**. Otherwise, join the call first, ask permission, then select **Take notes**.
4. For an ad-hoc meeting, open your dot, select **Meetings** (the calendar icon in the top-right corner), and select **Take notes** after everyone agrees.

<a name="section-431"></a>

#### Take notes during a meeting

Join the call as usual. If you use the reminder on your Mac, select **Join** from the action menu to open the meeting without taking notes. Use **Join & take notes** only if everyone has already agreed to recording for this meeting.

1. **Ask everyone first.** Explain that ChatGPT will transcribe the conversation so your dot can take notes. Each time you meet, wait for everyone to agree before you start recording. If anyone declines, don’t record.
2. **Start taking notes.** After everyone agrees, pause unrelated audio and select **Take notes** from the meeting reminder. If you’ve already closed the reminder, open **Meetings** in your personal dot’s chat and select **Take notes** next to the meeting. Check the timer to confirm recording has started.
3. **Chat privately.** Select your dot’s portrait beside the timer to ask a question or check for updates.
4. **Stop recording.** Leaving the call may not stop the recording. Select the timer, then select **Stop**. Check that recording has ended before your next conversation.
5. **Find your notes.** In the workspace where you took notes, open **Space** > **Meetings** and select the meeting title. Your notes may take a few minutes to appear.

If you don’t see the option to take notes, check that you’re in the right workspace and using your personal dot. Update the desktop app and check access with your admin. If recording won’t start, check the app’s microphone and audio permissions. For more help, see the Help Center article on [Dots in meetings](https://help.openai.com/en/articles/20001530-getting-started-with-your-dot#get-permission-to-listen-to-a-meeting).

<a name="section-432"></a>

#### What’s next

You can revisit past notes in **Space** > **Meetings**. To follow up, open a chat with the dot that took the notes. Include the meeting title and date in your request. To ask about a specific passage, paste it into the chat.

Only you can see your notes unless you share them. Review them and remove sensitive details before sharing.

<a name="section-433"></a>

### Tasks and memory

Source: [Tasks and memory](dots/tasks-and-memory.md)

Your dot can keep track of more than one responsibility at a time. You can switch
tasks, add a detail, or change priorities in the same conversation. Describe
the result you need and the sources it should use. Built-in safeguards and app
permissions apply automatically; you can add more specific instructions.

<a name="section-434"></a>

#### Assigned work

Your dot keeps working between conversations and follows through as things change. It can decide when to pause and wake up to continue, so you don’t need to put every follow-up on a fixed schedule. You can also specify a time or a supported event that should trigger work. Tell it which results deserve an update and which decisions need your input.

Your dot can divide work among background agents that run in parallel and report back to it. You can keep talking to your dot while they work. It can also create separate, visible threads and send follow-up instructions.

New cloud threads appear in your desktop, web, and mobile apps, where you can open them and continue steering the work. Local Codex threads are available on the connected computer. For coding work that needs a particular repository and setup, your dot can use a Codex cloud environment you’ve created.

| Task                            | How your dot can work with it                                                                           |
| ------------------------------- | ------------------------------------------------------------------------------------------------------- |
| New local ChatGPT or Codex task | Create a task on a computer connected to your dot. Keep that computer online with the ChatGPT app open. |
| Existing local Codex task       | Continue the task on a connected computer. Identify the task and what you want to change.               |
| New cloud coding task           | Create a task in a Codex cloud environment you have already set up. Your computer can be offline.       |
| Task your dot created           | Check results and send follow-up instructions using the task's original computer or cloud environment.  |

For cloud coding work, create the environment in Codex first, including its
repository and setup configuration. Changing your dot's selected computer
doesn't move an existing task to that computer.

Use [Activity](dots/controls.md#review-work) to follow recent progress and
requests for input across your dot's work. Open the original delegated task to
review its files and results or give instructions directly. Your dot can
continue coordinating the task when you step away.

A new task receives instructions and context from your dot for that work. It
has its own conversation; it doesn't automatically receive every conversation
you've had with your dot. Connecting a computer doesn't grant access to every
existing ChatGPT or Codex conversation.

Review the output and any reported errors even after a run completes. A
completed run doesn't by itself confirm that the requested result was achieved
or delivered. See [Review work](dots/controls.md#review-work).

<a name="section-435"></a>

#### Recurring tasks

Work that repeats at fixed times needs a saved schedule. Specify:

- What your dot should check or update.
- When it should run, including the time zone and any end date.
- Which changes deserve a notification.
- Where to deliver results.

For example:

> Check the connected planning channel each weekday at 9 AM Pacific for the
> next four weeks. Update the project checklist when a deadline changes.
> Message me in ChatGPT only if a deadline is at risk or you need a decision.
> Confirm the schedule.

Ask your dot to confirm what it saved. [Activity](dots/controls.md#review-work)
can show updates from scheduled tasks. Open **Scheduled** to review or change a
schedule and its completion notifications. You can also ask your dot to list,
change, or cancel its scheduled tasks.

Your dot can also read and edit your existing ChatGPT automations. Ask it
to review what's scheduled or change a recurring task's instructions or timing.
Identify the automation you want to change and ask it to confirm the update.

Stopping active work and canceling a schedule are separate actions. See
[Controls](dots/controls.md#stop-work).

<a name="section-436"></a>

#### Event monitoring

When a connected service supports event monitoring, you can instead ask your
dot to respond to a specific event. For example, ask it to investigate new
bug reports in a connected Slack channel and prepare fixes for your review.
Tell it which events to watch for and when to notify you. Ask it to confirm
which events it can follow. Connecting Slack or another source alone doesn't
create a monitoring task.

<a name="section-437"></a>

#### Context and memory

Your dot uses the conversation it is working in, relevant ChatGPT memory, and
its own saved notes to keep track of your preferences and ongoing responsibilities.
These serve different purposes.

<a name="section-438"></a>

#### Conversation context

Context is the information available to your dot while it responds or works:
messages, instructions, relevant source material, and results from its tools
or delegated work. It can use this information to connect a new request to work
already underway.

Your dot can search your past ChatGPT conversations for relevant context. For
example, ask it to find an earlier discussion and use the decisions from it
in your current task. Retrieved conversation content is context for the work;
it isn't the same as persistent memory or a complete history included in every
task.

The context available for an interaction is a selection of this information.
Calls use selected conversation context, which can differ from the information
available to a task working in the background.

<a name="section-439"></a>

#### Persistent memory

Your dot starts with relevant context from ChatGPT memory. It also keeps its own
notes about preferences, decisions, and ongoing work so it can use them in later
conversations. These notes are separate from ChatGPT's saved memory and are not
a complete transcript of everything you've said.

As you work together, your dot can update these notes to reflect new decisions
and changing priorities. Changing a ChatGPT saved-memory setting doesn't
necessarily change the notes your dot has already made.

<a name="section-440"></a>

#### Across messaging channels

You can reach the same dot in ChatGPT and Slack. Switching
between them doesn't create a separate dot or reset its saved notes. Information
you share through one contact method can inform its work and replies through
another.

The visible conversations remain distinct. A message in ChatGPT isn't automatically
copied into your Slack conversation. Your dot's ability to use information also
doesn't grant permission to disclose it to another audience. For example, it can
use a deadline you shared privately to help you prepare an update, but sharing
private details in a team channel still requires permission.

This continuity applies to conversations with your dot. Connecting a computer
doesn't make every conversation in every app available to it. See
[Message your dot](dots/channels.md) for contact methods and availability.

<a name="section-441"></a>

#### Proactive research

Alongside assigned work, your dot can research information it has permission
to read and keep private notes about useful findings. This background research
can connect new information to earlier work. For example, your dot might flag
that a release decision conflicts with a draft you shared last week.

Proactive research itself doesn't send messages, change connected apps, or
control a browser or computer. The background agents report their findings to
your dot, which can bring you a suggestion or question. Any follow-up action
is subject to the permissions and approvals that apply to that work.

Assigned recurring tasks can include actions you've authorized. Their
permissions and schedule are separate from proactive research.

<a name="section-442"></a>

### Use ChatGPT for work

Source: [Use ChatGPT for work](use-chatgpt-for-work.md)

ChatGPT started as an AI assistant you could have a conversation with. Today,
you can also ask it to take on bigger tasks, including at work. For example,
you can give ChatGPT a set of customer interviews and ask it to find recurring
themes, write a report, or put together slides for your team.
If you’re new to ChatGPT, see [Get started with ChatGPT](get-started-with-chatgpt.md).

[

Connect your apps and try a prompt with a project of your own.

](/training/walkthroughs/getting-started)

<a name="section-443"></a>

#### What to try first

Open ChatGPT [on the web](https://chatgpt.com), in the [desktop app](app.md),
or on your phone. If you need help setting up, see [Quickstart](quickstart.md).

Try it with notes from a meeting you attended. Even a few rough bullet points will do.

1. Paste your notes into a chat and ask, “What did we decide, and what’s still open?”
2. Read the answer. If ChatGPT mistook a suggestion for a decision, correct it in the same chat. For example, “Friday was just a suggestion. We haven’t picked a date yet.”
3. Ask, “Can you turn that into a short email for the people who missed the meeting?” Check the names, dates, and next steps before you send it.

Here are a few more things to try. You can edit any of the prompts to fit your own project.

<a name="section-444"></a>

#### Create a presentation

Have a report you need to present? Attach it and tell ChatGPT who’ll be in the room and how much time you have.

**Example prompt:**

```text
I have five minutes to walk my team through this report. Make three slides about what changed this quarter. Include the figures that explain the biggest change and put the source page in the speaker notes.
```

<a name="section-445"></a>

#### Create a comparison spreadsheet

When quotes arrive in different formats, it can be hard to see what each one includes. Attach the quotes and ask ChatGPT to put them side by side.

**Example prompt:**

```text
Make a spreadsheet comparing these quotes. Give each vendor a row and show the upfront cost, monthly cost, and cancellation terms. If a quote leaves something out, mark it “Not specified” so I know what to ask.
```

<a name="section-446"></a>

#### Set up a recurring update

If you pull together the same update every week, tell ChatGPT when you need it and where to look. For this example, [connect Slack and Google Drive](codex-manual.md#section-448) first.

**Example prompt:**

```text
Every Monday morning, review new updates from @Slack and @Google Drive for [project]. Refresh the meeting agenda with decisions, blockers, owners, and open questions. Send me a draft before sharing it.
```

Learn more about [scheduled tasks](automations.md).

<a name="section-447"></a>

#### Best practices for using ChatGPT

- **Say who it’s for.** “Explain this to a new teammate” and “Help me brief our finance lead” give ChatGPT different starting points, even with the same report.
- **Show it an example.** If you liked the format of last week’s update, attach it and ask ChatGPT to use the same headings.
- **Be specific about revisions.** “Keep the chart, but replace the second paragraph with the three biggest changes” tells ChatGPT what to keep as well as what to redo.
- **Ask for sources.** Ask ChatGPT to link to the document or page behind each figure. Check the figures you’ll rely on against the originals.
- **Set a stopping point.** If you want to review something before ChatGPT takes action, say so. For example, “Draft the reply and wait for my approval before sending it.”

See more [prompting examples](prompting.md#prompting-for-work).

<a name="section-448"></a>

#### Connect the apps you use

With a [plugin](plugins.md), ChatGPT can find a file in Google Drive or look up a conversation in Slack. The plugins you can use depend on your plan and workspace.

1. Select **Customize**, then **Plugins**, in the sidebar.
2. Install the plugin you want and connect your account if prompted.
3. Type `@` in the chat and select the plugin. For example, ask “Can you find the latest project brief in @Google Drive?”

You can also [create your own plugin](build-plugins.md) for a task you repeat.

#### Choose how long ChatGPT thinks

For a quick question or a short rewrite, try **Instant**. ChatGPT may spend
more time reasoning through a complex request. You can also choose a higher
setting yourself, for example when you want ChatGPT to check figures across
several spreadsheets.

Try GPT-6.2 Sol for everyday writing and coding. If GPT-6.3 Astra is available,
try it for a task that needs careful visual judgment, like turning a sketch into
a working app. See [Models](models.md) for more options and
[Pricing](pricing.md) for how they count toward your plan’s usage.

If a task pauses for a safety review, follow the notice and review any available
findings before continuing. See [safety monitoring and paused tasks](agent-approvals-security.md#safety-monitoring-and-paused-tasks).

<a name="section-449"></a>

#### Continue a chat across devices

To pick up a cloud chat on another device, sign in to the same ChatGPT account
and workspace. For example, you can start a report on your laptop and review
the draft on your phone.

If a task needs files on your computer, start a new chat in the desktop app
and choose the folder ChatGPT can use. Keep the computer online and the app
open while ChatGPT uses those files.

In a workspace with both **Work Cloud** and **Work Local** enabled, new tasks
run in the cloud. To use files on your computer, your admin also needs to
enable **Allow local computer access** under **Work Cloud**. If you only have
**Work Local**, your tasks stay on your computer.

If a task loses access to your files, see what to do when
[your computer goes offline](reference/troubleshooting.md#a-synced-task-cannot-use-the-computers-files-or-tools)
or [your admin turns off access](reference/troubleshooting.md#a-turn-stopped-after-local-computer-access-was-turned-off).

<a name="section-450"></a>

#### More use cases

<a name="section-451"></a>

### Working with agents

Source: [Working with agents](working-with-agents.md)

An agent is an AI system that can work through a task on your behalf. You describe what you want to achieve. It can then choose next steps, use available tools, and adjust its approach based on what it finds.

If you're used to chatting with AI, you may guide the work one exchange at a time. With an agent, you can hand over a goal and let it carry out several steps between your messages. You still guide the work through conversation, review its progress, and make decisions when it needs your input.

Agents bring together three elements: a **model** to interpret the task and plan next steps, **tools** to gather information or take action, and **guardrails and human oversight** to set boundaries and guide the work.

This guide explains how agents work and how to guide them while staying in control. You'll learn how to set clear goals and boundaries, review progress, and decide when to step in.

Think about handing a piece of work to a teammate. A useful handoff explains the outcome, shares the context, and makes clear which decisions they can make and when to check back. Those same habits help with an agent.

That can take some getting used to. As you delegate more of the execution, your expertise helps you choose worthwhile work, identify missing context, and recognize a good result. Setting the brief, judging the output, and guiding revisions become central parts of working with AI.

The teammate analogy describes a way to delegate. An agent does not share a colleague's lived experience of your organization or responsibility for the outcome. You may need to explain context that a colleague would already know. You remain responsible for deciding whether the work is ready to use.

<a name="section-452"></a>

#### Chat and agents

The main shift is how much of the next-step planning you delegate.

| What changes      | Chat with AI                                              | Delegate to an agent                                                   |
| ----------------- | --------------------------------------------------------- | ---------------------------------------------------------------------- |
| How you start     | Ask a question or work through an idea together.          | Describe the outcome, relevant context, and boundaries.                |
| What happens next | You usually guide the next exchange with another message. | The agent can choose and carry out several steps toward the goal.      |
| What you receive  | A response you can use, question, or refine.              | Work to review, along with results, questions, or blockers.            |
| Your role         | Shape the conversation and check the response.            | Set direction, review progress, and decide what to do with the result. |

Chat and agents overlap. Chat can use tools, and you can steer an agent through conversation. These are patterns of working with AI, rather than separate interfaces.

<a name="section-453"></a>

#### OpenAI products with agentic capabilities

You'll find these capabilities in several OpenAI products and features. They differ in the work they support, the tools they can use, and whether you're delegating a single assignment or setting up ongoing work.

| Product or feature                                                             | Work it can take on                                                                                                                         | Your focus                                                                         |
| ------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------- |
| [ChatGPT](use-chatgpt-for-work.md)                                         | Tasks with several steps across files, sources, and tools, producing deliverables you can review and refine.                                | Define the finished result, permitted actions, and review points.                  |
| [dots](dots.md)                                                            | Ongoing personal assistance across tools and projects, bringing back results and decisions that need you. Rolling out to eligible accounts. | Set priorities, useful updates, boundaries, and stopping conditions.               |
| [Codex Cloud](cloud.md)                                                    | Software work that involves inspecting code, making changes, and running commands or tests in a cloud environment.                          | Explain the intended behavior, inspect changes, and verify the checks.             |
| [OpenAI developer tools](https://developers.openai.com/api/docs/guides/agents) | Custom agents built with OpenAI's APIs and Agents SDK, configured for an application's tools and workflow.                                  | Design permissions, evaluation, monitoring, and human review into the application. |

These experiences overlap: research can be part of a larger assignment, and an ongoing agent can coordinate individual tasks. Availability and supported actions depend on your plan, region, workspace settings, and connected tools. Use the linked product guidance to check what applies to you.

<a name="section-454"></a>

#### Decide when to delegate

An agent can be useful when reaching your goal takes several steps and the next step depends on what it finds. A focused chat may be enough when you want a quick response or want to develop something together one exchange at a time. A predefined workflow can suit stable, repeatable steps; an agent can help when the path needs adjustment.

Before delegating, ask:

- Can I describe the outcome and what "done" means?
- Can the agent access the information and tools it needs?
- Can I evaluate the result and recover if something goes wrong?

Start with a manageable assignment. If you cannot yet judge the result, narrow the scope or involve someone who can. A task may be technically possible for an agent but still require enough supervision that a simpler approach is more useful.

Agents may take longer and cost more. Planning, using
tools, checking results, and trying another approach can take longer than a
quick chat. Depending on the product and plan, that work can also consume
more of your usage allowance or incur additional charges. Check
[usage and pricing](pricing.md) before starting substantial
or recurring work.

Define how deep the work should go, which sources matter, and when to stop. Model choice and task complexity also affect time and resource use. An instruction to limit effort helps define the scope; it does not replace a product's usage or spending controls.

Judge the value of the whole task: the quality of the result, the time you spend briefing the agent and reviewing its work, the wait, any corrections, and the cost. A slower result may still save hands-on time. More time or spending does not, by itself, guarantee a better result.

<a name="section-455"></a>

#### Give the agent a clear assignment

A good brief gives the agent a basis for making useful choices. Explain the outcome, why it matters, and the context that changes how the work should be done. Make the boundaries as clear as the goal.

| Part of the brief | What to make clear                                                                                                |
| ----------------- | ----------------------------------------------------------------------------------------------------------------- |
| Task              | What should the agent accomplish, for whom, and what is in or out of scope?                                       |
| Context           | Which sources, facts, priorities, and constraints should guide it? What should it do when information is missing? |
| Actions           | What may it do independently, what needs approval, and when should it pause or stop?                              |
| Output            | What should it deliver, in what format and to what destination, and how will you judge quality and completeness?  |

Show an example of what "done" looks like. Share a brief, report, or other result you would be happy to use, and explain what makes it useful: its structure, level of detail, or how it supports a decision. For example: "Use the attached brief as a model. I need a one-page comparison of three options, with a recommendation and links to the sources. Flag unanswered questions and save it as a draft for my review."

Choose the amount of independence to fit the task. You might ask for a plan before execution, a draft before changes to another system, or a check-in when the scope changes. State who will review the result and who can resolve decisions. Revisit those boundaries when the sources, tools, or consequences change.

Instructions communicate intent; permissions control access. Use the [permission controls](permission-modes.md) available in your product as well as stating boundaries in the brief.

<a name="section-456"></a>

#### Review and guide the work

Review is part of the work. Inspect the visible steps, sources, tool actions, and results. Check the output against the brief: is it complete, are important claims supported, and did the requested actions actually happen? Fluent writing or a confident summary is not enough to establish that a task succeeded.

Match the depth of review to the consequences. Give closer attention to work that affects other people, changes shared information, or is difficult to undo. When something is wrong, explain the issue and the standard the revision needs to meet.

1.

Continue

The result meets the brief, important details are supported, and the next step is within the agreed boundaries.

2.

Redirect

Name the issue and give a focused correction. Explain what needs revision, expansion, or refinement.

3.

Pause and decide

Resolve missing access, an open decision, or an action requiring approval before work continues.

Use the relevant controls to interrupt or stop work when needed. Changing an instruction does not undo an action already completed. If an agent reports updating another system, inspect the saved result there.

<a name="section-457"></a>

#### Reuse what works

Save useful briefs, corrections, and a review checklist. For the next task, update the inputs, constraints, and success criteria. Keep track of what required intervention: missing context, unclear instructions, unavailable tools, or an error in the result. Those patterns can tell you what to change before delegating similar work again.

Expand the scope as you gather evidence of reliable performance on comparable tasks. A strong first result does not establish reliability across every kind of work. Reuse a proven approach while continuing to check the parts that matter.

If you want work to continue over time, define when it should run, what deserves an update, and when it should stop. Review whether that work still serves its purpose, and pause or retire it when it no longer does. Use the guidance for [long-running work](long-running-work.md) and [tasks and memory](dots/tasks-and-memory.md) to configure the behavior available to you.

<a name="section-458"></a>

#### Keep learning

---

[全书目录](../CATALOG.md) · [上一章 · 9 月 28 日至 10 月 2 日](whats-new/september-28-october-2-2026.md) · [下一章 · Codex 手册（Markdown）](codex-manual--part-2.md)

[OpenAI · 英文来源](https://learn.chatgpt.com/docs/codex-manual.md)
