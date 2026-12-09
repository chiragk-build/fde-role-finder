#!/usr/bin/env python3
"""FDE Role Finder helper. Python 3.8+, standard library only, nothing to install.

It only reads PUBLIC job sites (Greenhouse, Lever and Ashby job boards; Workday, Oracle and
Eightfold career sites; IT services firms' own career sites via employer_sites.py), the way
their own search pages read them. No login, no LinkedIn, no Indeed. Your resume never
goes into this script: it only receives the titles, places and search words you give it.

  python3 fde_roles.py search --titles "forward deployed|deployment strategist|ai engineer" \
        --city Pune --country India [--query "generative AI"] [--scope city|country|all]
  python3 fde_roles.py read  URL [URL ...]     # full text of a posting
  python3 fde_roles.py check URL [URL ...]     # is the link live and the role still open?
  python3 fde_roles.py remember --report fde-roles-me-2026-12-07.md   # next run shows only new roles
  python3 fde_roles.py settings --resume resume.pdf --city Pune --country India --preference "remote in India"
"""
import argparse, concurrent.futures as cf, html, json, os, re, sys, time
import urllib.error, urllib.parse, urllib.request
import employer_sites  # career sites of IT services firms and others that are not on a standard job board

HERE = os.path.dirname(os.path.abspath(__file__))
COMPANIES = os.path.join(HERE, "..", "references", "companies.json")
UA = "Mozilla/5.0 (fde-role-finder; personal job search; +public job-board APIs only)"

# ---------------------------------------------------------------- http
def fetch(url, data=None, timeout=25, tries=3, as_json=True):
    hdr = {"User-Agent": UA, "Accept": "application/json" if as_json else "text/html,*/*"}
    body = None
    if data is not None:
        body = json.dumps(data).encode(); hdr["Content-Type"] = "application/json"
    for i in range(tries):
        try:
            req = urllib.request.Request(url, data=body, headers=hdr)
            with urllib.request.urlopen(req, timeout=timeout) as r:
                raw = r.read()
                return (json.loads(raw) if as_json else raw.decode("utf-8", "replace")), r.status, r.geturl()
        except urllib.error.HTTPError as e:
            if e.code in (429, 503) and i < tries - 1:
                time.sleep(2 + 3 * i); continue
            return None, e.code, url
        except Exception:
            if i < tries - 1:
                time.sleep(1); continue
            return None, 0, url
    return None, 0, url

def strip_html(s):
    s = re.sub(r"(?is)<(script|style).*?</\1>", " ", s or "")
    s = re.sub(r"(?i)<br\s*/?>|</p>|</li>|</h\d>", "\n", s)
    s = re.sub(r"<[^>]+>", " ", s)
    s = html.unescape(html.unescape(s))
    s = re.sub(r"[ \t\r\f\v]+", " ", s)
    return re.sub(r"\n\s*\n+", "\n", s).strip()

