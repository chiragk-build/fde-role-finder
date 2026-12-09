"""Employers' own career sites that are not on a standard job board (mostly IT services firms in India).
Standard library only. Each site is read the way its own public search page reads it: no login, a few
requests per search. Used by fde_roles.py; entries live in references/companies.json with "ats" set to
"site" (a named site below), "oracle" (Oracle Recruiting Cloud) or "zwayam".

Every function returns rows: {"company","title","location","url","posted","_text"?}. A row without
_text gets it from detail(). check(url) answers whether a posting is still listed, for sites whose job
pages are drawn by script and cannot be confirmed by loading the page."""
import datetime, html, http.cookiejar, json, re, urllib.error, urllib.parse, urllib.request, uuid

UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36"

class Session:
    """Cookies for sites that hand out a session first. Falls back to the system's curl when this
    Python cannot talk to a site (the Python that ships with macOS has an old TLS library)."""
    def __init__(self):
        self.jar = http.cookiejar.CookieJar()
        self.opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(self.jar))
        self.curl = False; self.file = None

class _Resp:
    def __init__(self, headers): self.headers = headers

def _curl(url, data, h, sess, timeout):
    import os, shutil, subprocess, tempfile
    exe = shutil.which("curl") or shutil.which("curl.exe")
    if not exe: raise RuntimeError("no curl")
    if sess is not None and not sess.file:
        fd, sess.file = tempfile.mkstemp(prefix="fde-cookies-"); os.close(fd)
    cmd = [exe, "-s", "-S", "--compressed", "-m", str(timeout), "-D", "-", "-o", "-"]
    if sess is not None: cmd += ["-b", sess.file, "-c", sess.file]
    for k, v in h.items(): cmd += ["-H", f"{k}: {v}"]
    if data is not None: cmd += ["--data-binary", "@-"]
    r = subprocess.run(cmd + [url], input=data, capture_output=True, timeout=timeout + 5)
    out = r.stdout
    if r.returncode != 0 or not out.startswith(b"HTTP/"):
        raise urllib.error.URLError(f"curl exit {r.returncode}")
    head = b""
    # headers come first; skip any interim (100, redirect) header blocks
    while out.startswith(b"HTTP/"):
        head, _, rest = out.partition(b"\r\n\r\n")
        status = int(head.split(b" ")[1]); out = rest
        if not rest.startswith(b"HTTP/"): break
    hdrs = {}
    for ln in head.decode("latin-1").split("\r\n")[1:]:
        k, _, v = ln.partition(":"); hdrs[k.strip()] = v.strip()
    hdrs.update({k.lower(): v for k, v in list(hdrs.items())})
    if status >= 400: raise urllib.error.HTTPError(url, status, "curl", None, None)
    return _Resp(hdrs), out

def _req(url, data=None, headers=None, opener=None, raw=False, timeout=40, sess=None):
    h = {"User-Agent": UA, "Accept": "application/json, text/plain, */*", "Accept-Language": "en-US,en;q=0.9"}
    h.update(headers or {})
    if isinstance(data, (dict, list)):
        data = json.dumps(data).encode(); h.setdefault("Content-Type", "application/json")
    elif isinstance(data, str):
        data = data.encode()
    if sess is None or not sess.curl:
        try:
            r = urllib.request.Request(url, data=data, headers=h)
            x = (sess.opener if sess else (opener or urllib.request.build_opener())).open(r, timeout=timeout)
            b = x.read()
            return (x, b) if raw else b
        except urllib.error.HTTPError as e:
            if e.code not in (403, 429): raise
        except (urllib.error.URLError, OSError):
            pass
        if sess is not None: sess.curl = True
    x, b = _curl(url, data, h, sess, timeout)
    return (x, b) if raw else b

def _j(b): return json.loads(b)
def _html(url, **k): return _req(url, headers={"Accept": "text/html"}, **k).decode("utf-8", "replace")
def _text(s):
    s = re.sub(r"(?is)<(script|style).*?</\1>", " ", s or "")
    s = re.sub(r"(?i)<br\s*/?>|</p>|</li>|</h\d>", "\n", s)
    return html.unescape(re.sub(r"[ \t]+", " ", re.sub(r"<[^>]+>", " ", s))).strip()

