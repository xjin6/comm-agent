---
name: paper-fetcher
description: "Academic paper search and download assistant using Semantic Scholar and Sci-Hub. Triggers when user wants to search for papers, find literature, download PDFs, fetch papers by DOI/title/author, or says 'search paper', 'find paper', 'download paper', 'get PDF', 'Search literature', 'Download literature', 'Find papers', 'Search papers', 'Download PDF', 'Sci-Hub', 'Semantic Scholar'. Use this skill for any paper retrieval task."
metadata:
  version: "1.0"
  last_updated: "2026-04-06"
---

# Paper Fetcher — Semantic Scholar + Sci-Hub Academic Search & Download

## Quick Start

```
/paper-fetcher search "attention mechanism transformer"
/paper-fetcher doi 10.1145/3292500.3330919
/paper-fetcher author "Yann LeCun" limit 10
/paper-fetcher download "Attention Is All You Need"
```

---

## Trigger Conditions

### Triggers (activate this skill)
- User wants to **search** for papers by keyword / topic / title / author
- User wants to **download** a paper as PDF
- User provides a **DOI** and wants to retrieve it
- User mentions **Semantic Scholar**, **Sci-Hub**, or **S2**
- Keywords: "search paper", "find paper", "get PDF", "fetch paper", "download article"
- Chinese: "Search literature", "Download literature", "Find papers", "Search papers", "Download PDF", "Find articles", "Get full text"

### Does NOT Trigger
- User wants to *write* or *review* literature → use `lit-review` or `comm-lit-review`
- User wants to *analyze* or *synthesize* papers → use `deep-research`
- User asks for a citation format → use `skill-apa-reference-list`

---

## Modes

| Mode | Command | Description |
|------|---------|-------------|
| **search** | `search <query>` | Search Semantic Scholar by keyword/title/topic |
| **author** | `author <name>` | Find papers by a specific author |
| **doi** | `doi <DOI>` | Retrieve paper metadata by DOI |
| **download** | `download <title or DOI>` | Attempt full-text PDF via Sci-Hub |
| **batch** | `batch <file or list>` | Search/download multiple papers |
| **recommend** | `recommend <paper title>` | Find papers citing or similar to a given paper |

If no explicit mode is given, infer from context:
- DOI pattern detected → `doi` mode
- User provides a list → `batch` mode
- "similar to" / "citing" → `recommend` mode
- Otherwise → `search` mode

---

## Workflow

```
User Request
     │
     ▼
[Phase 1: Parse Request]
  Identify mode, extract query/DOI/author name
     │
     ▼
[Phase 1.5: Pre-Search User Confirmation]
  Ask user to confirm search parameters
     │
     ▼
[Phase 2: Semantic Scholar Search]
  Call S2 API → retrieve metadata, abstract, citations
     │
     ├─ Found ──► [Phase 3: Present Results]
     │              Show title, authors, year, abstract, citation count
     │              Ask: "Download PDF?" or "Search more?"
     │
     └─ Not found ► Broaden query, suggest alternatives
                         │
                         ▼
                   [Phase 4: PDF Download via Institutional Proxy & Sci-Hub]  (if requested)
                     Try Institutional Proxy / Sci-Hub mirrors → save PDF
                         ���
                         ├─ Success ──► Confirm save path
                         └─ Fail ──────► Report, offer Open Access fallback
```

---

## Phase 1: Parse Request & Strategy Formulation

**1. Extract from user input:**
- Topic/query intent
- Target constraints (Year, Limit, Downloads)

**2. Formulate Search Strategies & Keywords:**
If the user provides a broad topic (e.g., "transformer attention"), do NOT search immediately. Instead, present **2-3 search strategies/keyword combinations** for them to choose or modify. 

For example:
> "Based on your topic, I have drafted the following search strategies:
> **Strategy A (Core Technology):** `transformer AND "attention mechanism"` 
> **Strategy B (Applications):** `transformer AND (attention OR "self-attention") AND "natural language processing"`
> 
> You can:
> 1. Choose one of these strategies
> 2. Provide additional keywords to include or exclude (e.g., `+vision`, `-audio`)"

**Ask for clarification if ambiguous:**
> "Do you want to search for papers related to 'X', or download the PDF for a specific paper?"

---

## Phase 1.5: Pre-Search User Confirmation (Mandatory)

**Before executing any search or download, you MUST confirm the following parameters with the user:**