# ---------------------------------------------------------------- places
CITY = {
 "bengaluru": ["bengaluru", "bangalore", "blr"], "bangalore": ["bengaluru", "bangalore"],
 "hyderabad": ["hyderabad", "secunderabad", "hyd"], "pune": ["pune"],
 "mumbai": ["mumbai", "bombay", "thane", "navi mumbai"], "chennai": ["chennai", "madras"],
 "delhi": ["delhi", "gurugram", "gurgaon", "noida", "ncr"], "gurugram": ["gurugram", "gurgaon", "delhi", "ncr", "noida"],
 "noida": ["noida", "delhi", "ncr", "gurugram", "gurgaon"], "kolkata": ["kolkata"], "ahmedabad": ["ahmedabad"],
 "dallas": ["dallas", "fort worth", "dfw", "plano", "irving", "frisco", "richardson", "addison", "allen, tx", "mckinney", "arlington, tx", "westlake, tx", "coppell", "las colinas"],
 "toronto": ["toronto", "gta", "mississauga", "markham", "vaughan", "north york", "etobicoke", "oakville", "brampton"],
 "new york": ["new york", "nyc", "brooklyn", "jersey city"], "san francisco": ["san francisco", "sf", "bay area", "palo alto", "mountain view", "san jose", "sunnyvale", "menlo park", "redwood city", "oakland", "san mateo"],
 "london": ["london"], "singapore": ["singapore"], "sydney": ["sydney"], "vancouver": ["vancouver", "burnaby"],
 "austin": ["austin"], "chicago": ["chicago"], "seattle": ["seattle", "bellevue", "redmond", "kirkland"], "boston": ["boston", "cambridge, ma"],
 "atlanta": ["atlanta"], "houston": ["houston"], "denver": ["denver", "boulder"], "montreal": ["montreal", "montréal"],
}
US_STATES = "al ak az ar ca co ct de fl ga hi id il in ia ks ky la me md ma mi mn ms mo mt ne nv nh nj nm ny nc nd oh ok or pa ri sc sd tn tx ut vt va wa wv wi wy dc".split()
COUNTRY = {
 "india": ["india", "bengaluru", "bangalore", "hyderabad", "pune", "mumbai", "chennai", "gurugram", "gurgaon", "noida", "delhi", "kolkata", "ahmedabad", "kochi", "coimbatore", "jaipur", "indore", "trivandrum", "thiruvananthapuram", "mohali", "chandigarh", ", in", "apac - in"],
 "united states": ["united states", "usa", "u.s.", " us ", "us-", "us remote", "remote us", "remote - us", "(us)", "us,", "americas", "amer", "north america"],
 "canada": ["canada", "toronto", "vancouver", "montreal", "montréal", "ottawa", "calgary", "waterloo", "edmonton", "mississauga", "kitchener", ", on", ", bc", ", qc", ", ab", "north america", "amer"],
 "united kingdom": ["united kingdom", "uk", "london", "england", "manchester", "edinburgh"],
 "singapore": ["singapore"], "australia": ["australia", "sydney", "melbourne"], "germany": ["germany", "berlin", "munich", "deutschland"],
 "uae": ["uae", "dubai", "abu dhabi", "united arab emirates"],
}
COUNTRY_ALIAS = {"us": "united states", "usa": "united states", "uk": "united kingdom", "in": "india", "ca": "canada"}

def has(text, words):
    t = " " + text.lower() + " "
    # whole words for plain words ("india" must not match "Indiana"); raw substring for tokens like ", on"
    return any(re.search(r"\b" + re.escape(w) + r"\b", t) if re.fullmatch(r"[a-zé ]+", w) else (w in t) for w in words)

US_STATE_NAMES = ["alabama", "alaska", "arizona", "arkansas", "california", "colorado", "connecticut", "delaware", "florida", "georgia", "hawaii", "idaho", "illinois", "indiana", "iowa", "kansas", "kentucky", "louisiana", "maine", "maryland", "massachusetts", "michigan", "minnesota", "mississippi", "missouri", "montana", "nebraska", "nevada", "new hampshire", "new jersey", "new mexico", "new york", "north carolina", "north dakota", "ohio", "oklahoma", "oregon", "pennsylvania", "rhode island", "south carolina", "south dakota", "tennessee", "texas", "utah", "vermont", "virginia", "washington", "west virginia", "wisconsin", "wyoming"]

def is_us(text):
    t = text.lower()
    if has(t, COUNTRY["united states"]) or has(t, US_STATE_NAMES): return True
    return bool(re.search(r",\s*(" + "|".join(US_STATES) + r")\b", t))

def place_tag(loc, city, country):
    """city | remote-country | country | remote-unclear | None"""
    l = (loc or "").lower()
    cwords = CITY.get(city, [city]) if city else []
    country = COUNTRY_ALIAS.get(country, country) if country else None
    in_country = False
    if country:
        in_country = is_us(l) if country == "united states" else has(l, COUNTRY.get(country, [country]))
    remote = "remote" in l or "anywhere" in l or "work from home" in l
    if city and has(l, cwords): return "city"
    if remote and in_country: return "remote-country"
    if in_country: return "country"
    if remote and not any(has(l, v) for k, v in COUNTRY.items() if k != country) and not is_us(l if country != "united states" else ""):
        return "remote-unclear"
    return None

# ---------------------------------------------------------------- FDE signals
SIG = {
 "ai": r"\b(llms?|large language|generative|genai|gen ai|agentic|ai agents?|agents?\b|copilot|rag\b|retrieval|prompt|machine learning|\bml\b|foundation models?|claude|gpt|openai|anthropic|gemini|evals?\b|evaluation)",
 "customer": r"\b(customers?|clients?|stakeholders?|on-?site|customer-facing|client-facing|end users?|business teams?|partners?)\b",
 "build": r"\b(deploy(?:ing|ment|ed)?|production|prototyp\w*|build(?:ing)?|implement\w*|integrat\w*|ship(?:ping)?|deliver\w*|automat\w*)\b",
}
def signals(text):
    t = (text or "").lower()
    found = {k: len(re.findall(v, t)) for k, v in SIG.items()}
    found["score"] = sum(1 for k in ("ai", "customer", "build") if found[k] >= 2)
    return found