def _ldjson(page):
    for m in re.finditer(r'<script[^>]*(?:ld\+json|js-job-posting)[^>]*>(.*?)</script>', page, re.S):
        try:
            d = json.loads(m.group(1))
            if isinstance(d, list): d = next((x for x in d if x.get("@type") == "JobPosting"), d[0])
            if d.get("@type") == "JobPosting" or "description" in d: return d
        except Exception:
            continue
    return {}

# ------------------------------------------------------------------ TCS (iBegin)
TCS = "https://ibegin.tcsapps.com/candidate/next/"
def _tcs_session():
    op = Session(); ref = {"Referer": TCS + "en-IN/landing"}
    _req(TCS + "en-IN/landing", headers=ref, sess=op)
    x, _ = _req(TCS + "api/candidate", headers=ref, sess=op, raw=True)
    tok = x.headers.get("X-NEXT-XSRF-TOKEN") or x.headers.get("x-next-xsrf-token") or ""
    return op, dict(ref, **{"next-xsrf-token": tok, "Origin": "https://ibegin.tcsapps.com"})

def tcs_list(c, queries):
    op, hd = _tcs_session(); out = []
    for q in queries[:3]:
        body = {"includeRegularJob": True, "includeWalkIn": True, "searchTerms": [q], "jobLocationFilters": [], "jobDomainFilters": [],
                "experienceLevelFilters": [], "skillFilters": [], "relevancySortOrder": "desc", "recentSortOrder": None,
                "lastDateToApplySortOrder": None, "page": 1, "resultsPerPage": 10}
        d = _j(_req(TCS + "api/en-IN/search/jobs", body, headers=hd, sess=op))["payload"]
        for j in d.get("content", []):
            out.append({"company": c["name"], "title": j.get("title", ""), "location": (j.get("location") or "") + " | India",
                        "url": TCS + "en-IN/jobs/" + j["id"], "posted": "", "_id": j["id"]})
    return out

def tcs_detail(row):
    op, hd = _tcs_session()
    jid = urllib.parse.urlparse(row["url"]).path.rstrip("/").split("/")[-1].rstrip("J")
    d = _j(_req(TCS + "api/en-IN/job/desc/" + jid, headers={"Referer": hd["Referer"]}, sess=op)).get("payload") or {}
    return _text(" ".join(str(d.get(k) or "") for k in ("description", "skills", "experience"))), d

# ------------------------------------------------------------------ Infosys (the feed its own careers page loads)
INFY = "https://intapgateway.infosysapps.com/careersci/search/intapjbsrch/"
def infosys_list(c, queries):
    allj = _j(_req(INFY + "getCareerSearchJobs?sourceId=1,21&searchText=ALL", headers={"Referer": "https://career.infosys.com/"}, timeout=60))
    words = [q.lower() for q in queries] + ["genai", "gen ai", "generative ai", "agentic", "llm"]
    out = []
    for j in allj:
        blob = " ".join(str(j.get(k) or "") for k in ("postingTitle", "rolesResponsibilities", "technicalRequirement", "preferredSkills", "skills")).lower()
        if not any(w in blob for w in words): continue
        out.append({"company": c["name"], "title": j.get("postingTitle", ""), "location": f"{j.get('location','')}, {j.get('country','')}",
                    "url": "https://career.infosys.com/jobdesc?jobReferenceCode=" + j["referenceCode"], "posted": (j.get("createdOn") or "")[:10],
                    "_text": _text(" ".join(str(j.get(k) or "") for k in ("rolesResponsibilities", "technicalRequirement", "preferredSkills")))})
    return out

def infosys_detail(row):
    code = urllib.parse.parse_qs(urllib.parse.urlparse(row["url"]).query).get("jobReferenceCode", [""])[0]
    d = _j(_req(INFY + "getJobDesc?referenceCode=" + code, headers={"Referer": "https://career.infosys.com/"}))
    d = d[0] if isinstance(d, list) and d else (d or {})
    return _text(" ".join(str(d.get(k) or "") for k in ("postingDesc", "rolesResponsibilities", "techRequirement", "addResponsibility"))), d