```
═══ Search Parameter Confirmation ═══

Search Strategy / Keywords: [User's chosen/modified strategy]
Time Range: [YYYY-YYYY] (Default: Last 5 years or user specified)

Sorting Method:
  1. By Relevance (relevance) — Prioritize best match with keywords (Recommended)
  2. By Citation Count (citationCount) — Prioritize classic and high-impact papers
  3. By Publication Year (year) — Prioritize the newest papers

Search Volume: [N] papers (Default suggestion: 30 papers. Options: 10 / 30 / 50 / 100)

Attempt Auto-Download PDF?
  1. Yes, download all possible (OA + proxy + Sci-Hub)
  2. Only download Open Access
  3. No download, just generate literature list

═══════════════════
```

**CRITICAL RULES FOR SEARCH EXECUTION:**
1. **Interactive Keyword Discussion**: Before finalizing the search, you MUST propose a search strategy and ask the user if they agree or want to modify it.
2. **Explicit User Approval**: The search may **ONLY** begin AFTER the user explicitly approves the parameters.

---

## Phase 2: Semantic Scholar API Search

Use the **Semantic Scholar Academic Graph API** (free, no key required for basic use).

### API Key Setup (recommended)

**At the start of every session, prompt the user:**

> "Does the user have a Semantic Scholar API Key? An API key increases the rate limit from 100 requests/5 minutes to 1 request/second, making it ideal for batch searches.
> - Apply for free: https://www.semanticscholar.org/product/api
> - Please enter it if you have one (press Enter to skip and use no-key mode):"

If user provides a key, store it in the session and include in all requests:
```python
S2_API_KEY = "<user_provided_key>"  # None if skipped
headers = {"x-api-key": S2_API_KEY} if S2_API_KEY else {}
```

If user skips, proceed without key and note the lower rate limit. If a 429 is hit mid-session, remind:
> "Current request rate limited (No API Key mode). You can apply for a free key to increase the limit: https://www.semanticscholar.org/product/api"

### Search by keyword/title

```python
import requests

def search_semantic_scholar(query, limit=10, year_range=None):
    url = "https://api.semanticscholar.org/graph/v1/paper/search"
    params = {
        "query": query,
        "limit": limit,
        "fields": "title,authors,year,abstract,citationCount,externalIds,openAccessPdf,url"
    }
    if year_range:
        params["year"] = year_range  # e.g., "2020-2024"
    
    resp = requests.get(url, params=params)
    return resp.json()
```

### Lookup by DOI

```python
def get_paper_by_doi(doi):
    url = f"https://api.semanticscholar.org/graph/v1/paper/DOI:{doi}"
    params = {
        "fields": "title,authors,year,abstract,citationCount,externalIds,openAccessPdf,references,citations"
    }
    resp = requests.get(url, params=params)
    return resp.json()
```

### Search by author

```python
def search_by_author(name, limit=10):
    # Step 1: find author ID
    url = "https://api.semanticscholar.org/graph/v1/author/search"
    params = {"query": name, "fields": "name,affiliations,paperCount,citationCount"}
    authors = requests.get(url, params=params).json()
    
    if not authors.get("data"):
        return None
    
    author_id = authors["data"][0]["authorId"]
    
    # Step 2: get author's papers
    paper_url = f"https://api.semanticscholar.org/graph/v1/author/{author_id}/papers"
    paper_params = {
        "limit": limit,
        "fields": "title,year,citationCount,abstract,externalIds,openAccessPdf"
    }
    return requests.get(paper_url, params=paper_params).json()
```

### Rate Limits
- Without API key: **100 requests/5 minutes**
- With API key (free): **1 request/second**
- If rate limited (429): wait 10s, retry once; if still failing, remind user to get an API key

---

## Phase 3: Present Results

Display results in a clean table:

```
找到 N 篇相关论文：

┌─ #1 ──────────────────────────────────────────────────────���───┐
│ 标题: Attention Is All You Need
│ 作者: Vaswani, A.; Shazeer, N.; Parmar, N. et al.
│ 年份: 2017 | 引用量: 87,432
│ 摘要: We propose a new simple network architecture, the Transformer...
│ 开放获取: ✅ PDF available
│ DOI: 10.48550/arXiv.1706.03762
└───────────────────────────────────────────────────────────────┘

┌─ #2 ──────���───────────────────��───────────────────────────────┐
│ ...
└───────────────────────────────────────────────────────────────┘

下一步：
  [D] 下载 PDF（输入序号，如 D1 D2 D3）
  [M] 搜索更多结果
  [R] 查看相关论文推荐
  [S] 重新搜索
```

**Always show:**
- Title, authors (truncated to 3 + "et al." if >3), year
- Citation count (credibility signal)
- Open access status (✅ free / 🔒 paywalled)
- DOI or arXiv ID if available

