# Use ftdb from one prompt

Approved: 2026-12-27

**Motivation:** the project is a process and a broker list. Scripts and copied files made it look harder than it is.
**Goal:** one pasted prompt starts the guide, and the repo holds no code and no duplicate files.
**Usability:** people paste the prompt from the README. If their app can't open links, they paste the guide.

## Decisions

- One broker list per country, inside the skill, with the brokers to do first at the top.
- `SKILL.md` gives full web links as well as file paths, so it works from a link or installed.
- Removed the Python scripts, local database, paste-in file and zip. There is nothing left to build.
- MIT licence.

## Acceptance criteria

- [x] All 447 brokers are kept, with no details changed (29 AU, 418 US).
- [x] The 15 AU and 14 US "do first" brokers are at the top, in the same order as before.
- [x] Every file link in `SKILL.md` and the README points to a file in the repo.
- [x] A fresh agent given only the skill folder finds the right first brokers and links.
- [ ] After merge: the README prompt works in ChatGPT, Claude, Gemini and Grok, or the app says it can't open the link.

## Deviations

- The practice run found gaps in the guide: no path without a phone number, form services on other sites, and unclear statuses. Fixed the wording and added a "no record found" status.