# ------------------------------------------------------------------ Cognizant (server-drawn pages with JSON-LD)
def cognizant_list(c, queries):
    out = []
    for q in queries[:3]:
        s = _html("https://careers.cognizant.com/india-en/jobs/?keyword=" + urllib.parse.quote_plus(q) + "&location=India&cname=India&ccode=IN&pagesize=20")
        for cid, card in re.findall(r'<div class="card card-job" data-id="([^"]+)">(.*?)</ul>', s, re.S):
            t = re.search(r'href="([^"]+)">([^<]+)', card); li = re.findall(r'<li class="list-inline-item">\s*([^<]+?)\s*</li>', card)
            if t: out.append({"company": c["name"], "title": html.unescape(t.group(2)).strip(), "location": (html.unescape(li[0]) if li else "") + " | India",
                              "url": "https://careers.cognizant.com" + t.group(1), "posted": ""})
    return out

def page_ld_detail(row):
    p = _html(row["url"]); d = _ldjson(p)
    return _text(d.get("description", "")), d

# ------------------------------------------------------------------ LTIMindtree (RippleHire)
LTM_TOKEN = "xviyQvbnyYZdGtozXoNm"
def ltim_list(c, queries):
    out = []
    for q in queries[:3]:
        params = {"page": 0, "search": q, "token": LTM_TOKEN, "source": "CAREERSITE", "pagesize": 20, "geo": "India"}
        d = _j(_req("https://ltm.ripplehire.com/candidate/candidatejobsearch", urllib.parse.urlencode({"careerSiteUrlParams": json.dumps(params), "lang": "en"}),
                    headers={"Content-Type": "application/x-www-form-urlencoded; charset=UTF-8", "X-Requested-With": "XMLHttpRequest"}))
        for j in d.get("jobVoList") or []:
            out.append({"company": c["name"], "title": j.get("jobTitle", ""), "location": f"{j.get('locations','')}, {j.get('jobLocation','')} | India",
                        "url": f"https://ltm.ripplehire.com/candidate/?token={LTM_TOKEN}&lang=en&source=CAREERSITE#detail/job/{j['jobSeq']}", "posted": ""})
    return out

def ltim_detail(row):
    seq = row["url"].rsplit("/", 1)[-1]
    d = _j(_req(f"https://ltm.ripplehire.com/candidate/candidatejobdetail?token={LTM_TOKEN}&jobSeq={seq}&source=CAREERSITE&lang=en",
                headers={"X-Requested-With": "XMLHttpRequest"})).get("jobVO") or {}
    return _text(d.get("jobDesc", "")), d

# ------------------------------------------------------------------ Capgemini (its own job API)
def capgemini_list(c, queries):
    out = []
    for q in queries[:3]:
        d = _j(_req("https://cg-jobstream-api.azurewebsites.net/api/job-search?page=1&size=25&country_code=en-in&search=" + urllib.parse.quote(q)))
        for j in d.get("data") or []:
            out.append({"company": c["name"], "title": j.get("title", ""), "location": (j.get("location") or "") + " | India",
                        "url": f"https://www.capgemini.com/in-en/jobs/{j['ref']}+{j['source'].lower()}/", "posted": (j.get("indexed_at") or "")[:10],
                        "_text": _text(j.get("description", ""))})
    return out

# ------------------------------------------------------------------ Deloitte India: USI (Avature) and South Asia (SuccessFactors pages)
def deloitte_usi_list(c, queries):
    out = []
    for q in queries[:3]:
        s = _html("https://usijobs.deloitte.com/en_US/careersUSI/SearchJobs/" + urllib.parse.quote(q) + "?jobRecordsPerPage=20")
        for u, t, sub in re.findall(r'<a href="(https://usijobs\.deloitte\.com/en_US/careersUSI/JobDetail/[^"]+)" class="link">\s*([^<]+?)\s*</a>\s*</h3>\s*<div class="article__header__text__subtitle">(.*?)</div>', s, re.S):
            out.append({"company": c["name"], "title": html.unescape(t), "location": _text(sub).split("|")[-1].strip() + " | India", "url": u, "posted": ""})
    return out