# ---------------------------------------------------------------- boards
def gh_list(c):
    d, st, _ = fetch(f"https://boards-api.greenhouse.io/v1/boards/{c['slug']}/jobs")
    if not d: return None
    out = []
    for j in d.get("jobs", []):
        locs = [j.get("location", {}).get("name", "")] + [o.get("name", "") for o in j.get("offices", []) or []]
        out.append({"company": c["name"], "title": j["title"], "location": " | ".join(x for x in locs if x),
                    "url": j["absolute_url"], "posted": (j.get("first_published") or j.get("updated_at") or "")[:10], "id": j["id"], "_c": c})
    return out

def gh_text(c, jid):
    d, st, _ = fetch(f"https://boards-api.greenhouse.io/v1/boards/{c['slug']}/jobs/{jid}")
    return strip_html(d.get("content", "")) if d else ""

def lever_list(c):
    d, st, _ = fetch(f"https://api.lever.co/v0/postings/{c['slug']}?mode=json")
    if not isinstance(d, list): return None
    out = []
    for j in d:
        cat = j.get("categories", {}) or {}
        locs = [cat.get("location", "")] + (cat.get("allLocations") or [])
        if j.get("workplaceType") == "remote": locs.append("Remote")
        text = (j.get("descriptionPlain") or "") + "\n" + "\n".join(
            l.get("text", "") + ": " + strip_html(l.get("content", "")) for l in j.get("lists", []) or []) + "\n" + (j.get("additionalPlain") or "")
        out.append({"company": c["name"], "title": j["text"], "location": " | ".join(dict.fromkeys(x for x in locs if x)),
                    "url": j["hostedUrl"], "posted": time.strftime("%Y-%m-%d", time.gmtime((j.get("createdAt") or 0) / 1000)), "_text": text, "_c": c})
    return out

def ashby_list(c):
    d, st, _ = fetch(f"https://api.ashbyhq.com/posting-api/job-board/{c['slug']}?includeCompensation=true")
    if not d: return None
    out = []
    for j in d.get("jobs", []):
        if j.get("isListed") is False: continue
        locs = [j.get("location", "")] + [s.get("location", "") for s in j.get("secondaryLocations", []) or []]
        wt = (j.get("workplaceType") or "").lower()  # Ashby's isRemote is also true for hybrid roles
        if wt == "remote" or (not wt and j.get("isRemote")): locs.append("Remote")
        elif wt == "hybrid": locs.append("Hybrid")
        elif wt == "onsite": locs.append("On-site")
        pa = (j.get("address") or {}).get("postalAddress") or {}
        for k in ("addressLocality", "addressCountry"):
            if pa.get(k): locs.append(pa[k])
        out.append({"company": c["name"], "title": j["title"], "location": " | ".join(dict.fromkeys(x for x in locs if x)),
                    "url": j["jobUrl"], "posted": (j.get("publishedAt") or "")[:10], "pay": (j.get("compensation") or {}).get("compensationTierSummary") or "",
                    "_text": j.get("descriptionPlain") or strip_html(j.get("descriptionHtml", "")), "_c": c})
    return out

def sr_list(c, queries):
    out, seen = [], set()
    for q in queries or [""]:
        d, st, _ = fetch(f"https://api.smartrecruiters.com/v1/companies/{c['slug']}/postings?limit=100&q=" + urllib.parse.quote(q))
        for j in (d or {}).get("content", []):
            if j["id"] in seen: continue
            seen.add(j["id"]); L = j.get("location", {}) or {}
            loc = ", ".join(x for x in [L.get("city"), L.get("region"), L.get("country", "").upper()] if x) + (" | Remote" if L.get("remote") else "")
            loc += " | " + {"in": "India", "us": "United States", "ca": "Canada"}.get(L.get("country", ""), "")
            out.append({"company": c["name"], "title": j["name"], "location": loc, "id": j["id"],
                        "url": f"https://jobs.smartrecruiters.com/{c['slug']}/{j['id']}", "posted": (j.get("releasedDate") or "")[:10], "_c": c})
    return out

