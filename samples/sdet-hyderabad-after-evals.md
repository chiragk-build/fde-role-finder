# FDE-style roles for Ravi (Hyderabad, 2026-12-08)

You are an 8-year SDET in US health-insurance claims. You build Java and Python API automation and run UAT with the client's business analysts, and last month you built a real LLM evaluation suite with a golden dataset and an LLM-as-judge.

## Your angles
| Angle | From your resume | What it opens |
|---|---|---|
| Specialty | "Builds Java and Python test automation, owns API and data testing" | GenAI testing, AI quality engineering, LLM validation |
| Platform | "Java + RestAssured + TestNG API framework ... Azure DevOps pipelines"; "Azure OpenAI API" | Azure-based GenAI QE roles at services firms |
| Industry | "claims adjudication services" for "a US health insurer" | Healthcare payer and insurance AI programmes |
| Customer-facing | "Run UAT with the client's claims business analysts" | Client-side AI validation and adoption work |
| Recency | Nov 2026: "a golden dataset of 60 claims API specs, an LLM-as-judge rubric ... blocks a merge when the score drops" | AI evaluation and evals roles |

**What stays the same in every job you have held:** you are the one who makes a claims system trustworthy before the business relies on it, and you work right next to the client's business users.

## Strong fit
Checked live on 2026-12-08, 09:43 CST.
No role passed a strict recruiter's screen this week.

## Stretch: apply anyway
These roles do not tick every box. A hiring manager would still read your application: you meet most of what they ask, and the missing items are named below with the course that closes each one. Employers say so themselves. Anthropic writes on its job posts: "We encourage you to apply even if you do not believe you meet every single qualification."