def deloitte_sa_list(c, queries):
    out = []
    for q in queries[:3]:
        s = _html("https://southasiacareers.deloitte.com/search/?q=" + urllib.parse.quote_plus(q) + "&sortColumn=referencedate&sortDirection=desc")
        for r in re.findall(r'<tr class="data-row">(.*?)</tr>', s, re.S):
            t = re.search(r'class="jobTitle-link" href="([^"]+)">([^<]+)', r); l = re.search(r'class="jobLocation">\s*([^<]+)', r); d = re.search(r'class="jobDate">\s*([^<]+)', r)
            if t: out.append({"company": c["name"], "title": html.unescape(t.group(2)).strip(), "location": (l.group(1).strip() if l else "") + " | India",
                              "url": "https://southasiacareers.deloitte.com" + t.group(1), "posted": d.group(1).strip() if d else ""})
    return out

def sf_page_detail(row):
    p = _html(row["url"]); m = re.search(r'itemprop="description"[^>]*>', p)
    return (_text(p[m.end():m.end() + 30000]) if m else ""), {"title": (re.search(r"<title>([^<]+)", p) or [None, ""])[1]}

# ------------------------------------------------------------------ IBM (the search service its careers page uses)
def _ibm_search(q, size=20, url=None):
    must = [{"simple_query_string": {"query": f'"{q}"', "fields": ["keywords^1", "body^1", "url^2", "description^2", "h1s_content^2", "title^3", "field_text_01"]}}] if q else []
    if url:
        jid = (re.search(r"jobId=(\d+)", url) or re.search(r"(\d+)", url)).group(1)
        must = [{"simple_query_string": {"query": jid, "fields": ["url"]}}]
    filt = [{"term": {"field_keyword_05": "India"}}]
    body = {"appId": "careers", "scopes": ["careers2"], "query": {"bool": {"must": must, "filter": filt}}, "size": size, "from": 0,
            "sort": [{"dcdate": "desc"}], "lang": "zz", "localeSelector": {}, "sm": {"query": q or "", "lang": "zz"},
            "_source": ["title", "url", "body", "dcdate", "field_keyword_19", "field_keyword_05"]}
    d = _j(_req("https://www-api.ibm.com/search/api/v2", body, headers={"Origin": "https://www.ibm.com", "Referer": "https://www.ibm.com/careers/search"}))
    return [h["_source"] for h in d["hits"]["hits"]]

def ibm_list(c, queries):
    out = []
    for q in queries[:3]:
        for h in _ibm_search(q):
            out.append({"company": c["name"], "title": h.get("title", ""), "location": f"{h.get('field_keyword_19','')}, India",
                        "url": h["url"], "posted": (h.get("dcdate") or "")[:10], "_text": _text(h.get("body", ""))})
    return out

def ibm_detail(row):
    hits = [h for h in _ibm_search("", 3, row["url"]) if h.get("url") == row["url"]]
    return (_text(hits[0].get("body", "")) if hits else ""), (hits[0] if hits else {})

# ------------------------------------------------------------------ Amazon (amazon.jobs search feed)
def amazon_list(c, queries):
    out = []
    for q in queries[:3]:
        d = _j(_req("https://www.amazon.jobs/en/search.json?base_query=" + urllib.parse.quote(q) + "&country=" + c.get("country_code", "IND") + "&result_limit=50&offset=0&sort=relevant"))
        for j in d.get("jobs") or []:
            try: posted = datetime.datetime.strptime(" ".join((j.get("posted_date") or "").split()), "%B %d, %Y").date().isoformat()
            except Exception: posted = ""
            out.append({"company": c["name"], "title": j.get("title", ""), "location": (j.get("normalized_location") or j.get("location") or "") + " | India",
                        "url": "https://www.amazon.jobs" + j["job_path"], "posted": posted,
                        "_text": _text(" ".join(str(j.get(k) or "") for k in ("description", "basic_qualifications", "preferred_qualifications")))})
    return out