def sr_text(c, jid):
    d, st, _ = fetch(f"https://api.smartrecruiters.com/v1/companies/{c['slug']}/postings/{jid}")
    if not d: return ""
    sec = (d.get("jobAd") or {}).get("sections") or {}
    return strip_html("\n".join((v or {}).get("text", "") for v in sec.values()))

def wd_base(c, alt=False):
    tenant = c["host"].split(".")[0]
    if alt:  # the same career-site service on Workday's shared host; used when the company host rate-limits
        return f"https://{c['host'].split('.')[1]}.myworkdaysite.com/wday/cxs/{tenant}/{c['site']}"
    return f"https://{c['host']}/wday/cxs/{tenant}/{c['site']}"

def wd_post(c, path, data=None):
    d, st, _ = fetch(wd_base(c) + path, data=data)
    if st == 429 or (d is None and st in (0, 403)):
        time.sleep(1.5); d, st, _ = fetch(wd_base(c, alt=True) + path, data=data)
    return d, st

WD_COUNTRY_IDS = {"india": "c4f78be1a8f14da0ab49ce1162348a5e"}

def wd_country_facet(c, country):
    """The site's own filter for a country, read from its facet list: a country value if the site has one,
    else every location whose name ends in the country. {} when the site has none."""
    if not country: return {}
    if c.get("facets"): return c["facets"]
    d, st = wd_post(c, "/jobs", {"appliedFacets": {}, "limit": 1, "offset": 0, "searchText": ""})
    name = country.title(); best = {}
    names = {country, {"united states": "united states of america", "uk": "united kingdom"}.get(country, country)}
    def walk(facets):
        nonlocal best
        for f in facets or []:
            vals = f.get("values") or []
            hit = [v.get("id") for v in vals if (v.get("descriptor") or "").strip().lower() in names and v.get("id")]
            if hit and ("country" in (f.get("facetParameter") or "").lower() or WD_COUNTRY_IDS.get(country) in hit):
                best = {f["facetParameter"]: hit}; return True
            if vals and isinstance(vals[0], dict) and vals[0].get("facetParameter"):
                if walk(vals): return True
        return False
    walk((d or {}).get("facets"))
    if best: return best
    for f in (d or {}).get("facets") or []:
        if "location" in (f.get("facetParameter") or "").lower():
            ids = [v["id"] for v in f.get("values") or [] if v.get("id") and (", " + name) in (v.get("descriptor") or "")]
            if ids: return {f["facetParameter"]: ids}
    return {}

def wd_list(c, queries, country=None):
    out, seen = [], set()
    facets = wd_country_facet(c, country)
    for q in queries[:3]:  # career sites are slow; the first three search phrases only
        d, st = wd_post(c, "/jobs", {"appliedFacets": facets, "limit": 20, "offset": 0, "searchText": q})
        for j in (d or {}).get("jobPostings", []):
            p = j.get("externalPath")
            if not p or p in seen: continue
            seen.add(p)
            out.append({"company": c["name"], "title": j.get("title", ""), "location": j.get("locationsText", "") + (" | " + country.title() if facets else ""),
                        "url": f"https://{c['host']}/en-US/{c['site']}{p}", "posted": j.get("postedOn", ""), "_path": p, "_c": c})
        time.sleep(0.5)
    return out

def wd_detail(c, path):
    d, st = wd_post(c, path)
    info = (d or {}).get("jobPostingInfo") or {}
    locs = [info.get("location", "")] + (info.get("additionalLocations") or [])
    return strip_html(info.get("jobDescription", "")), " | ".join(x for x in locs if x), info, st

def load_companies():
    with open(COMPANIES) as f: return json.load(f)["companies"]

# ---------------------------------------------------------------- seen roles (repeat and weekly runs)
def norm_url(u):
    u = (u or "").strip().rstrip(".,;)")
    p = urllib.parse.urlparse(u)
    q = urllib.parse.parse_qs(p.query)
    keep = "?gh_jid=" + q["gh_jid"][0] if "gh_jid" in q else ""
    return (p.netloc.lower().replace("www.", "") + p.path.rstrip("/") + keep).lower()

def norm_key(company, title):
    return re.sub(r"\W+", " ", (company or "").lower()).strip() + "|" + re.sub(r"\W+", " ", (title or "").lower()).strip()

def load_seen(path):
    if not path or not os.path.exists(path): return {"roles": {}}
    try:
        with open(path, encoding="utf-8") as f: d = json.load(f)
        d.setdefault("roles", {}); return d
    except Exception:
        return {"roles": {}}