---

## Phase 4: PDF Download (Tiered Strategy)

> **Legal Note:** Sci-Hub operates in a legal gray area. This skill helps users access papers for personal research and educational purposes. Users are responsible for compliance with their local laws and institutional policies.

### Tier 1: Check Open Access first

If Semantic Scholar returned `openAccessPdf.url`, **always try this first** — it's legal and fast.

```python
def try_open_access(paper):
    if paper.get("openAccessPdf") and paper["openAccessPdf"].get("url"):
        return paper["openAccessPdf"]["url"]
    return None
```

Other free sources to check (in order):
1. arXiv (`arxiv.org/pdf/{arxiv_id}`)
2. PubMed Central (`ncbi.nlm.nih.gov/pmc/`)
3. Unpaywall API (`api.unpaywall.org/v2/{doi}?email=test@test.com`)
4. Semantic Scholar open access PDF

### Tier 2: Institutional Access (Library Proxy)

If Open Access fails, attempt to download using the user's institutional proxy (e.g., EZProxy) or provided session cookies if configured.

### Tier 3: Sci-Hub fallback

Only attempt Sci-Hub if previous tiers fail and user confirms they want to proceed. Add a 3-8s random delay between mirror attempts to prevent IP blocks.

```python
SCI_HUB_MIRRORS = [
    "https://sci-hub.se",
    "https://sci-hub.st",
    "https://sci-hub.ru",
]

def fetch_from_scihub(doi, save_dir):  # save_dir must be resolved and confirmed by user first
    import os, time, random
    from urllib.parse import urljoin
    from bs4 import BeautifulSoup
    
    headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"}
    
    for mirror in SCI_HUB_MIRRORS:
        try:
            url = f"{mirror}/{doi}"
            resp = requests.get(url, headers=headers, timeout=15)
            
            if resp.status_code != 200:
                continue
            
            soup = BeautifulSoup(resp.text, "html.parser")
            
            # Find the PDF iframe or embed
            pdf_url = None
            for tag in soup.find_all(["iframe", "embed", "a"]):
                src = tag.get("src") or tag.get("href", "")
                if ".pdf" in src or "download" in src:
                    pdf_url = src if src.startswith("http") else "https:" + src
                    break
            
            if not pdf_url:
                continue
            
            # Download the PDF
            time.sleep(random.uniform(3, 8))  # Be polite before downloading
            pdf_resp = requests.get(pdf_url, headers=headers, timeout=30)
            if pdf_resp.status_code == 200 and b"%PDF" in pdf_resp.content[:10]:
                os.makedirs(save_dir, exist_ok=True)
                filename = doi.replace("/", "_") + ".pdf"
                filepath = os.path.join(save_dir, filename)
                with open(filepath, "wb") as f:
                    f.write(pdf_resp.content)
                return filepath
            
        except Exception:
            continue
    
    return None  # All mirrors failed
```

### Tier 4: Manual Fallback Log & Export

If a paper cannot be downloaded automatically:
1. Log it to `_links.md` in the target folder with citation count, impact factor, and a `[ ] 已下载` checkbox for manual tracking.
2. Ensure it is included in a generated `.ris` or `.bib` export file so the user can import it to Zotero to fetch the PDF manually.

### Save Location

**Always ask the user before saving.** Present the default and let them confirm or override:

> "PDFs will be saved to the `library/` folder in the current directory (`{cwd}/library/`). Do you want to use this path or specify another location?"

- **Default:** `{cwd}/library/`, where `{cwd}` is the current working directory (obtained via `os.getcwd()`).
- **User override:** If the user provides a path, use their specified path (supports absolute and relative paths).
- **Never silently save** without showing the user the full resolved path and getting confirmation first.

```python
import os

def resolve_save_dir(user_input=None):
    if user_input:
        path = os.path.expanduser(user_input)  # handle ~/...
        return os.path.abspath(path)
    return os.path.join(os.getcwd(), "library")
```

### Filename Convention

```
{first_author_lastname}_{year}_{title_first_5_words}.pdf
# Example: Vaswani_2017_Attention_Is_All_You.pdf
```

---

## Phase 5: Batch Mode

When user provides multiple papers (list, file, or comma-separated):

```
Processing progress:
[1/5] ✅ Vaswani 2017 — Attention Is All You Need (Open Access)
[2/5] ✅ LeCun 2015 — Deep Learning (Sci-Hub)
[3/5] ⏳ Bengio 2013 — Representation Learning... (Downloading)
[4/5] ❌ Smith 2022 — Paywalled, no PDF found
[5/5] ✅ ...
```

