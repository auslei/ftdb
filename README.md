# ftdb

Get your personal details off data broker lists, for free, with the AI app you already use.

Data brokers collect your name, phone number, address and habits, then sell them. You can ask them to stop, but there are many of them and each one is slow and boring. This lets your AI do the boring part.

It works for **Australia** and the **United States**.

## Start here (any AI app)

1. Open [start-here.txt](start-here.txt) and copy all of it.
2. Paste it into ChatGPT, Claude, Gemini or Grok, and press send.
3. Answer its questions. It does the rest with you, a few brokers at a time.

You don't need to install anything or know how to code.

## What your AI can do for you

| Your app can... | What happens |
|---|---|
| Use a web browser | It fills in the forms. You do any "prove you are human" checks |
| Connect to your email | It writes the emails for you to check and send |
| Only chat | It gives you each link and the words to paste |

What you get depends on your app, your plan and your country.

## If your app has skills

Some apps let you add a skill, so you don't have to paste the guide each time. Download [downloads/ftdb.zip](downloads/ftdb.zip) and add it in your app's skills page. Then say: **"Get me off data broker lists."**

## What it will never do

- Ask for your ID, birth date, passwords or bank details.
- Pay for anything. Opting out is free.
- Send anything before you say yes.
- Get past a "prove you are human" check.
- Tell you that you are deleted when all it knows is what the broker said.

## Your privacy

This project does not collect anything. Your details stay in your chat with your AI app, and go only to the brokers you choose. Your AI company can see what you type, as with any chat.

Please don't post your personal details in this project's issues or comments.

## Good to know

- Some brokers will ignore you or say no. The guide tells you what to do next.
- Your details can come back. Check again every 3 months.
- This is general help, not legal advice.

## Want to help?

Tell us about a broker we missed, or a link that no longer works.

The full list is in `data/brokers.csv`. The short lists people use are chosen in `build.py`. After a change, run `python build.py` to remake the files people download. `init_db.py` loads the full list into a local database, for people who want to track requests that way.

The US list started from [opt-out-manual-2026](https://github.com/thumpersecure/opt-out-manual-2026) (public domain). The Australian list started from the ACCC's March 2024 report on data firms, plus each company's own privacy page.