# ------------------------------------------------------------------ Eightfold career sites (Microsoft, Qualcomm, HSBC)
def _ef_session(base, domain):
    op = Session()
    _req(f"{base}/careers?domain={domain}", headers={"Accept": "text/html"}, sess=op)
    return op, {"Referer": f"{base}/careers?domain={domain}"}

def eightfold_list(c, queries):
    base, domain = c["base"], c["domain"]; op, hd = _ef_session(base, domain); out = []
    for q in queries[:3]:
        if c.get("classic"):
            d = _j(_req(f"{base}/api/apply/v2/jobs?domain={domain}&query={urllib.parse.quote(q)}&location={urllib.parse.quote(c.get('location','India'))}&start=0&num=10&sort_by=relevance", headers=hd, sess=op))
            for j in d.get("positions") or []:
                out.append({"company": c["name"], "title": j.get("name", ""), "location": " | ".join(j.get("locations") or [j.get("location", "")]),
                            "url": j.get("canonicalPositionUrl") or f"{base}/careers/job/{j['id']}", "posted": datetime.datetime.utcfromtimestamp(j["t_create"]).date().isoformat() if j.get("t_create") else ""})
        else:
            d = _j(_req(f"{base}/api/pcsx/search?domain={domain}&query={urllib.parse.quote(q)}&location={urllib.parse.quote(c.get('location','India'))}&start=0&sort_by=relevance", headers=hd, sess=op)).get("data") or {}
            for j in d.get("positions") or []:
                out.append({"company": c["name"], "title": j.get("name", ""), "location": " | ".join(j.get("locations") or []),
                            "url": base + j.get("positionUrl", f"/careers/job/{j['id']}"), "posted": datetime.datetime.utcfromtimestamp(j["postedTs"]).date().isoformat() if j.get("postedTs") else ""})
    return out

def eightfold_detail(row):
    u = urllib.parse.urlparse(row["url"]); base = f"{u.scheme}://{u.netloc}"; jid = u.path.rstrip("/").split("/")[-1]
    c = next((x for x in _companies() if x.get("ats") == "eightfold" and x["base"] == base), None)
    if not c: return "", {}
    op, hd = _ef_session(base, c["domain"])
    if c.get("classic"):
        d = _j(_req(f"{base}/api/apply/v2/jobs/{jid}?domain={c['domain']}", headers=hd, sess=op))
        return _text(d.get("job_description", "")), d
    d = _j(_req(f"{base}/api/pcsx/position_details?position_id={jid}&domain={c['domain']}&hl=en", headers=hd, sess=op)).get("data") or {}
    return _text(d.get("jobDescription", "")), d

# ------------------------------------------------------------------ Deutsche Bank (its careers site's job feed)
DB_API = "https://api-deutschebank.beesite.de"
def db_list(c, queries):
    out = []
    for q in queries[:3]:
        body = {"LanguageCode": "EN", "SearchParameters": {"FirstItem": 1, "CountItem": 50, "Sort": [{"Criterion": "PublicationStartDate", "Direction": "DESC"}],
                "MatchedObjectDescriptor": ["PositionID", "PositionTitle", "PositionURI", "PositionLocation.CountryName", "PositionLocation.CityName", "PublicationStartDate"]},
                "SearchCriteria": [{"CriterionName": "PositionLocation.Country", "CriterionValue": [c.get("country_id", "81")]}, {"CriterionName": "PositionTitle", "CriterionValue": [q]}]}
        d = _j(_req(DB_API + "/search/?data=" + urllib.parse.quote(json.dumps(body)), headers={"Origin": "https://careers.db.com", "Referer": "https://careers.db.com/"}))
        for it in ((d.get("SearchResult") or {}).get("SearchResultItems") or []):
            m = it.get("MatchedObjectDescriptor") or {}
            locs = ", ".join(f"{l.get('CityName','')}, {l.get('CountryName','')}" for l in (m.get("PositionLocation") or []))
            out.append({"company": c["name"], "title": m.get("PositionTitle", ""), "location": locs,
                        "url": f"https://careers.db.com/professionals/search-roles/#/professional/job/{m['PositionID']}", "posted": (m.get("PublicationStartDate") or "")[:10]})
    return out