def seen_sets(d):
    urls, keys = set(), set()
    for k, r in d.get("roles", {}).items():
        urls.add(norm_url(r.get("url", ""))); keys.add(norm_key(r.get("company"), r.get("title")))
    return urls, keys

# ---------------------------------------------------------------- search
def cmd_search(a):
    title_re = re.compile(a.titles, re.I)
    not_re = re.compile(a.exclude, re.I) if a.exclude else None
    city = (a.city or "").lower().strip() or None
    country = (a.country or "").lower().strip() or None
    queries = a.query or ["generative AI", "forward deployed", "AI engineer"]
    comps = load_companies()
    if a.only: comps = [c for c in comps if c["name"].lower() in [x.lower() for x in a.only.split(",")]]
    # sites that only list one country's jobs are skipped for people looking elsewhere
    want = COUNTRY_ALIAS.get(country, country) if country else None
    if want and a.scope != "all": comps = [c for c in comps if not c.get("country") or c["country"].lower() == want]
    t0 = time.time(); failed = []; found = []

    def run(c):
        try:
            if c["ats"] == "greenhouse": return c, gh_list(c)
            if c["ats"] == "lever": return c, lever_list(c)
            if c["ats"] == "ashby": return c, ashby_list(c)
            if c["ats"] == "smartrecruiters": return c, sr_list(c, queries)
            if c["ats"] == "workday": return c, wd_list(c, queries, COUNTRY_ALIAS.get(country, country) if country else None)
            if c["ats"] in ("site", "oracle", "zwayam", "eightfold"):
                rows = employer_sites.list_jobs(c, queries)
                for r in rows: r["_c"] = c
                return c, rows
        except Exception as e:
            return c, None
        return c, None

    fast = [c for c in comps if c["ats"] not in ("workday", "site", "oracle", "zwayam", "eightfold")]; slow = [c for c in comps if c not in fast]
    with cf.ThreadPoolExecutor(16) as ex:
        futs = [ex.submit(run, c) for c in fast]
        with cf.ThreadPoolExecutor(10) as ex2:  # Workday: gentle, few at a time
            futs += [ex2.submit(run, c) for c in slow]
            for f in cf.as_completed(futs):
                c, jobs = f.result()
                if jobs is None: failed.append(c["name"]); continue
                for j in jobs:
                    if not title_re.search(j["title"]): continue
                    if not_re and not_re.search(j["title"]): continue
                    found.append(j)

    # details: text + exact locations (Workday shows "2 Locations" in lists)
    def detail(j):
        c = j["_c"]
        if c["ats"] == "greenhouse": j["_text"] = gh_text(c, j["id"])
        elif c["ats"] == "smartrecruiters": j["_text"] = sr_text(c, j["id"])
        elif c["ats"] == "workday":
            txt, locs, info, st = wd_detail(c, j["_path"])
            j["_text"] = txt
            if locs: j["location"] = locs
            if info.get("remoteType"): j["location"] += " | " + info["remoteType"]
            if info.get("country", {}).get("descriptor"): j["location"] += " | " + info["country"]["descriptor"]
        elif c["ats"] in ("site", "oracle", "zwayam", "eightfold") and not j.get("_text"):
            j["_text"] = employer_sites.detail(j)
        return j

    # place filter first where the list already has real places, to keep detail calls few
    pre = []
    for j in found:
        if j["_c"]["ats"] == "workday" and re.match(r"^\d+ Locations\b", j["location"] or ""):
            pre.append(j); continue
        if a.scope == "all" or place_tag(j["location"], city, country): pre.append(j)
    # same title at the same company in several cities = one role
    # keep the posting whose place best matches; list the others (each city often has its own link)
    rank = {"city": 0, "remote-country": 1, "country": 2, "remote-unclear": 3, None: 4}
    merged = {}
    for j in pre:
        j["_tag"] = place_tag(j["location"], city, country)
        k = (j["company"].lower(), re.sub(r"\W+", " ", j["title"].lower()).strip())
        if k not in merged:
            merged[k] = j; j["_others"] = []
            continue
        m = merged[k]
        if rank[j["_tag"]] < rank[m["_tag"]]:
            j["_others"] = m["_others"] + [{"location": m["location"], "url": m["url"]}]
            merged[k] = j
        else:
            m["_others"].append({"location": j["location"], "url": j["url"]})
    pre = list(merged.values())
    # keep detail calls bounded: at most --per-company roles from one employer
    per = {}; capped = []
    for j in pre:
        per[j["company"]] = per.get(j["company"], 0) + 1
        if per[j["company"]] <= a.per_company: capped.append(j)
    pre = capped
    t1 = time.time()
    with cf.ThreadPoolExecutor(16) as ex:
        pre = list(ex.map(detail, pre))
    sys.stderr.write(f"lists {t1 - t0:.0f}s, details {time.time() - t1:.0f}s for {len(pre)} roles\n")

    seen_urls, seen_keys = seen_sets(load_seen(a.seen))
    rows = []; already = 0
    for j in pre:
        if seen_urls and (norm_url(j["url"]) in seen_urls or norm_key(j["company"], j["title"]) in seen_keys):
            already += 1; continue
        tag = place_tag(j["location"], city, country)
        if a.scope == "city" and tag not in ("city", "remote-country"): continue
        if a.scope == "country" and not tag: continue
        s = signals(j.get("_text", "") + " " + j["title"])
        if a.ai_only and s["ai"] == 0: continue
        rows.append({"company": j["company"], "title": j["title"], "location": j["location"], "place": tag or "other",
                     "url": j["url"], "posted": j.get("posted", ""), "pay": j.get("pay", ""), "signals": s,
                     "same_role_elsewhere": j.get("_others", [])[:5],
                     "snippet": re.sub(r"\s+", " ", j.get("_text", ""))[:a.snippet]})
    order = {"city": 0, "remote-country": 1, "country": 2, "remote-unclear": 3, "other": 4}
    rows.sort(key=lambda r: (-r["signals"]["score"], order[r["place"]], -r["signals"]["ai"]))
    rows = rows[: a.max]
    result = {"searched_boards": len(comps) - len(failed), "boards_not_answering": sorted(failed),
              "matched_titles": len(found), "already_shown_before": already, "kept": len(rows), "seconds": round(time.time() - t0, 1), "roles": rows}
    if a.out:
        with open(a.out, "w", encoding="utf-8") as f:
            json.dump(result, f, indent=1, ensure_ascii=False)
        by_place = {}
        for r in rows: by_place[r["place"]] = by_place.get(r["place"], 0) + 1
        print(f"Saved {len(rows)} roles to {a.out} (searched {result['searched_boards']} boards in {result['seconds']}s; by place: {by_place}).")
        if a.seen: print(f"Left out {already} roles already shown in an earlier run ({a.seen}).")
        if failed: print(f"Boards that did not answer this time: {', '.join(sorted(failed))}.")
        for r in rows[:40]:
            print(f"- [{r['signals']['score']}/3 {r['place']}] {r['company']}: {r['title']} ({r['location'][:60]}) {r['url']}")
    else:
        print(json.dumps(result, indent=1, ensure_ascii=False))

