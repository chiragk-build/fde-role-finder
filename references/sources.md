# Where to look (public pages only)

## Allowed
1. **The board search** (`scripts/fde_roles.py search`). Reads the public job data of about 230 employers listed in `companies.json`: Greenhouse, Lever and Ashby job boards, Workday, Oracle and Eightfold career sites, and the own career sites of the big IT services firms (`scripts/employer_sites.py`). These are the same public pages anyone sees, read the way the employer's own search page reads them. No login. Sites that ask automated clients to stay away in their robots.txt are left out.
2. **Web search** for employers not on that list: company careers pages and public job-board pages. Useful patterns (replace the words and the place):
   - `"SAP" "generative AI" consultant Hyderabad careers`
   - `site:jobs.lever.co OR site:jobs.ashbyhq.com OR site:job-boards.greenhouse.io "AI" "quality engineer" India`
   - `site:myworkdayjobs.com "GenAI" "test" Pune`
   - `"forward deployed" OR "deployment strategist" Toronto careers`
   - `<industry> "AI engineer" "<city>" careers page`
   Big IT services and consulting firms and global capability centres in India post many FDE-like roles under "GenAI", "AI consultant", "AI engineer" titles. Most are read directly (below); for the rest, web search their careers site by name plus the angle, for example `site:careers.wipro.com GenAI`.

## IT services firms and capability centres in India (checked Dec 7, 2026)
**Read directly from their own job sites by the board search** (only when the person is looking in India):
- IT services and consulting: TCS, Infosys, Capgemini, Accenture, Deloitte (India), IBM, LTIMindtree, Genpact, Persistent, Coforge, Hexaware, Zensar, Mphasis. Cognizant and Deloitte (USI) too, but only with a recent Python (python.org or Homebrew on a Mac; the Python that ships with macOS cannot open them). If they show under "did not answer", web search them instead.
- Capability centres: JPMorgan Chase, Morgan Stanley, Wells Fargo, Bank of America, Barclays, HSBC, Deutsche Bank, American Express, Fidelity, State Street, Visa, Mastercard, PayPal, Target, Amazon, Microsoft, Oracle, Dell, Honeywell, Qualcomm, NVIDIA, Intel, Cisco, Caterpillar, Shell, Unilever, Novartis, AstraZeneca.

**Web search only** (then check the posting on the firm's own page):
- Wipro, HCLTech, Standard Chartered: their robots.txt asks automated clients not to use the job search behind the page, and the page itself is drawn by script.
- Citi, Lowe's, Optum/UnitedHealth, Intuit, Google: robots.txt disallows the search path.
- Tech Mahindra: its site has no link to an individual job, so a role cannot be linked or checked.
- Goldman Sachs: its search needs a query format the script does not speak yet.
- Walmart Global Tech, SAP Labs, Siemens: their sites refuse scripts (bot check or a connection only a browser can make).
3. **Opening a posting** to read it (`fde_roles.py read URL`, or a normal page fetch).

## Not allowed (their rules forbid automated access, or they need a login)
LinkedIn, Indeed, Glassdoor, Naukri, Monster, Wellfound, or any page that needs a sign-in. Do not fetch them, do not scrape them, do not link a role that is only visible there. If a web search result is one of these, find the same role on the employer's own careers page; if you cannot, leave it out.

## Every role needs a live link checked in this run
- Run `python3 scripts/fde_roles.py check URL [URL ...]` on every link before it goes in the report. It asks the board's own data whether the role is still listed (Greenhouse, Lever, Ashby, SmartRecruiters, Workday), and for other pages loads the page and looks for "no longer accepting" style notices.
- `open: true` = keep. `open: false` = drop. `open: null` = the page loads but cannot be confirmed (script-rendered): keep only if a web fetch of the page shows the role and an apply button, and mark it "loads; confirm the role is still open".
- Web search results can be weeks old. Never trust a search snippet as proof a role is open.
- Write the check time in the report.

## If Python is not available
Do the same with web fetches: open each employer's public job-board link (for example `https://boards-api.greenhouse.io/v1/boards/<slug>/jobs`, `https://api.lever.co/v0/postings/<slug>?mode=json`, `https://api.ashbyhq.com/posting-api/job-board/<slug>`) for 15 to 25 employers from `companies.json` that suit the angles, plus web searches. Check each final link by opening it.