def db_detail(row):
    jid = row["url"].rstrip("/").split("/")[-1]
    d = _j(_req(f"{DB_API}/jobhtml/{jid}.json", headers={"Origin": "https://careers.db.com", "Referer": "https://careers.db.com/"}))
    return _text(d.get("html", "")), d

# ------------------------------------------------------------------ Oracle Recruiting Cloud (Hexaware, Zensar and others)
def oracle_list(c, queries):
    out = []
    for q in queries[:3]:
        u = (f"https://{c['host']}/hcmRestApi/resources/latest/recruitingCEJobRequisitions?onlyData=true&expand=requisitionList.secondaryLocations"
             f"&finder=findReqs;siteNumber={c.get('site','CX_1')},limit=25,keyword={urllib.parse.quote(chr(34) + q + chr(34))}"
             + (f",locationId={c['location_id']}" if c.get("location_id") else "") + ",sortBy=POSTING_DATES_DESC")
        items = _j(_req(u)).get("items") or []
        for j in (items[0].get("requisitionList") if items else []) or []:
            out.append({"company": c["name"], "title": j.get("Title", ""), "location": j.get("PrimaryLocation", ""),
                        "url": (c.get("public_url") or f"https://{c['host']}/hcmUI/CandidateExperience/en/sites/{c.get('site','CX_1')}/job/{{id}}").replace("{id}", str(j["Id"])),
                        "posted": (j.get("PostedDate") or "")[:10]})
    return out

def _companies():
    try:
        import os
        with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "references", "companies.json")) as f: return json.load(f)["companies"]
    except Exception:
        return []

def _oracle_for(url):
    m = re.match(r"https://([^/]+)/hcmUI/CandidateExperience/en/sites/([^/]+)/job/(\d+)", url)
    if m: return m.groups()
    for c in _companies():
        if c.get("ats") == "oracle" and c.get("public_url"):
            pre = c["public_url"].split("{id}")[0]
            if url.startswith(pre): return c["host"], c.get("site", "CX_1"), url[len(pre):].strip("/").split("/")[0].split("?")[0]
    return None

def oracle_detail(row):
    host, site, jid = _oracle_for(row["url"])
    d = _j(_req(f"https://{host}/hcmRestApi/resources/latest/recruitingCEJobRequisitionDetails?expand=all&onlyData=true&finder=ById;Id=%22{jid}%22,siteNumber={site}"))
    d = (d.get("items") or [{}])[0]
    return _text(" ".join(str(d.get(k) or "") for k in ("ExternalDescriptionStr", "ExternalResponsibilitiesStr", "ExternalQualificationsStr"))), d

# ------------------------------------------------------------------ Zwayam (Persistent, Coforge)
def _multipart(fields):
    bd = "----fde" + uuid.uuid4().hex
    body = "".join(f'--{bd}\r\nContent-Disposition: form-data; name="{k}"\r\n\r\n{v}\r\n' for k, v in fields.items()) + f"--{bd}--\r\n"
    return body.encode(), "multipart/form-data; boundary=" + bd

def zwayam_list(c, queries):
    out = []
    for q in queries[:3]:
        cri = {"paginationStartNo": 0, "selectedCall": "sort", "sortCriteria": {"name": "modifiedDate", "isAscending": False},
               "anyOfTheseWords": q, "facetSelectionString": c.get("facet", {})}
        body, ct = _multipart({"filterCri": json.dumps(cri), "domain": c["domain"], "companyId": c["company_id"]})
        d = _j(_req("https://public.zwayam.com/jobs/search", body, headers={"Content-Type": ct, "Referer": f"https://{c['domain']}/"})).get("data") or {}
        for x in d.get("data") or []:
            j = x["_source"]
            posted = datetime.datetime.utcfromtimestamp(j["createdDate"] / 1000).date().isoformat() if j.get("createdDate") else ""
            out.append({"company": c["name"], "title": (j.get("jobTitle") or "").strip(),
                        "location": ", ".join(l.get("formattedLocation") or "" for l in (j.get("jobLocationRecord") or [])) + " | India",
                        "url": c["job_url_prefix"] + j["jobUrl"], "posted": posted, "_cid": str(j.get("companyId"))})
    return out

