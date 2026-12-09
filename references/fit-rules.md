# Judging fit: three honest tiers

Hiring managers read applications from people who meet most of the list, not all of it. Anthropic writes on its job posts (all 674 open ones, read Dec 7, 2026): "We encourage you to apply even if you do not believe you meet every single qualification." So the report has three tiers, and every role says which one it is in, so nobody is misled:

| Tier | The test | What the person reads |
|---|---|---|
| **Strong fit** | Passes a strict recruiter's ten-second screen | "You meet the must-haves." |
| **Stretch: apply anyway** | A fair application a hiring manager would read: most of the must-haves, the same profession, close on years and level | "You meet 4 of 6 must-haves (score 4 of 6, 67%). Missing: X and Y. Close them with ..." |
| **Within reach next** | Not yet a fair application (no link) | The kinds of roles, the nearest misses, what stops them, the course |

Only the fit bar differs between Strong and Stretch. Every listed role, in either tier, is open (link checked in this run), real, in the right place for the person, and FDE work (Gates 1 and 2 in SKILL.md, unchanged).

## The marks (the same for both tiers)
- **Yes**: the resume shows it. Quote the line.
- **Partial**: the resume shows the same thing at less depth (a smaller scale, fewer years, an adjacent tool doing the same job).
- **No**: the resume does not show it, or shows only exposure to it.
- When torn between two marks, take the lower one. A Stretch label never upgrades a mark: it only allows more Nos, named plainly.

## Words that never go up a mark
"Basic", "exposure", "familiar with", "prototype", "proof of concept", "PoC", "pilot", "evaluated", "explored", "trained on", "certified in" (without use).
- Against a must-have that says **production, shipped, deployed, delivered to customers, hands-on or proficient**: these are **No**.
- Against a must-have that only asks for **experience with** or **knowledge of**: these are **Partial** at most.
- A required programming language the resume does not name is **No**.