# ---------------------------------------------------------------- read / check
CLOSED = re.compile(r"(no longer (accepting|available|open)|position (has been|is) (filled|closed)|job (is )?(not found|closed|expired)|this job (has expired|is closed)|posting (has )?(closed|expired)|page (you requested )?(could not be|cannot be|was not) found|404 not found|the job you are looking for)", re.I)

def _companies_safe():
    try: return load_companies()
    except Exception: return []

def ident(url):
    u = urllib.parse.urlparse(url); p = [x for x in u.path.split("/") if x]; h = u.netloc.lower()
    if "greenhouse.io" in h:
        q = urllib.parse.parse_qs(u.query)
        if "gh_jid" in q and p: return ("greenhouse", p[0], q["gh_jid"][0])
        if "jobs" in p:
            i = p.index("jobs")
            if i >= 1 and i + 1 < len(p): return ("greenhouse", p[i - 1], p[i + 1].split("?")[0])
    if "gh_jid=" in url:  # a company page that embeds Greenhouse: guess the board from the domain
        q = urllib.parse.parse_qs(u.query)
        slug = h.replace("www.", "").split(".")[0]
        for c in _companies_safe():
            if c.get("ats") == "greenhouse" and (c["slug"] == slug or c["name"].lower().replace(" ", "") == slug):
                slug = c["slug"]
        return ("greenhouse", slug, q["gh_jid"][0])
    if h.endswith("lever.co") and len(p) >= 2: return ("lever", p[0], p[1])
    if h.endswith("ashbyhq.com") and len(p) >= 2: return ("ashby", p[0], p[1])
    if "smartrecruiters.com" in h and len(p) >= 2: return ("smartrecruiters", p[0], p[1].split("-")[0])
    if "myworkdayjobs.com" in h:
        site = p[1] if re.match(r"^[a-z]{2}-[A-Z]{2}$", p[0]) else p[0]
        path = "/" + "/".join(p[p.index(site) + 1:])
        return ("workday", {"host": h, "site": site}, path)
    return (None, None, None)