**Batch input formats accepted:**
- Line-separated titles
- DOI list (one per line)
- CSV with `title` or `doi` column
- Numbered list from search results (e.g., "Download 1, 3, 5")

---

## Phase 6: Recommend Similar Papers

Using Semantic Scholar's recommendation endpoint:

```python
def get_recommendations(paper_id, limit=5):
    url = f"https://api.semanticscholar.org/recommendations/v1/papers/forpaper/{paper_id}"
    params = {"limit": limit, "fields": "title,authors,year,citationCount,abstract"}
    return requests.get(url, params=params).json()
```

Present as:
```
Recommended reading based on "Attention Is All You Need":

1. BERT: Pre-training of Deep Bidirectional Transformers... (Devlin et al., 2019, Citations: 45K)
2. GPT-3: Language Models are Few-Shot Learners (Brown et al., 2020, Citations: 22K)
...
```

---

## Tool Usage

| Tool | Purpose |
|------|---------|
| `Bash` | Run Python scripts for API calls and PDF download |
| `WebFetch` | Fetch Sci-Hub pages, check mirror availability |
| `WebSearch` | Find current Sci-Hub mirrors if known ones fail |
| `Read` | Read batch input files (CSV, txt) |
| `Write` | Save download logs, paper metadata |

### Python Dependencies

Check and install if missing:
```bash
pip install requests beautifulsoup4 lxml
```

---

## Failure Paths

| # | Failure | Severity | Recovery |
|---|---------|----------|----------|
| F1 | Semantic Scholar returns no results | Low | Broaden query, remove year filter, try alternate keywords |
| F2 | DOI not found in S2 | Medium | Try CrossRef API, Google Scholar via WebSearch |
| F3 | All Sci-Hub mirrors unreachable | High | Report to user; suggest Unpaywall, ResearchGate, email author |
| F4 | PDF download returns HTML (captcha/block) | Medium | Try next mirror; inform user to try manually |
| F5 | Rate limit hit (429) | Low | Wait 10s, retry once; suggest API key |
| F6 | PDF corrupted (< 10KB or not %PDF) | Medium | Retry with next mirror |
| F7 | Batch file format unrecognized | Low | Ask user to confirm format, show accepted formats |
| F8 | Paper is very new (< 3 months) | Low | May not be on Sci-Hub yet; try arXiv preprint |

---

## Practical Examples

### Example 1: Keyword Search

**User:** Help me search for papers related to transformer attention mechanism, from the last 5 years.

**Skill response:**
1. Parse: query = "transformer attention mechanism", year = "2020-2024"
2. Call S2 search API
3. Display top 10 results with citation counts
4. Offer download option

### Example 2: DOI Lookup + Download

**User:** Help me download 10.1145/3292500.3330919

**Skill response:**
1. Detect DOI pattern → `doi` mode
2. Fetch metadata from S2
3. Display paper info
4. Check open access → not available
5. Ask: "Would you like to download via Sci-Hub?"
6. Attempt Sci-Hub → save PDF

### Example 3: Batch Download

**User:** Help me download these papers:
- Attention Is All You Need
- BERT: Pre-training of Deep Bidirectional Transformers
- GPT-3: Language Models are Few-Shot Learners

**Skill response:**
1. Detect batch mode (multiple papers)
2. Search each one in S2 to find DOI
3. Attempt download for each
4. Show progress and summary

---

## Integration with Other Skills

| Skill | When to hand off |
|-------|-----------------|
| `lit-review` | After downloading papers, user wants to write a literature review |
| `deep-research` | User wants to analyze/synthesize the downloaded papers |
| `skill-apa-reference-list` | User wants to format citations from downloaded papers |
| `comm-lit-review` | Communication studies literature review using fetched papers |

### Handoff protocol
- Save paper metadata to `./library/metadata.json` (or the confirmed save directory)
- Save PDFs to `./library/` (or the confirmed save directory)
- Tell receiving skill: "Downloaded N papers to `./library/`, metadata available in `./library/metadata.json`"

---

## Metadata Output Format

After each search/download session, optionally save:

```json
{
  "session_date": "2026-04-06",
  "query": "transformer attention mechanism",
  "papers": [
    {
      "title": "Attention Is All You Need",
      "authors": ["Vaswani, A.", "Shazeer, N."],
      "year": 2017,
      "doi": "10.48550/arXiv.1706.03762",
      "citation_count": 87432,
      "local_pdf": "{user_confirmed_save_dir}/Vaswani_2017_Attention_Is_All_You.pdf",
      "source": "open_access",
      "abstract": "We propose a new simple network architecture..."
    }
  ]
}
```
