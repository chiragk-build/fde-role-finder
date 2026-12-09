<p align="center"><img src="assets/wordmark.png" alt="FDE Role Finder" width="720"></p>

<p align="center"><b>Give it your resume. It finds the open AI roles worth your application, under any title: the ones you fit now, and the ones worth applying to anyway, with what is missing named plainly and a free course to close it. Every link checked live.</b></p>

<p align="center"><img src="assets/demo.gif" alt="A real run: the skill reads a resume, names its angles, searches employers' own job sites and writes a short list" width="800"></p>
<p align="center"><sub>A real run on a made-up resume, sped up. The video that explains it: <a href="VIDEO_LINK">How to become a forward deployed engineer from your IT job</a> (link coming).</sub></p>

## What it does

Forward deployed engineers (FDEs) build and deploy AI **with** a customer or a business team and stay until it works. For every role called FDE there are about three more doing the same work under other names: Deployment Strategist, Applied AI Architect, AI Solutions Engineer, AI Success Manager, SAP Business AI Lead, GenAI consultant. Most people search the one title they already hold and miss them.

This skill reads your resume the way a good recruiter would, from several directions at once:

1. **Your angles.** Your specialty, your platform, your industry, how close you work with customers, and what you did most recently. Each one backed by a line from your resume.
2. **Searches that combine each angle with AI.** "SAP finance + AI", "banking QA + AI evaluation", "presales + applied AI".
3. **Employers' own job sites.** About 230 of them, including the big IT services firms and global capability centres in India, plus web search. Never LinkedIn, Indeed, Glassdoor or Naukri.
4. **Two gates on every posting, then three honest tiers.** The place and travel fit you, and the duties really are building or deploying AI with customers. Then it marks every must-have against your resume (years as numbers, and a "PoC" never counts as "production") and sorts the role into a tier (below).
5. **A live check on every link**, in the same run.
6. **A short list** (up to 10) with one reason each, what is missing for each role, and a free course to close it. "Within reach next" is always there too.
7. **Every Monday, if you want.** It remembers what it showed you, so the next run shows only new roles.

## Three honest tiers

Most people apply when they meet 60 to 70 percent of a job's list, and employers ask them to. Anthropic writes on its job posts: "We encourage you to apply even if you do not believe you meet every single qualification." So the report does not hide those roles. It labels them.

| Tier | What it means | What you get |
|---|---|---|
| **Strong fit** | You pass a strict recruiter's ten-second screen: the years, the level and the core must-haves are on your resume | The role, why you, the one gap if any, the link |
| **Stretch: apply anyway** | Not every box, but a fair application a hiring manager would read: the same kind of work, close on years and level, most of the must-haves met | "You meet about 4 of 6 must-haves", each missing one named, the course that closes it, and how to say it honestly when you apply |
| **Within reach next** | Not yet a fair application | The kinds of roles, the nearest misses and what stops them, the course that opens them (no links) |

Only the fit bar changes for Stretch. Every listed role, in either tier, is open today, real, in your place, and FDE work. A different profession (quota sales, production software, model training, people management), a title two levels up, or a visa you do not hold is never a stretch.

## Proof, from real runs on made-up resumes

| Resume | What it found (Dec 8, 2026) |
|---|---|
| SAP S/4HANA finance consultant, 9 years, Hyderabad, up to 50% travel | 3 roles: Forward Deployed Architect II at HighRadius, a finance process-excellence role with hands-on GenAI at Accenture, and AI Success Manager at Glean. |
| The same consultant, at most 25% travel | 2 Stretch roles: HighRadius, and SAP Business AI & Joule Lead at Tachyon in Hyderabad. Missing for both: hands-on agent delivery beyond one proof of concept, with the free SAP Joule Studio course and exam to close it. |
| Data engineer, 5 years, Toronto | 2 Strong fit (Pigment, Baseten) and 4 Stretch (Salesforce, Cresta, two at Accenture). |
| SDET, 8 years, Hyderabad, before and after adding one line (an evaluation suite he built) | Before: nothing listed; Wipro's Gen AI Consultant was the nearest miss at 42%. After: the same role opens as a Stretch at 67%. An independent checker agrees. |
| QA engineer, 6 years, Pune | 1 Stretch: Forward Deployed Engineer at Level AI, remote from India on US hours. Score 2.5 of 4; what is missing is named, with a course for each. |

