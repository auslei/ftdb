# How to check a broker

This is for people, and their AI agents, who help keep the broker lists up to date. You don't need it to opt out.

Pick rows with an empty or old `last_checked`, starting with those that have a `do_first` number. For each one:

1. Open `opt_out_url`. If it is empty or broken, look for "Do Not Sell", "Privacy" or "Opt out" at the bottom of the company's own site.
2. Check that the page is on the company's own site, or on a form service that its site links to. It must be for opting out, not signing up.
3. See what the page asks for. Don't submit the form, and don't enter anyone's details.
4. Update the row:
   - `method`: `form`, `captcha_form`, `email`, `other` or `unknown`
   - `opt_out_url` and `privacy_email`: only what you saw on the company's own pages
   - `notes`: one or two short sentences on anything surprising, such as a phone call to verify
   - `source`: the page where you found the details
   - `last_checked`: today's date, as YYYY-MM-DD
5. If you could not open the page, leave `last_checked` as it was and say so. Never guess.

If a company has closed or changed its name, say so in `notes`. Keep the "do first" rows at the top, in number order.
