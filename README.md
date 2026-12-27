# ftdb

Get your personal details off data broker lists, for free, with the AI app you already use.

It works for **Australia** and the **United States**.

## Before you start: can your app fill in forms?

This works in any AI app, but some can fill in the forms for you. That needs a paid plan, and some setup:

| App | To let it fill in forms |
|---|---|
| Claude | Add the Claude in Chrome extension, then start from its panel in Chrome |
| ChatGPT | Nothing to install, but not every plan or region has it |
| Gemini | Use "Ask Gemini" in Chrome. US and India only |
| Grok | We found no simple way yet |

**[Follow the setup steps for your app](skill/ftdb/references/browser-setup.md)**, or skip this. Without it, your AI gives you each link and the words to paste.

## Start here

Copy this into ChatGPT, Claude, Gemini, Grok or another AI app, and press send:

```text
Help me get my personal details off data broker lists. Open this guide and follow it, starting at Step 1: https://raw.githubusercontent.com/auslei/ftdb/main/skill/ftdb/SKILL.md
If you can't open it, tell me. Don't guess what it says.
```

Then answer its questions. It works through the brokers with you, a few at a time. You don't need to know how to code.

**If your app can't open the link:** open [the guide](skill/ftdb/SKILL.md), press the copy button at the top of the file, and paste it into your chat. Then paste or attach the list for your country: [Australia](skill/ftdb/data/brokers-au.csv) or [United States](skill/ftdb/data/brokers-us.csv). If it asks for another file, you'll find it in [the skill folder](skill/ftdb).

## Why this exists

Data brokers collect your name, phone number, address and habits, then sell them. That is one reason strangers can find your address and sales callers have your number.

You can ask brokers to stop, and it costs nothing. But there are hundreds of them, each has its own form or email address, and many make it slow. Paid services will do it for you, for a fee.

An AI app can do most of the same boring work. It needs two things: a clear process to follow, and a good list of who to contact. This project is those two things, open for anyone to use, check and improve.

## Who it's for

People who already pay for an AI app and aren't technical. If you can copy and paste, you can use this.

That's why there is no code here, on purpose. It is one short prompt, a guide written in plain English, and a list of brokers. You can read all of it before you use it. If you'd like to help, please keep it that way.

## How it works

1. **It asks for a few details:** your name, email, town and state, and your phone number if you want that removed too.
2. **It checks where you are listed,** so you don't give your details to sites that have never heard of you.
3. **It shows you a plan** for up to 5 brokers and waits for your yes.
4. **It makes the requests,** by form or by email.
5. **It keeps track** of who has replied, and tells you what to do next.

### It's semi-automatic: stay nearby

Your AI does most of the boring work, but it will stop and ask for you. Expect to:

- **Say yes to each plan** before anything is sent.
- **Do the "prove you are human" checks** (captchas).
- **Agree to terms or consent boxes** on a broker's form. Read them first. It's your choice, and you can skip that broker.
- **Allow your AI app to use a website,** if the app asks.
- **Click confirmation links** that brokers email to you, or answer a call from the few that verify by phone.
- **Come back later** to check replies. Some brokers take weeks.

How much it can do alone depends on your app and your plan:

| Your app can... | What happens |
|---|---|
| Use a web browser | It fills in the forms. You do any "prove you are human" checks |
| Connect to your email | It writes the emails for you to check and send |
| Only chat | It gives you each link and the words to paste |

## What the guide tells your AI never to do

- Ask for your ID, birth date, passwords or bank details.
- Pay for anything. Opting out is free.
- Send anything before you say yes.
- Get past a "prove you are human" check.
- Tell you that you are deleted when all it knows is what the broker said.

AI apps can make mistakes, so read each plan before you say yes.

## Your privacy

This project does not collect anything. Your details stay in your chat with your AI app, and go only to the brokers you choose. Your AI company can see what you type, as with any chat.

Please don't post your personal details in this project's issues or comments.

## Good to know

- Some brokers will ignore you or say no. The guide tells your AI what to do next.
- Your details can come back. Check again every 3 months.
- Many brokers in the full lists have not been checked by hand yet. The `last_checked` column shows which ones have.
- This is general help, not legal advice.

## Install it as a skill

This is optional. It saves pasting the prompt each time, if your app supports skills.

With a coding agent, such as Claude Code or Codex, say:

```text
Install the skill in the skill/ftdb folder of https://github.com/auslei/ftdb
```

To do it by hand, copy the whole `skill/ftdb` folder into your agent's skills folder. For Claude Code, that is `~/.claude/skills/ftdb`. Then say: **"Get me off data broker lists."**

There is nothing else to install. It is all plain text files, with no code to run.

## What's in here

| File | What it is |
|---|---|
| [SKILL.md](skill/ftdb/SKILL.md) | The process your AI follows |
| [data/](skill/ftdb/data) | The brokers, one list for each country |
| [australia.md](skill/ftdb/references/australia.md), [us.md](skill/ftdb/references/us.md) | What to know in each country |
| [emails.md](skill/ftdb/references/emails.md) | The emails to send |
| [replies.md](skill/ftdb/references/replies.md) | What a broker's reply means, and what to do |
| [browser-setup.md](skill/ftdb/references/browser-setup.md) | How to let each app fill in forms |
| [checking-brokers.md](skill/ftdb/references/checking-brokers.md) | How to check a broker and update the lists |

## Want to help?

The most useful thing is keeping the broker lists right. Tell us about a broker we missed or a link that no longer works, or fix the list yourself by following [checking-brokers.md](skill/ftdb/references/checking-brokers.md). Your AI agent can follow it too.

## Where the lists came from

The US list started from [opt-out-manual-2026](https://github.com/thumpersecure/opt-out-manual-2026) (public domain). The Australian list started from the ACCC's March 2024 report on data firms, plus each company's own privacy page.

## Licence

[MIT](LICENSE). Use it, change it and share it.