def check_one(url):
    kind, a, b = ident(url)
    r = {"url": url, "open": None, "how": "", "title": ""}
    try:
        if kind == "greenhouse":
            d, st, _ = fetch(f"https://boards-api.greenhouse.io/v1/boards/{a}/jobs/{b}")
            r.update(open=bool(d), how=f"Greenhouse API {st}", title=(d or {}).get("title", ""))
            return r
        if kind == "lever":
            d, st, _ = fetch(f"https://api.lever.co/v0/postings/{a}/{b}")
            r.update(open=bool(d), how=f"Lever API {st}", title=(d or {}).get("text", ""))
            return r
        if kind == "ashby":
            d, st, _ = fetch(f"https://api.ashbyhq.com/posting-api/job-board/{a}")
            hit = [j for j in (d or {}).get("jobs", []) if j.get("id") == b or j.get("jobUrl", "").rstrip("/").endswith(b)]
            r.update(open=bool(hit) if d else None, how=f"Ashby board API {st}", title=hit[0]["title"] if hit else "")
            return r
        # SmartRecruiters: its API host asks automated clients to stay away (robots.txt), so the public page is read below
        if kind == "workday":
            c = {"host": a["host"], "site": a["site"]}
            txt, locs, info, st = wd_detail(c, b)
            r.update(open=bool(info) and info.get("canApply", True) is not False, how=f"Workday career site {st}", title=info.get("title", ""))
            return r
    except Exception as e:
        r["how"] = f"API check failed ({e.__class__.__name__}); trying the page"
    site = employer_sites.check(url)
    if site is not None:
        r.update(open=site[0], how=site[1], title=site[2] or r["title"])
        return r
    page, st, final = fetch(url, as_json=False, timeout=30)
    if not page:
        r.update(open=False if st in (404, 410) else None, how=(r["how"] + "; " if r["how"] else "") + f"page HTTP {st}")
        return r
    m = re.search(r"(?is)<title[^>]*>(.*?)</title>", page); r["title"] = strip_html(m.group(1))[:120] if m else ""
    text = strip_html(page)
    if CLOSED.search(text[:20000]) or "error=true" in final:
        r.update(open=False, how=f"page HTTP {st}, says closed/not found")
    elif len(text) < 400:
        r.update(open=None, how=f"page HTTP {st}, loads but content is script-rendered; open it in a browser to confirm")
    else:
        r.update(open=True, how=f"page HTTP {st}, loads, no closed notice")
    return r

def cmd_check(a):
    with cf.ThreadPoolExecutor(8) as ex:
        res = list(ex.map(check_one, a.urls))
    res_stamp = time.strftime("%Y-%m-%d %H:%M %Z")
    print(json.dumps({"checked_at": res_stamp, "results": res}, indent=1, ensure_ascii=False))

def cmd_read(a):
    out = []
    for url in a.urls:
        kind, x, y = ident(url); text = ""; loc = ""
        if kind == "greenhouse": text = gh_text({"slug": x}, y)
        elif kind == "lever":
            d, st, _ = fetch(f"https://api.lever.co/v0/postings/{x}/{y}")
            if d:
                text = (d.get("descriptionPlain") or "") + "\n" + "\n".join(l.get("text", "") + ": " + strip_html(l.get("content", "")) for l in d.get("lists", []) or []) + "\n" + (d.get("additionalPlain") or "")
                loc = (d.get("categories") or {}).get("location", "")
        elif kind == "ashby":
            d, st, _ = fetch(f"https://api.ashbyhq.com/posting-api/job-board/{x}")
            hit = [j for j in (d or {}).get("jobs", []) if j.get("id") == y]
            if hit: text = hit[0].get("descriptionPlain") or strip_html(hit[0].get("descriptionHtml", "")); loc = hit[0].get("location", "")
        elif kind == "smartrecruiters": pass  # public page below (the API host asks robots to stay away)
        elif kind == "workday": text, loc, info, st = wd_detail(x, y)
        if not text:
            text = employer_sites.detail({"url": url})
        if not text:
            page, st, final = fetch(url, as_json=False, timeout=30)
            text = strip_html(page or "")
        out.append({"url": url, "location": loc, "signals": signals(text), "text": text[: a.chars]})
    print(json.dumps(out, indent=1, ensure_ascii=False))

