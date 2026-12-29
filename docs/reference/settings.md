# 桌面应用设置

[全书目录](../../CATALOG.md) · [上一章 · 命令与快捷键](commands.md) · [下一章 · 通知](../notifications.md)

<details>
<summary>本章目录</summary>

- [General](#section-14)
- [Profile](#section-15)
- [Keyboard shortcuts](#section-16)
- [Notifications](#section-17)
- [Appearance](#section-18)
- [Pets](#section-19)
- [Browser](#section-20)
- [Computer Use](#section-21)
- [Personalization](#section-22)
- [Suggested prompts](#section-23)
- [Memories](#section-24)
- [Archived chats](#section-25)
- [Keep a chat near your work](#section-26)

</details>

Use the settings panel to personalize the app and manage everyday preferences. Open [Settings](codex://settings)  from the app menu or press

Cmd+, on macOS or Ctrl+, on Windows.

<a name="general"></a>

<a name="section-14"></a>

## General

Choose whether Enter sends prompts, or require Cmd+Enter on macOS or Ctrl+Enter on Windows and Linux for multiline prompts or every prompt. On macOS and Linux, turn on Prevent sleep while running so local chats can continue while you step away. Under Follow-up behavior, choose whether a message sent while ChatGPT works should steer the current run or wait for the next run.

<a name="profile"></a>

<a name="section-15"></a>

## Profile

Use Profile to review activity insights, lifetime tokens, peak tokens, streaks, your longest task, and token activity. You can also update your profile details, such as your picture, display name, and username, and save a profile card with usage highlights. Sharing profile cards is available on consumer ChatGPT plans.

Eligible users can also send Codex invitations from the profile menu. Choose Invite a friend on an eligible personal plan or Invite a coworker in an eligible Business workspace. See [Invite friends and coworkers](https://learn.chatgpt.com/codex/pricing#invite-friends-and-coworkers)  for current rewards, limits, and eligibility.

<a name="keyboard-shortcuts"></a>

<a name="section-16"></a>

## Keyboard shortcuts

Open Keyboard Shortcuts to review commands, change bindings, or reset custom shortcuts to their defaults. Use the search field to find shortcuts by command name, or switch to keystroke search and press a key combination to find the command that uses it.

<a name="notifications"></a>

<a name="section-17"></a>

## Notifications

Choose when turn completion notifications appear, and whether the app should prompt for notification permissions.

<a name="appearance"></a>

<a name="section-18"></a>

## Appearance

In Settings, you can change the app appearance by choosing a base theme, adjusting accent, background, and foreground colors, and changing the UI and code fonts. You can also share your custom theme with friends.

AppearanceThemeUse light, dark, or match your systemLightDarkSystem1const themePreview: ThemeConfig = {2 surface: "sidebar",3 accent: "#2563eb",4 contrast: 42,5};1const themePreview: ThemeConfig = {2 surface: "sidebar-elevated",3 accent: "#0ea5e9",4 contrast: 68,5};Light themeImportCopy themeAaCodexAccent#0285FFBackground#FFFFFFForeground#0D0D0DUI font-apple-system, BlinkMCode fontui-monospace, "SFMoTranslucent sidebarContrast45Dark themeImportCopy themeAaCodexAccent#339CFFBackground#181818Foreground#FFFFFFUI font-apple-system, BlinkMCode fontui-monospace, "SFMoTranslucent sidebarContrast60Use pointer cursorsChange the cursor to a pointer when hovering over interactive elementsUI font sizeAdjust the base size used for the Codex UI14pxCode font sizeAdjust the base size used for code across chats and diffs14pxAppearanceThemeUse light, dark, or match your systemLightDarkSystem1const themePreview: ThemeConfig = {2 surface: "sidebar",3 accent: "#2563eb",4 contrast: 42,5};1const themePreview: ThemeConfig = {2 surface: "sidebar-elevated",3 accent: "#0ea5e9",4 contrast: 68,5};Light themeImportCopy themeAaCatppuccinAccent#8839EFBackground#EFF1F5Foreground#4C4F69UI font-apple-system, BlinkMCode fontui-monospace, "SFMoTranslucent sidebarContrast45Dark themeImportCopy themeAaDraculaAccent#FF79C6Background#282A36Foreground#F8F8F2UI fontInterCode fontui-monospace, "SFMoTranslucent sidebarContrast60Use pointer cursorsChange the cursor to a pointer when hovering over interactive elementsUI font sizeAdjust the base size used for the Codex UI14pxCode font sizeAdjust the base size used for code across chats and diffs14px       

<a name="pets"></a>

<a name="section-19"></a>

## Pets

Pets are optional animated companions for the app. In Settings > Pets, choose a built-in or custom pet, then use `/pet`, Show pet, or Hide pet to control the floating overlay. Choose Mini to keep the chat controls visible without a pet.

See [Pets](https://learn.chatgpt.com/codex/pets?surface=app)  to start chats, use voice, follow activity, or create your own pet.

CodeyI found a tiny loose thread in settings. Want me to tug it?  

<a name="browser"></a>

<a name="section-20"></a>

## Browser

Use these settings to install or enable the bundled Browser plugin, set up the [browser extension](https://learn.chatgpt.com/codex/chrome-extension) , and manage browser permissions. Under Agent permissions, choose default permissions and add exceptions for specific websites. Controls include Browse, Download, and Upload, with options such as Requires approval, Always allow, and Block. Removing a site’s custom permissions resets them to the defaults. Your organization can restrict these controls.

See [Built-in browser](https://learn.chatgpt.com/codex/browser?surface=app)  for browser preview, comment, and Computer Use workflows.

<a name="computer-use"></a>

<a name="section-21"></a>

## Computer Use

Check your Computer Use settings to review desktop-app access and related preferences after setup. On macOS, revoke system-level access by updating Screen Recording or Accessibility permissions in macOS Privacy & Security settings.

<a name="personalization"></a>

<a name="section-22"></a>

## Personalization

Edit your [personal instructions in `AGENTS.md`](https://learn.chatgpt.com/codex/agent-configuration/agents-md)  for the selected machine. Repository instructions can also apply to your chats.

<a name="suggested-prompts"></a>

<a name="section-23"></a>

## Suggested prompts

Use context-aware suggestions to surface follow-ups and tasks you may want to resume when you start or return to ChatGPT.

<a name="memories"></a>

<a name="section-24"></a>

## Memories

In Personalization, turn on Enable Codex memories, where available, to carry useful context from past chats into future work. See [Memories](https://learn.chatgpt.com/codex/customization/memories)  for setup, storage, and controls for individual chats.

<a name="archived-chats"></a>

<a name="section-25"></a>

## Archived chats

The Archived chats section lists archived chats with dates and project context. Use Unarchive to restore a chat.

<a name="keep-a-chat-near-your-work"></a>

<a name="section-26"></a>

## Keep a chat near your work

In the ChatGPT desktop app, pop out an active chat into a separate window and place it next to your browser, editor, or design preview. Turn on Always on top when you want the chat to remain visible while you work in another app.

http://localhost:5173Ask ChatGPTVoxel Snake: Orbit DeckGame over! Press Space or Esc to restart.Score: 0Press Space or Esc to restartAdd 3D voxel snake demo

Quick compile check to ensure the space scene changes didn’t introduce any syntax issues from the tweaks.

Done — I tuned the space scene to be brighter and reduced the asteroid clutter.

Updated:

- main.js

What changed:

- Decreased asteroid/debris count from 42 to 14 with proper spacing (i / 14).
- Brightened the space backdrop (sky texture colors, nebula glow, star opacity/brightness).
- Increased ambient and directional lighting:

  - Ambient: brighter blue tint
  - Directional: higher intensity
  - Point space light: stronger and farther reach

- Increased dust visibility.
- Raised fog brightness by lowering density.

Build check passed ( npm run build ).

Ask for follow-up changes6 SolMedium![](../images/29f92174c1e7dc9ed61f87db.svg)![](../images/2810639c642fcca87c5b4c4a.svg)

---

[全书目录](../../CATALOG.md) · [上一章 · 命令与快捷键](commands.md) · [下一章 · 通知](../notifications.md)

[OpenAI · 英文来源](https://learn.chatgpt.com/docs/reference/settings)