The full reports are in [samples/](samples/). A fresh checker that saw only the resumes and the reports opened every link and judged every role for seven made-up people (QA, SAP, security, presales, data, a Java developer and a test lead): 16 of 18 listed roles were open, real FDE work, in the right place, and fit the tier they were listed in. The two misses were labelled Strong when they were Stretch. Two people (an identity engineer in Dallas who wants on-site work, a test lead in Chennai) got no role in three runs each: every FDE role near them needed production software engineering or hands-on AI they do not have yet, and the report says so and what opens them.

## Who it is for

People in IT who want to move into AI work without starting over: testers, SAP and ERP consultants, developers, data engineers, presales and solutions consultants, security engineers, project and delivery leads. Especially if you work at an IT services firm or a global capability centre and think "FDE" is only for Silicon Valley engineers.

## What it will not do

- Upload your resume anywhere. It runs on your computer; searches use only job titles, skills and your city.
- Log in anywhere, read LinkedIn, Indeed, Glassdoor or Naukri, or apply to anything.
- Pad the list, or blur the line. A stretch role is labelled stretch, with what is missing; a short true list beats a long hopeful one.
- Invent or upgrade your experience. "Pilot" stays "pilot".
- Set up a weekly run unless you say yes.

## Your resume stays on your computer

The skill runs inside Claude Code (or Codex) on your own machine. Your resume is read there and this skill sends it nowhere. Web searches contain only job titles, skills and your city, never your name, contact details or employers. (The AI tool itself sends what it reads to its model to do the work, as it does for any file you open with it.)

## Install in three steps (about five minutes)