def cmd_remember(a):
    """Add the roles listed in a finished report to fde-seen.json (next to the report)."""
    path = a.seen or os.path.join(os.path.dirname(os.path.abspath(a.report)), "fde-seen.json")
    d = load_seen(path); today = time.strftime("%Y-%m-%d"); added = 0
    lines = open(a.report, encoding="utf-8").read().splitlines()
    cur = None
    for ln in lines:
        m = re.match(r"^###\s+\d+\.\s+(.*)$", ln.strip())
        if m:
            head = re.sub(r"\s*\([^()]*\)\s*$", "", m.group(1)).strip()
            title, _, company = head.rpartition(", ")
            cur = {"title": title or head, "company": company}
            continue
        u = re.search(r"https?://\S+", ln)
        if cur and u and ("apply" in ln.lower() or ln.strip().startswith("http")):
            url = u.group(0).rstrip(".,;)")
            k = norm_url(url)
            if k not in d["roles"]:
                d["roles"][k] = {"title": cur["title"], "company": cur["company"], "url": url, "first_shown": today}; added += 1
            d["roles"][k]["last_shown"] = today
            cur = None
    for url in a.also or []:
        k = norm_url(url)
        d["roles"].setdefault(k, {"title": "", "company": "", "url": url, "first_shown": today})
    d["last_run"] = today
    with open(path, "w", encoding="utf-8") as f: json.dump(d, f, indent=1, ensure_ascii=False)
    print(f"Remembered {added} new roles; {len(d['roles'])} in {path}. The next run shows only roles not in this file.")

def cmd_settings(a):
    path = os.path.join(os.getcwd(), "fde-settings.json")
    d = {}
    if os.path.exists(path):
        try: d = json.load(open(path, encoding="utf-8"))
        except Exception: d = {}
    for k in ("resume", "city", "country", "scope", "preference"):
        v = getattr(a, k)
        if v: d[k] = v
    d["saved"] = time.strftime("%Y-%m-%d")
    with open(path, "w", encoding="utf-8") as f: json.dump(d, f, indent=1, ensure_ascii=False)
    print(f"Saved {path}: {json.dumps(d, ensure_ascii=False)}")

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("search", help="search the public boards in references/companies.json")
    s.add_argument("--titles", required=True, help='title pattern, e.g. "forward deployed|deployment strategist|ai engineer"')
    s.add_argument("--exclude", default=r"\bintern\b|internship|new grad|co-op|account executive|recruiter|counsel|paralegal", help="title pattern to drop")
    s.add_argument("--city"); s.add_argument("--country")
    s.add_argument("--scope", choices=["city", "country", "all"], default="country", help="city = the city or remote in the country; country = anywhere in the country (default)")
    s.add_argument("--query", action="append", help="search words for career sites with a search box (Workday, SmartRecruiters); repeat for more")
    s.add_argument("--only", help="comma list of company names to search")
    s.add_argument("--ai-only", action="store_true", help="drop roles whose text never mentions AI")
    s.add_argument("--out", help="save the full results to this JSON file and print a short list")
    s.add_argument("--per-company", type=int, default=12, help="most roles kept from one employer")
    s.add_argument("--seen", help="fde-seen.json from earlier runs: leave out roles already shown")
    s.add_argument("--max", type=int, default=60); s.add_argument("--snippet", type=int, default=600)
    r = sub.add_parser("read", help="print a posting's text"); r.add_argument("urls", nargs="+"); r.add_argument("--chars", type=int, default=6000)
    c = sub.add_parser("check", help="check each link is live and the role still open"); c.add_argument("urls", nargs="+")
    m = sub.add_parser("remember", help="add the roles listed in a report to fde-seen.json")
    m.add_argument("--report", required=True); m.add_argument("--seen"); m.add_argument("--also", nargs="*", help="more links to remember")
    t = sub.add_parser("settings", help="save the resume file name, place and preference for repeat runs (fde-settings.json)")
    for k in ("--resume", "--city", "--country", "--scope", "--preference"): t.add_argument(k)
    a = ap.parse_args()
    {"search": cmd_search, "read": cmd_read, "check": cmd_check, "remember": cmd_remember, "settings": cmd_settings}[a.cmd](a)

if __name__ == "__main__":
    main()