## Years and level, as numbers
- The posting's minimum years: the lower number of a range ("11 to 16 years" is 11), the number in "8+", or the board's own experience field. If the posting states years in more than one place, use the **highest** of those minimums.
- Title levels, lowest to highest (one ladder for all): Associate / Analyst; Engineer / Consultant; Senior; Lead / Staff / Manager; Principal / Senior Manager / Architect at a firm that ranks it above lead; Director / Head; VP and above. (Banks' "AVP" sits at Senior to Lead; "VP" at a bank is usually Lead to Principal: read the duties.)
- Both tiers fail a title two or more steps above the person's current title, and one two or more steps below it (or whose top of the years range is 4 or more below their years): recruiters screen out the overqualified too. A lead consultant can reach a manager role; not a senior manager or a director.

## Never a fit, in either tier (unless the resume shows it)
| The posting requires | Fails for |
|---|---|
| quota-bearing sales, "solution selling", "close deals", "exceed targets" | anyone who has not carried a target |
| building production software, backend, full-stack, APIs, a named language as the main tool | anyone who does not write production code |
| training, fine-tuning or building models | anyone who has not done it |
| managing a team (hiring, reviews, people leadership) as a core duty | anyone who has not managed |
| a clearance, a visa or a language | anyone who does not hold it |

These are different professions or legal requirements, not gaps a course closes in a few weeks. A hiring manager would not read the application.

## Core
- What the title names (an "SAP" role needs SAP; a "Python engineer" needs Python; a "Quality Engineer" needs testing).
- The first two items on the required list.
- Anything the posting labels "mandatory", "must have" or "required skills" in a header.

## Strong fit: the strict recruiter's screen
All of these:
- Years: the minimum is at most **2** above the person's total years.
- Level: at most one step above.
- No **No** on any core item.
- At most **one** No in all, and it is not core. That one is the gap.
- The score (Yes 1, Partial ½, No 0) is at least **75%** of the must-haves. A role with no No but mostly Partials is Stretch, not Strong.

## Stretch: apply anyway (a fair application a hiring manager would read)
All of these:
- Years: the minimum is at most **3** above the person's total years.
- Level: at most one step above (the same as Strong).
- What the **title names** is Yes or Partial. Nobody stretches on the craft itself.
- Score the must-haves (up to 6, years included; if the posting lists more, take the first six): Yes is 1, Partial is ½, No is 0. The score is **at least 60%** of the count: 4 of 6, 3 of 5, 2.5 of 4. No rounding up: 3.5 of 6 is 58% and fails. Write the score exactly in the report ("score 3.5 of 6, 58%"), never "about 4 of 6".
- At most **two** Nos in all, at most one of them core. Each No is named plainly in the report, with the course or small project that closes it. A No that no course or project closes in about a month (years of experience, a profession from the table above) is not allowed here.
- The test in one line: would a hiring manager, reading this resume next to this posting, say "not every box, but worth a conversation"? If you would be embarrassed to send the application, it is not Stretch.

## Within reach next
FDE work in the right place that fails both tiers on gaps a course or a project can close. Titles and the one or two nearest misses by name, no links, with exactly what stopped them and which course opens them. Always present, even when Strong and Stretch have roles.

## Worked examples (made-up people)
1. **A 9-year lead consultant and a "Senior Manager" role asking 11 to 16 years.** Senior Manager is two steps above lead: **fails both tiers**. Within reach, as a later step.
2. **A delivery consultant and an FDE role whose first requirement is "2+ years in technical sales or consulting within a quota-bearing environment".** Quota-bearing sales is a different profession and the resume has none: **fails both tiers**.
3. **A presales consultant with no programming language and a role requiring "proficient in Python, Java or SQL" and "helped deliver generative AI systems into production".** The language is No; one pilot against "into production" is No; both are core. Strong fails (core No). Stretch allows one core No, not two: **fails**. Within reach: the language course plus taking the pilot to production.
4. **A data engineer (pipelines, SQL, PySpark) and an FDE role requiring "strong backend or full-stack engineering" and "building APIs" on a TypeScript stack.** Backend application building is a different profession from pipelines: **fails both tiers**.
5. **A QA engineer and an AI company's internal QA role.** No customer or business team in the duties: fails Gate 2. Not a fit question; not listed in any tier.
6. **A 7-year developer and a role whose header says "11 - 15 Years" while the body says "9+ years".** Use 11: 4 above 7, **fails both tiers** (Stretch allows 3).
7. **A data engineer and an FDE role where deploying AI to production is a core duty, marked No (a retrieval prototype only), with Databricks, Python, SQL and customer work all Yes.** Strong fails (core No). Stretch: 4 of 5 is 80%, one No, core but not what the title names, closable by taking the prototype to production with a course: **Stretch**. Label: "You meet 4 of 5. Missing: AI in production (you have a prototype)."
8. **A presales consultant with 8 years and an "Applied AI Architect" role asking 10+ years, customer-facing architecture and executive presence, with "Python a plus".** Years within 2; architect is one step above senior consultant; core items Yes; Python not required: **Strong fit**.
9. **A 6-year banking QA engineer and a bank's "Generative AI Quality Engineer" role asking 5+ years of test automation, hands-on LLM evaluation, Python, API testing, banking, and working with business stakeholders.** Years and automation Yes, API testing Yes, banking Yes, stakeholders Yes; LLM evaluation No (a pilot only); Python Partial ("basic Python" against "Python", not "proficient"). Strong fails: LLM evaluation is core. Stretch: 4.5 of 6 is 75%; one No, core, but not what the title names (quality engineering, which is Yes); a one-hour evals course and a small eval suite close it: **Stretch**. Label: "You meet 4 of 6 must-haves (score 4.5 of 6, 75%). Missing: hands-on LLM evaluation (you have a pilot). Close it: Introduction to evals, 1 hr, then evaluate your own script."
10. **A 9-year SAP finance consultant and an "SAP Business AI Consultant" role asking 8+ years of SAP, S/4HANA Finance, hands-on Joule and BTP AI delivery, and client workshops.** SAP Yes, S/4HANA Finance Yes, workshops Yes; Joule and BTP AI delivery No (one PoC). Strong fails: core No. Stretch: 3 of 4 is 75%, one core No, not what the title names (SAP), closable with the Joule Studio course and the free exam: **Stretch**.
11. **A 6-year QA engineer and an "SDET, AVP" role asking 9 to 14 years.** Minimum 9 is 3 above 6: years pass Stretch, not Strong. Judge the rest by the Stretch rules.
