"""Make the files people download. For helpers only: people who use ftdb don't need this.

It writes the short broker lists inside the skill, start-here.txt and downloads/ftdb.zip.
"""
import csv
import re
import zipfile
from pathlib import Path

here = Path(__file__).parent
skill = here / "skill" / "ftdb"
refs = skill / "references"

# The short lists, in the order to do them. Names must match data/brokers.csv.
AU = {
    "Look-up sites (check these first)": ["Person Lookup", "Reverse Australia"],
    "Companies that sell or rent data (you can't check these)": [
        "iD4me", "Experian Australia (includes illion)", "Equifax Australia (marketing)", "smrtr", "Conexum",
        "Data Solutions Australia", "List Factory", "Lead Lists", "WINR Data", "Acxiom Australia",
        "LiveRamp Australia", "Cotality (was CoreLogic, RP Data)", "Thryv Data (was Sensis)",
    ],
}
US = {
    "People-search sites (check these first)": [
        "Spokeo", "Whitepages", "BeenVerified", "Intelius", "TruePeopleSearch", "FastPeopleSearch",
        "Radaris", "People Finders", "That\u2019s Them", "US Phonebook",
    ],
    "Big data companies (you can't check these)": ["Acxiom", "LexisNexis/Accurint", "Data Axle", "Epsilon"],
}
AU_INTRO = """# Australia

Good to know:

- Australian law gives no general right to have your data deleted. People can ask a company to stop direct marketing, say where it got their data, and show what it holds. Many companies will remove you anyway.
- Opting out of Experian or Equifax marketing does not change a credit file.
- For fewer sales calls, also add the phone number to the free Do Not Call Register: https://www.donotcall.gov.au
- For a listing in the White Pages, the person asks their phone company for a silent (unlisted) number.
"""
US_INTRO = """# United States

Good to know:

- **California:** start with DROP. It is a free state service that sends one delete request to all registered data brokers: https://consumer.drop.privacy.ca.gov. The person must prove they live in California. Then do the people-search sites below.
- Rights depend on the state. Most people-search sites take anyone out who asks.
- Many people-search sites send an email to confirm. The request does not count until the person confirms it.
"""

rows = {(r["market"], r["name"]): r for r in csv.DictReader(open(here / "data" / "brokers.csv", newline="", encoding="utf-8"))}


def entry(number, row):
    out = [f"### {number}. {row['name']}"]
    if row["opt_out_url"]:
        out.append(f"- Link: {row['opt_out_url']}")
    if row["privacy_email"]:
        out.append(f"- Email: {row['privacy_email']}")
    how = {"form": "form", "captcha_form": "form with a captcha", "email": "email"}[row["method"]]
    out.append(f"- How: {how}")
    if row["notes"]:
        out.append(f"- Note: {row['notes']}")
    out.append("- Details last checked: " + (row["last_checked"] or "not checked yet, so look closely at the page first"))
    return "\n".join(out)


def short_list(market, intro, groups):
    parts, n = [intro], 0
    for title, names in groups.items():
        parts.append(f"## {title}\n")
        for name in names:
            n += 1
            parts.append(entry(n, rows[(market, name)]) + "\n")
    return "\n".join(parts)


(refs / "australia.md").write_text(short_list("AU", AU_INTRO, AU), encoding="utf-8")
(refs / "us.md").write_text(short_list("US", US_INTRO, US), encoding="utf-8")

# One file to paste or attach in any AI app.
body = re.sub(r"\A---\n.*?\n---\n", "", (skill / "SKILL.md").read_text(encoding="utf-8"), flags=re.S).strip()
names = {"australia": "Australia", "us": "United States", "emails": "Emails", "replies": "What a broker's reply means"}
for key, title in names.items():
    body = body.replace(f"`references/{key}.md`", f'the "{title}" part below')
chunks = ["Please help me get my personal details off data broker lists. Follow the guide below. Start with Step 1 now.", body]
chunks += [(refs / f"{key}.md").read_text(encoding="utf-8").strip() for key in names]
(here / "start-here.txt").write_text("\n\n---\n\n".join(chunks) + "\n", encoding="utf-8")

(here / "downloads").mkdir(exist_ok=True)
with zipfile.ZipFile(here / "downloads" / "ftdb.zip", "w", zipfile.ZIP_DEFLATED) as z:
    for path in sorted(skill.rglob("*.md")):
        info = zipfile.ZipInfo("ftdb/" + path.relative_to(skill).as_posix(), (2026, 1, 1, 0, 0, 0))
        info.compress_type = zipfile.ZIP_DEFLATED
        z.writestr(info, path.read_bytes())
print("Made start-here.txt and downloads/ftdb.zip")