def zwayam_detail(row, c=None):
    for cc in ZWAYAM_SITES:
        if row["url"].startswith(cc["job_url_prefix"]): c = cc
    slug = row["url"][len(c["job_url_prefix"]):]
    d = _j(_req("https://public.zwayam.com/jobs-service/v1/jobs/careersite",
                {"jobUrl": slug, "externalSource": "CareerSite", "campusUrl": "empty", "companyId": c["numeric_id"]}, headers={"Referer": f"https://{c['domain']}/"}))
    return _text(d.get("longDescription", "")), d

ZWAYAM_SITES = [
    {"domain": "careers.persistent.com", "job_url_prefix": "https://careers.persistent.com/jobview/", "numeric_id": "16344"},
    {"domain": "careers.coforge.com", "job_url_prefix": "https://careers.coforge.com/coforge/jobview/", "numeric_id": "15173"},
]

# ------------------------------------------------------------------ dispatch
SITES = {
    "tcs": (tcs_list, tcs_detail), "infosys": (infosys_list, infosys_detail), "cognizant": (cognizant_list, page_ld_detail),
    "ltimindtree": (ltim_list, ltim_detail), "capgemini": (capgemini_list, None), "deloitte-usi": (deloitte_usi_list, page_ld_detail),
    "deloitte-southasia": (deloitte_sa_list, sf_page_detail), "ibm": (ibm_list, ibm_detail),
    "amazon": (amazon_list, None), "deutsche-bank": (db_list, db_detail),
}

def list_jobs(c, queries):
    if c["ats"] == "oracle": return oracle_list(c, queries)
    if c["ats"] == "eightfold": return eightfold_list(c, queries)
    if c["ats"] == "zwayam": return zwayam_list(c, queries)
    return SITES[c["site"]][0](c, queries)

def _which(url):
    h = urllib.parse.urlparse(url).netloc.lower()
    if "ibegin.tcsapps.com" in h: return tcs_detail
    if "career.infosys.com" in h: return infosys_detail
    if "careers.cognizant.com" in h or "usijobs.deloitte.com" in h: return page_ld_detail
    if "ltm.ripplehire.com" in h: return ltim_detail
    if "southasiacareers.deloitte.com" in h: return sf_page_detail
    if h.endswith("ibm.com") and "/careers/" in url: return ibm_detail
    if _oracle_for(url): return oracle_detail
    if h == "www.amazon.jobs": return None
    if h == "careers.db.com": return db_detail
    if any(x.get("ats") == "eightfold" and url.startswith(x["base"] + "/careers/job/") for x in _companies()): return eightfold_detail
    if any(url.startswith(z["job_url_prefix"]) for z in ZWAYAM_SITES): return zwayam_detail
    return None

def detail(row):
    """Full posting text for a row (or a bare {"url": ...}); "" when the site does not give it."""
    if row.get("_text"): return row["_text"]
    f = _which(row["url"])
    if not f: return ""
    try: return f(row)[0]
    except Exception: return ""

def check(url):
    """None when this module does not know the site; else (open, how, title)."""
    f = _which(url)
    if not f: return None
    try:
        text, d = f({"url": url})
    except urllib.error.HTTPError as e:
        return (False if e.code in (404, 410) else None), f"employer's job feed HTTP {e.code}", ""
    except Exception as e:
        return None, f"employer's job feed did not answer ({e.__class__.__name__})", ""
    title = ""
    if isinstance(d, dict):
        title = str(d.get("title") or d.get("Title") or d.get("jobTitle") or d.get("postingTitle") or "")
    ok = len(text) > 200
    return ok, ("employer's job feed: posting listed" if ok else "employer's job feed: posting not found"), title