### 1. Gen AI Consultant, Wipro (Hyderabad)
- **Fit:** Stretch. You meet 3 of 6 must-haves (score 4 of 6, 67%; Partial counts half). This is the testing end of FDE work: you would validate and evaluate GenAI systems built for Wipro's clients, together with their business SMEs. Your new eval suite and your API automation are exactly what it asks for.
- **Must-haves** (first six of the "Mandatory Skills"): GenAI testing concepts: Yes ("an LLM-as-judge rubric for test-case quality"); LLM validation and evaluation: Partial (one eval suite on 60 specs, built Nov 2026); prompt engineering: Partial (an Azure OpenAI tool that drafts test cases, but prompt work is not named on your resume); RAG testing: No; functional and automation testing: Yes ("2,300 automated tests"); API testing: Yes ("RestAssured ... API framework"). Also listed: Python, where "Python (intermediate)" is Partial.
- **Missing:** RAG testing (your resume shows no retrieval / RAG work). **Close it:** [Anthropic: Building with the Claude API](https://academy.claude.com/courses/building-with-the-claude-api) (free course; API use costs a little; 9 hr; checked Dec 6, 2026). Do the RAG section, then add a retrieval-groundedness check to your own eval suite.
- **In your application:** Lead with the eval suite: golden dataset, LLM-as-judge rubric and a merge-blocking pytest gate in Azure DevOps. Then mention the UAT work with client business analysts. Say plainly that you are adding RAG testing now.
- **Place:** Hyderabad, Telangana. The posting does not state a work mode or any travel.
- **Years:** The posting gives both "6-10 Years" and "3-5 Years". At the higher minimum of 6 you clear it with 8. Posted 10/28/26.
- **The FDE work in it:** "Create automated validation approaches for LLM outputs." and "Collaborate with Product Owners, Business SMEs, Data Scientists, and AI Architects." and "Support GenAI adoption initiatives"
- **Title:** Same work, other title
- **Apply:**
https://careers.wipro.com/job/hyderabad-gen-ai-consultant-ind-500032/1374406855/

(Wipro has the same posting under a second requisition with the same text. It is one role, so only one link is listed.)

## Within reach next
The FDE roles open in Hyderabad right now are mostly **AI FDE / GenAI engineer** roles at AT&T, Infosys and Persistent. They fail on building, not on customer work. The nearest misses:
- **AT&T, Sr Specialist Software Engineering (AI Forward Deployed Engineer), Hyderabad.** Stopped by its first must-have, "Strong programming experience in Python, including production-grade backend", and by hands-on RAG, agents and MCP. Your years (8+) and your evals work (it lists "LLM-as-a-Judge") already match.
- **Infosys, Forward Deployment Engineer / Automation Engineer, Hyderabad.** The duties fit you: Python automation frameworks, "Conduct testing and UAT support", "Work directly with operations teams". It fails on the required tools: Power Automate, Ansible, shell scripting and Copilot Studio are all No.
- **Persistent, Generative AI Engineer, Hyderabad** (5 to 8 years). Stopped by "Strong expertise in Python programming and backend development" and RAG.

What opens them: [Kaggle 5-Day AI Agents](https://www.kaggle.com/learn-guide/5-day-agents-vibecoding) (free, 5 days, self-paced; covers tools, MCP and production) plus the Claude API course above. Then take your test-case tool from "used by my team of 5" to a small RAG-backed agent with its own eval suite. Python beyond "intermediate" is the long pole. It takes months of real building, not a weekend.

## Your gaps, in the order to close them
1. RAG and retrieval testing: [Anthropic: Building with the Claude API](https://academy.claude.com/courses/building-with-the-claude-api), 9 hr, free course (API use costs a little). It closes the one gap in role 1 and is the first step for every near miss.
2. Agents, tools and MCP: [Kaggle 5-Day AI Agents](https://www.kaggle.com/learn-guide/5-day-agents-vibecoding), 5 days, free (Day 5 labs may need a billing account). Every Hyderabad FDE role above asks for it.
3. Deeper eval practice: [OpenAI Academy: Evaluate AI Applications](https://academy.openai.com/public/courses/evaluate-ai-applications-pxds7), about 70 min plus a 30-min assessment, free sign-up, with a badge. It turns your single eval suite into a credential you can show.

## How this was found
- **Searched:** 226 employer job boards by script (2 did not answer: Cognizant, Deloitte USI), plus 19 web searches. Search words used: forward deployed, deployment strategist/engineer, applied AI, AI solutions/deployment/enablement, GenAI engineer, AI engineer, AI quality, quality engineer, SDET, evaluation, evals, AI validation, agent quality; phrases "GenAI testing", "AI evaluation", "generative AI", "LLM evaluation", "GenAI QA", "AI Test Architect", each with Hyderabad, India, healthcare or insurance.
- **Read in full:** 26 postings.
- **Left out:**
  - **Not FDE work (no customer or business user in the duties, or AI only used as a testing tool):**
    - HighRadius Agent Developer Test III
    - Cohere Health Sr. SDET
    - Accenture Quality Engineer (night-shift triage)
    - Accenture Responsible AI Engineer (no client or business duty)
    - Microsoft Applied AI Engineer II: its eval duties ("rubrics, golden datasets, and judge agents") match you closely, but it is an internal product team, and it requires production C#/Python.
  - **Need production backend or full-stack coding:** Turing Forward-Deployed AI Engineer, Cohere Health Sr. AI Engineer, Novartis AI Engineer, Wells Fargo Senior AI Engineer, Notion Forward Deployed Engineer, Oracle Applied AI Architect.
  - **Different profession:**
    - HighRadius Forward Deployed Engineer (AP): quota-bearing sales.
    - Novartis FDE – Salesforce Agentforce: needs a Salesforce developer.
  - **Place or travel:**
    - Databricks Deployment Strategist: onsite with customers "often 25-50%", above your 25%.
    - OpenAI Applied AI Engineer: Delhi, Mumbai or Bangalore, not Hyderabad.
  - **Level:**
    - Too senior (two or more steps above Senior): Principal, Manager and Managing Director roles at Bristol Myers Squibb, Microsoft, State Street, OpenAI and Databricks.
    - Too junior: Genpact's "Lead AI Engineer 4D" in Hyderabad. The title says Lead, but the description is for a "Junior Forward Deployed AI Engineer" working "under the guidance of senior engineers". Read at its stricter level, it is two steps below you. If you want, ask Genpact which level it really is: the work itself (embedded with business teams, building RAG prototypes) suits you.
  - **Closed when checked today:** Kore.ai AI Evaluation Specialist, Backbase Principal AI Evaluation Engineer, GlobalLogic Senior LLM AQA Engineer and Lead SDET with GenAI, three UnitedHealth Group GenAI quality roles, HealthEdge Lead QA Engineer, Chryselys Senior QA (GenAI), NStarX LLM Evaluation, Experian Gen AI Engineer, and three other Wipro AI testing postings.
  - **Aggregator or recruiter pages only:** Michael Page Senior AI QA Engineer and several Hirist, Foundit and Built In listings. These were not found on the employer's own site.
- **Could not check:** HCLTech Senior Technical Lead (LLM evaluation, golden datasets, LLM-as-judge): its page returned an error. Try searching careers.hcltech.com for "LLM evaluation" Hyderabad yourself, because it sounded close. Cognizant's "Senior Test Lead – Healthcare Payer Claims & GenAI" returned 404. Cognizant's board did not answer the script.

Your resume stayed on this computer. Only job titles, skills and your city were used in searches.