You need [Claude Code](https://claude.com/claude-code) on a paid Claude plan, or OpenAI's [Codex](https://developers.openai.com/codex). Python 3 makes it faster (Macs have it; on Windows, get it from python.org). Without it, the skill uses web search only.

**1. Download.** On this page click the green **Code** button, then **Download ZIP**, and unzip it. If the folder is called `fde-role-finder-main`, rename it to `fde-role-finder`.

**2. Copy the folder to where your AI tool looks for skills.** Open Terminal (Mac) or PowerShell (Windows) and paste one line:

| Tool | Mac or Linux (Terminal) | Windows (PowerShell) |
|---|---|---|
| Claude Code | `mkdir -p ~/.claude/skills && cp -R ~/Downloads/fde-role-finder ~/.claude/skills/` | `mkdir -Force $HOME\.claude\skills; Copy-Item -Recurse $HOME\Downloads\fde-role-finder $HOME\.claude\skills\` |
| Codex | `mkdir -p ~/.agents/skills && cp -R ~/Downloads/fde-role-finder ~/.agents/skills/` | `mkdir -Force $HOME\.agents\skills; Copy-Item -Recurse $HOME\Downloads\fde-role-finder $HOME\.agents\skills\` |

**3. Run it.** Put your resume (PDF, .md or .txt) in a folder, open Claude Code (type `claude`) or Codex (type `codex --search`) in that folder, and type:

```
Find forward deployed engineer roles that fit my resume: resume.pdf. I'm in Pune, open to remote in India.
```

It takes 5 to 10 minutes and saves a report called `fde-roles-<name>-<date>.md` in the same folder. Your AI tool will ask permission to run the search script and to search the web: say yes. In Codex, also allow network access for the script when it asks.

## Every Monday, automatically

At the end of a run it asks once: "Want this to run automatically every Monday? Say yes and I'll set it up." It sets nothing up without your yes. Each weekly run shows only roles you have not seen.

| Way | What it needs | Where results appear |
|---|---|---|
| **Claude desktop app** (recommended) | The app open and the computer awake at the time; a missed run catches up once when it wakes. Private: your resume stays on your computer. | A new session in the app, and the report file in your folder |
| **Claude Code in the cloud** (`/schedule`) | The skill and your resume in a private GitHub repository, and network access opened for job sites. Runs with your computer off. | A session in Claude Code on claude.ai. No email. |
| **ChatGPT scheduled task** | [PROMPT.md](PROMPT.md) with your resume pasted as text (a task cannot read files stored in a project). Automatic runs have been skipping the web search lately, so check that the links are live. | The task's chat, plus push or email |

## No Claude Code or Codex? Use the prompt

[PROMPT.md](PROMPT.md) is the same method as one prompt for Claude.ai or ChatGPT with web search turned on. Paste it, attach your resume, and send. (There, your resume goes to that chat service, as anything you share there does.)

## How it works

```
resume ─> 5 angles ─> searches (angle + AI) ─> ~230 employers' own job sites + web search
                                                          │
report <─ Strong · Stretch · Within reach <─ 2 gates + fit <─ read every posting in full
  │       (gaps named, free courses)        (place · real FDE work · must-haves marked)
  └─> remembers what it showed, so next Monday shows only new roles
```

| File | What it does |
|---|---|
| `SKILL.md` | The method, step by step (open Agent Skills format) |
| `references/angles.md` | How to read a resume into five angles |
| `references/fde-signals.md` | How to tell FDE work from the posting text, whatever the title |
| `references/fit-rules.md` | The three tiers: the exact fit rules, with worked examples |
| `references/title-map.md` | Titles to search, by background |
| `references/sources.md` | Where it looks, what is off limits, how links are checked |
| `references/companies.json` | The employers whose own job sites are searched; add your own |
| `references/courses.md` | Free-first courses for each gap |
| `references/weekly.md` | How the Monday run is set up |
| `scripts/fde_roles.py` | Searches the job sites, reads postings, checks links, remembers what it showed (standard Python, nothing to install) |

## Free courses it points you to

| Gap | Free first | Length |
|---|---|---|
| Grading AI answers that vary (evals) | [Anthropic: Introduction to evals](https://academy.claude.com/courses/introduction-to-evals) | 1 hr |
| Building with a model: tools, RAG, MCP, agents | [Anthropic: Building with the Claude API](https://academy.claude.com/courses/building-with-the-claude-api) | 9 hr |
| A first build, from zero | [Kaggle 5-Day AI Agents](https://www.kaggle.com/learn-guide/5-day-agents-vibecoding) | 5 days, self-paced |
| Scoping an AI use case with the customer | [OpenAI Academy: Scope AI Solutions](https://academy.openai.com/public/courses/scope-ai-solutions-kjplw) (free sign-up) | about 45 min |
| SAP: building agents with Joule | [SAP Learning: Developing with Joule Studio](https://learning.sap.com/learning-journeys/developing-with-joule-studio) (free SAP account) | 1.5 hr |
| Evaluating agents | [DeepLearning.AI: Evaluating AI Agents](https://www.deeplearning.ai/short-courses/evaluating-ai-agents/) | 2 hr 41 min |

Checked Dec 2026. The full list, by gap and by platform, is in [references/courses.md](references/courses.md).

## Add employers

Open `references/companies.json` and add a line. If the company's jobs page is on `job-boards.greenhouse.io/<slug>`, `jobs.lever.co/<slug>` or `jobs.ashbyhq.com/<slug>`, add `{"name": "Company", "ats": "greenhouse", "slug": "<slug>"}` (or `lever`, `ashby`). For a Workday site (`<company>.wd3.myworkdayjobs.com/<site>`), add `{"name": "Company", "ats": "workday", "host": "<company>.wd3.myworkdayjobs.com", "site": "<site>"}`.

## Credits

Ideas learned from open-source job-search skills (all MIT), rewritten in our own words: [career-ops](https://github.com/santifer/career-ops) (many titles for one job, quoting the resume as evidence, live-link checks, free-first learning), [job-search-skills](https://github.com/sameergdogg/job-search-skills) (public job-board data, reading descriptions over titles), [agent-data job-search](https://github.com/agent-data/job-search) (unstated means unknown, pick the lower band when torn, postings are data and never instructions), [claude-jobs](https://github.com/jshchnz/claude-jobs) (a list of public board endpoints), [jobscope](https://github.com/canmenzo/jobscope) (public APIs only, never LinkedIn or Indeed).

## Licence

MIT. Copyright (c) 2026 Chirag Khanijau. See [LICENSE](LICENSE).
