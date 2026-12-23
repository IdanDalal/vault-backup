---
type: reference
created: 2026-12-23
author: jep
---

# Claude access points, for Sharon's workstation

**Pick: the desktop app for Windows plus the phone app, same account.** Browser as backup. Excel add-in next. Duet later.

| Access point | What it does for Sharon | Catch | Plan | When |
|---|---|---|---|---|
| **Desktop app (Windows)** | One window for chat and for tasks on his own files; Hebrew voice | Hebrew lines that start with an English word may display left to right | Chat Free, file tasks paid | Session 1 |
| **Phone app** | Hebrew voice and dictation, away from the desk | Non-English voice is beta | Free | Session 1 |
| Browser (claude.ai) | Same account, nothing to install | No access to folders on his PC | Free | Backup |
| Excel, Word, PowerPoint, Outlook add-ins | Claude inside the open spreadsheet | Company data; only if he uses Microsoft Excel | Paid | Session 2 |
| Claude in Chrome | Claude clicks and fills in websites for him | Needs trust and rules first | Paid | Session 3 or later |
| Duet | Messages him first: morning brief, drafts, reminders | No Windows app; wants his email and calendar; Hebrew not mentioned | Paid | After session 3 |
| Claude Code | The strongest tool for building things | Built for developers; Hebrew in terminals reported broken on Mac, unknown on Windows | Paid | If he asks to build |

## Confirmed on Anthropic's pages

- **Chat and Cowork (the mode that works on files and multi-step tasks) are becoming one message box** on Pro, Max and Ultra, on web, desktop and phone. The rollout is staged, so Sharon's screen may differ from Idi's. [Source](https://support.claude.com/en/articles/16761823-claude-cowork-and-chat-are-one-claude)
- **Cowork is on paid plans only.** [Source](https://support.claude.com/en/articles/13345190-get-started-with-claude-cowork)
- **Duet is its own app beside the Claude app.** iPhone, Android, Mac and web. Left research preview 2026-12-10. Israel is on the country list; Free plans are excluded. It cannot see files on a Windows PC unless he attaches them. Its background work counts toward the weekly limit. [Help page](https://support.claude.com/en/articles/17631495-get-started-with-claude-duet), [product page](https://claude.com/product/claude-duet)
- **Voice mode lists Hebrew** on phone, desktop and web, all plans, in beta. [Source](https://support.claude.com/en/articles/11101966-use-voice-mode)
- **Dictation lists Hebrew** on iPhone and Android. [Source](https://support.claude.com/en/articles/10065434-use-dictation-on-claude-mobile)
- Live spoken translation covers the voice languages, on phones, from Pro up. [Source](https://support.claude.com/en/articles/19080023-use-live-translation)
- Quick write (dictate into other Windows apps) exists in beta. Its page names no languages, so Hebrew is unknown. [Source](https://support.claude.com/en/articles/18981055)
- Plans and prices: [claude.com/pricing](https://claude.com/pricing). Apps: [claude.com/download](https://claude.com/download)

## Third-party reports only (medium to low confidence)

- Hebrew text on the Windows app: a December 2026 note says Claude now handles most right-to-left text itself, in Chat, Code and the input box. Still broken: lines, lists and tables that begin with an English word. [Source](https://github.com/shraga100/claude-desktop-rtl-patch)
- Users still report problems in an [open issue](https://github.com/anthropics/claude-code/issues/38005) (last comment seen 2026-12-15).
- If his Windows is set to Hebrew, the whole app window may mirror, with the sidebar on the right. [Source](https://github.com/eliranpv11/claude-desktop-rtl)
- A Hebrew menu language: no official page mentions one. Expect English menus and Hebrew conversation.
- **No patches on Sharon's PC.** At least one of the Hebrew fix kits turns off a safety check in the app and re-signs its program file.

## Workaround to test (my inference)

Direction follows the first letter of each line. So one line in his personal instructions should fix most of it:

> כתוב תמיד בעברית, והתחל כל שורה, כל פריט ברשימה וכל תא בטבלה במילה בעברית.
