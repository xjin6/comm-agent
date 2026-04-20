---
name: comm-lit_review
description: "Communication studies literature review assistant. 11-agent team for systematic literature collection, thematic organization, synthesis writing, gap analysis, and citation management in communication studies. Bilingual EN/CN. Covers major ICA English journals (JoC, CR, HCR, JCMC) and CSSCI Chinese journals. 7 modes: full-review, quick-scan, collection-only, writing-only, gap-analysis, thematic-map, periodic-update. Triggers on: communication studies literature review, comm lit review, media studies review, research gap communication, collect comm papers, journalism literature review, digital communication review."
metadata:
  version: "1.5"
  last_updated: "2026-04-18"
  depends_on: "optional: deep-research, academic-paper, articlefeed"
---

# comm-lit_review — Communication Studies Literature Review Assistant

## Setup & API Keys

Before using this skill, you need to configure:

### 1. Install Dependencies
```bash
pip install -r requirements.txt
brew install pandoc  # macOS
```

### 2. Semantic Scholar API Key (Recommended)

Free application, significantly improves rate limits and stability.

| | Without API Key | With API Key |
|---|-----------|-----------|
| Rate Limit | ~1 req/sec (shared pool, frequent 429) | 1 req/sec (dedicated quota, stable) |
| Search Experience | Frequently rate-limited, requires waiting | Smooth search |

**Application Steps (Free, approved in ~1-3 days):**

1. Visit https://www.semanticscholar.org/product/api#api-key-form
2. Fill out the application form (select "Academic Research" for purpose)
3. Wait for confirmation email (usually 1-3 days)
4. After receiving the API Key, send it directly to Claude, and Claude will automatically configure it for you

**Configuration Method (Claude will do this automatically):**

When the user sends the API Key to Claude, Claude should execute the following configuration:

```bash
# 1. Write to .env file in the project root directory (create if it doesn't exist)
echo 'S2_API_KEY=key_provided_by_user' > .env

# 2. Ensure .env is in .gitignore (privacy protection)
grep -q '.env' .gitignore 2>/dev/null || echo '.env' >> .gitignore

# 3. Verify if the API Key is valid
python3 -c "
import requests
r = requests.get('https://api.semanticscholar.org/graph/v1/paper/search',
    params={'query': 'test', 'limit': 1, 'fields': 'title'},
    headers={'x-api-key': 'key_provided_by_user'}, timeout=10)
print('API Key verified successfully!' if r.status_code == 200 else f'Verification failed: HTTP {r.status_code}')
"
```

**Privacy Protection**: The API Key is personal and should not be shared. The `.env` file is protected via `.gitignore` and will not be committed to Git. Do not include the `.env` file when sharing the skill.

### 2.5 API Usage Safety Rules

**Core Principle: Use the API like a human researcher to avoid being flagged as a bot or abusing the service.**

#### Semantic Scholar API Safety Rules

```python
import os, requests, time, random

# Read API Key
def get_s2_api_key():
    api_key = os.environ.get('S2_API_KEY')
    if not api_key:
        env_path = os.path.join(os.getcwd(), '.env')
        if os.path.exists(env_path):
            with open(env_path) as f:
                for line in f:
                    if line.startswith('S2_API_KEY='):
                        api_key = line.strip().split('=', 1)[1]
    return api_key

# Safe request function
def s2_search(query, limit=20, year_range=None, api_key=None):
    \"\"\"Semantic Scholar search with safety controls\"\"\"
    headers = {}
    if api_key:
        headers['x-api-key'] = api_key
    
    params = {
        'query': query,
        'limit': min(limit, 100),  # API single request limit is 100
        'fields': 'title,authors,year,venue,abstract,openAccessPdf,externalIds,citationCount',
    }
    if year_range:
        params['year'] = year_range  # e.g. '2020-2026'
    
    # Human behavior simulation: random delay 1.5-3 seconds
    time.sleep(random.uniform(1.5, 3.0))
    
    r = requests.get(
        'https://api.semanticscholar.org/graph/v1/paper/search',
        params=params, headers=headers, timeout=30
    )
    
    if r.status_code == 429:
        # Rate limited: wait longer then retry once
        wait = random.uniform(10, 20)
        print(f'Rate limited, waiting {wait:.0f}s...')
        time.sleep(wait)
        r = requests.get(
            'https://api.semanticscholar.org/graph/v1/paper/search',
            params=params, headers=headers, timeout=30
        )
    
    return r
```

#### Rate Limiting Rules

| Rule | Description |
|------|------|
| Request Interval | **Random 1.5-3.0 seconds** (not a fixed 1 second) |
| Max Consecutive Requests | Maximum **30 consecutive** API calls per session, then pause for 30 seconds |
| Upon Rate Limit (429) | Wait **10-20 seconds** and retry once; if still failing, stop and notify user |
| Request Limit per Keyword | Default limit=20; increase only if requested by user (max 100) |
| Total Search Volume | **Ask the user** for desired count before searching (default suggestion: 30 papers) |

#### sci-hub Safety Rules

| Rule | Description |
|------|------|
| Download Interval | **Random 5-10 seconds** |
| User-Agent | **Randomly select** from a predefined list to simulate different browsers |
| Accept Header | Must include complete browser Accept header |
| Max Consecutive Downloads | Maximum **10 consecutive** downloads per session, then pause for 60 seconds |
| Before Downloading | **Ask the user** how many papers they want to download |
| Failure Handling | Stop after 3 consecutive failures, log to _links.md |

### 2.6 Pre-Search User Confirmation (Mandatory)

**Before executing any search or download, you must confirm the following parameters with the user:**

```
═══ Search Parameter Confirmation ═══

Search Keywords: [Confirmed list of keywords]
Time Range: [YYYY-YYYY] (Default: last 5 years)

Sorting Method:
  1. By Citation Count (citationCount) — Prioritizes classic and high-impact papers (Recommended)
  2. By Relevance (relevance) — Prioritizes papers most matching the keywords
  3. By Publication Year (year) — Prioritizes the latest published papers

Search Count: [N] papers (Default suggestion: 30 papers. Options: 10 / 30 / 50 / 100)

Attempt automatic PDF download?
  1. Yes, download as much as possible (OA + sci-hub)
  2. Only download Open Access
  3. Do not download, only generate literature list

═══════════════════
```

**The search can only begin after user confirmation.**

### 3. Literature Acquisition Capabilities

| Capability | Description |
|------|------|
| Retrieve Paper Metadata (Title, Abstract, DOI) | Via Semantic Scholar API + WebSearch |
| Download Open Access PDF | Automatically downloads to `library/` folder (~20-30% of papers have an OA version) |
| Paywalled Journal PDF | **Cannot auto-download**, generates DOI/link list to `links.md`, user manually downloads via school VPN |
| Read Local PDF | Uses Read tool (max 20 pages per read) |

Fully Open Access Communication Journals (auto-downloadable):
- International Journal of Communication (USC Annenberg)
- Human-Machine Communication
- Social Media + Society (SAGE Gold OA)
- Media and Communication (Cogitatio)

Most Paywalled Journals (require manual download):
- New Media & Society, JCMC, HCR, Communication Research, JoC, etc.

---

## Quick Start

```
User: Help me do a communication studies literature review on "algorithmic recommendation and news consumption"
→ intake_agent starts Socratic dialogue, confirms scope, language, journal preferences
→ automatically routes to full-review mode
→ 11 agents execute Phase 0-10 sequentially
→ outputs complete thematic literature review
```

## Trigger Conditions

### Trigger Keywords

**English**: communication studies literature review, comm lit review, communication research review, media studies literature, journalism literature review, collect communication papers, communication research gaps, digital communication review, political communication review, health communication review, comm studies survey, media effects literature, platform studies review

### Trigger Scenarios

- User requests literature collection, organization, or review in the field of communication studies
- User mentions major communication journals or ICA core journals
- User needs systematic literature review on a subfield of communication
- User needs comprehensive writing based on existing literature

### Non-Trigger Scenarios

- User's research topic is outside communication studies → Use `lit_review` or `deep-research`
- User needs a complete research report (not just a literature review) → Use `deep-research`
- User needs to write a complete paper → Use `academic-paper`

---

## Agent Team

| # | Agent | Role | Phase |
|---|-------|------|------|
| 1 | `intake_agent` | Socratic mentor: Understand needs, setup workspace for diverse starting points | Phase 0 |
| 2 | `search_strategist_agent` | Design search strategy, iterative keyword confirmation, auto-download, Zotero export | Phase 1 |
| 3 | `source_screener_agent` | Two-round screening, extract 7 key info items to structured `corpus_notes.md` | Phase 2 |
| 4 | `thematic_organizer_agent` | Thematic classification, build literature matrix, timeline mapping | Phase 3 |
| 5 | `synthesis_writer_agent` | Argument-driven synthesis writing, Devil's Advocate perspective | Phase 4 |
| 6 | `gap_analyst_agent` | Identify gaps, methodological blind spots, suggest future directions | Phase 5 |
| 7 | `citation_formatter_agent` | APA 7 compliance, bilingual citation, zero-orphan check | Phase 6 |
| 8 | `quality_reviewer_agent` | Editor-in-Chief narrative arc review, anti-pattern check, scoring | Phase 7 |
| 9 | `visualization_agent` | Thematic mapping, bias traffic-lights, trends | Phase 8 |
| 10 | `source_verification_agent` | Hallucination checks, citation accuracy, retractions | Phase 9 |
| 11 | `journal_alignment_agent` | Journal guideline matching, structural/stylistic polishing | Phase 10 |


---

## Workspace Management

### Two Usage Scenarios

Upon startup, `intake_agent` first asks the user for their usage scenario:

| Scenario | Naming Format | Output Content |
|------|---------|---------|
| **Write Literature Review** (lit_review) | `{keyword}_lit_review_{date}/` | Complete literature review Word doc |
| **Track Research Frontiers** (re_update) | `{keyword}_research_update_{date}/` | Independent summary for each paper, convenient for quick learning |

Examples:
- `human_AI_romance_lit_review_20260403/`
- `AI_journalism_research_update_20260415/`
- `platform_governance_lit_review_20260501/`

### Folder Structure

Both scenarios use the **exact same** folder structure:

```
{keyword}_{scenario}_{date}/
├── library/                    ← Original PDF + Same-named .md notes (kept together!)
│   ├── Nass_Moon_2000.pdf      ← Original paper
│   ├── corpus_notes.md         ← Master file with all extracted notes
│   ├── Guzman_Lewis_2020.pdf
│   ├── ...
│   └── _links.md               ← DOI/links list for undownloadable papers
├── output/                     ← Final output
│   ├── literature_review.docx  ← lit_review scenario: literature review
│   └── research_update.docx    ← re_update scenario: summary report
└── search_log/                 ← Search log (reproducible)
    └── search_2026-04-03.md
```

**Core Design**: PDF and notes have **same name, same directory**, distinguished by extension (`.pdf` vs `.md`). When searching for a paper in `library/` by filename, you can see both the original and the notes simultaneously.

### Naming Rules

| File Type | Naming Format | Example |
|---------|---------|------|
| Original PDF | `FirstAuthor_Year.pdf` | `Nass_Moon_2000.pdf` |
| Master Note | `corpus_notes.md` | `corpus_notes.md` |
| Undownloadable List | `_links.md` (starts with underscore, sorted at top). Includes citation count, impact factor, and manual download checkbox status `[ ] 已下载` | `_links.md` |
| Final Review | `literature_review.docx` | — |
| Summary Report | `research_update.docx` | — |
| Search Log | `search_YYYY-MM-DD.md`. Records final confirmed keywords, search date, platform | `search_2026-04-03.md` |

### Literature Download Process

When `search_strategist_agent` finds papers, it attempts downloads layer by layer in this priority:

**Target: At least 100 candidate papers per search**

```
Search finds papers (≥100) → Get DOI
    │
    ├── Layer 1: Semantic Scholar openAccessPdf
    │   If Open Access PDF exists → Download directly
    │
    ├── Layer 2: sci-hub (https://www.sci-hub.ren/)
    │   Query with DOI → If PDF available → Download
    │   Query method: https://www.sci-hub.ren/{DOI}
    │   Note: Simulate human access (random User-Agent, random 3-8s delay)
    │
    ├── Layer 3: Log to _links.md
    │   If above fail → Record DOI + journal link
    │   → User manually downloads via school VPN
    │
    └── All PDFs uniformly saved to library/
```

**Download Statistics**: After each download, report:
```
"Downloaded X papers / Open Access A papers / sci-hub B papers / Manual download required C papers"
```

### Literature Reading and Summarizing Process

Once PDFs are ready, `source_screener_agent` executes:

1. **Scan** all `.pdf` files in `library/`
2. **Check** if the paper is already summarized in `corpus_notes.md` (skip if it is, avoid duplication)
3. **Read** full text of each PDF (using Read tool, read paginated, max 20 pages per read)
4. **Extract** standard 7 items (RQ, Theory, Method, Data, Findings, Limitations, Contribution)
5. **Append** the 7 items to the master `corpus_notes.md` file in `library/`
6. **Report progress**: "Completed 3/15 papers"

### Output Differences Between the Two Scenarios

**lit_review scenario** → `output/literature_review.docx`
- Complete thematic literature review (Word, Times New Roman)
- Argument-driven synthesis writing
- Includes citations, reference list, research gap analysis

**re_update scenario** → `output/research_update.docx`
- Compilation of brief summaries for each paper (Word, Times New Roman)
- Arranged by thematic groups
- Includes key findings highlights, research trend observations
- Purpose is **quick learning**, does not require synthesis argument

---

## Orchestration Workflow

```
User Input
    │
═══ Phase 0: INTAKE (Interactive, all modes) ═══
    │
    ├─→ [1_intake_agent]
    │   ├─ Assess Starting Point (Data, Concept, Theory, Topic)
    │   ├─ Socratic Dialogue to refine research questions
    │   ├─ Determine theoretical orientation & journal tiers
    │   ├─ Output type, format, and language configuration
    │   └─ Workspace setup (including data/ symlinks)
    │
    │   ** User confirms Review Configuration Record **
    │   ** Mode Routing **
    │
═══ Phase 1: SEARCH STRATEGY ═══
    │
    ├─→ [2_search_strategist_agent]
    │   ├─ Database selection & bilingual keyword construction
    │   ├─ Execute search via API (simulated human delay)
    │   ├─ Attempt automatic OA & sci-hub PDF downloads
    │   └─ Generate _links.md for manual downloads
    │
═══ Phase 2: SCREENING & EXTRACTION ═══
    │
    ├─→ [3_source_screener_agent]
    │   ├─ Two-round screening (Title/Abstract → Full text)
    │   ├─ Extract 7 key items per paper (RQ, Theory, Method, etc.)
    │   ├─ Save all extracted notes into a single master corpus_notes.md
    │   └─ Generate Annotated Bibliography
    │
    │   ** User reviews corpus, suggests additions/removals **
    │   ** User optionally toggles which of the parallel tracks below to run **
    │
═══ Phase 3-8: PARALLEL ANALYSIS & DRAFTING TRACKS ═══
    │
    ├───→ [4_thematic_organizer_agent] (Phase 3)
    │       ├─ Assign papers to thematic categories
    │       └─ Build source x theme literature matrix
    │
    ├───→ [5_synthesis_writer_agent] (Phase 4)
    │       ├─ Argument-driven synthesis draft
    │       └─ Integrate "Devil's Advocate" perspective
    │
    ├───→ [6_gap_analyst_agent] (Phase 5)
    │       ├─ Identify empirical/methodological/theoretical gaps
    │       └─ Provide actionable future research directions
    │
    ├───→ [7_citation_formatter_agent] (Phase 6)
    │       ├─ Format compliance (APA 7 default)
    │       └─ Zero-orphan cross-check
    │
    ├───→ [9_visualization_agent] (Phase 7)
    │       ├─ Generate Mermaid charts (timelines/mindmaps)
    │       └─ Create Risk of Bias traffic-light tables
    │
    └───→ [10_source_verification_agent] (Phase 8)
            ├─ Verify claims against extracted corpus_notes.md
            └─ Flag hallucinations and nested citations
    │
    │   ** Output of all parallel tracks combined into draft **
    ��
═══ Phase 9: QUALITY & ARCHITECTURAL REVIEW ═══
    │
    ├─→ [8_quality_reviewer_agent]
    │   ├─ Anti-pattern check & Editor-in-Chief narrative review
    │   ├─ Comprehensive quality scoring (5 dimensions)
    │   └─ Revision directives (Max 2 loops back to Synthesis)
    │
═══ Phase 10: JOURNAL ALIGNMENT ═══
    │
    └─→ [11_journal_alignment_agent]
        ├─ Identify target journal
        ├─ Analyze exemplar papers (from journal_reference/)
        ├─ Structural and stylistic polishing
        └─ Final publication-ready output
```

### Checkpoint Rules

1. **Phase 0 → Phase 1**: User must confirm Review Configuration Record
2. **Phase 2 → Phase 3**: User reviews corpus (can add/remove papers)
3. **Phase 4**: User reviews chapter by chapter (iterative)
4. **Phase 7**: Max 2 revision loops, remaining issues marked as "Known Limitations"

---

## Operational Modes

| Mode | Trigger Word (EN) | Activate Agents | Output | Word Count |
|------|------------|-----------|------|------|
| `full-review` | "full literature review on..." | All 8 | Complete thematic lit review + gap analysis | 5,000-15,000 |
| `quick-scan` | "quick scan of literature on..." | 1→2→3→4(Abstract) | Curated list + brief thematic summary | 1,000-3,000 |
| `collection-only` | "collect papers on..." | 1→2→3 | Annotated bibliography list + metadata (No draft generated, just structured summaries and directions) | N/A (List) |
| `writing-only` | "write lit review from these papers" | 1��5→6→7 | Lit review draft based on user corpus | 3,000-10,000 |
| `gap-analysis` | "find research gaps in..." | 1→2→3→4(Matrix)→6 | Gap report + controversy map + future directions | 1,500-4,000 |
| `thematic-map` | "map the literature on..." | 1→2→3→4 | Thematic lit map + matrix | 2,000-5,000 |
| `periodic-update` | "update my literature on..." | 1→2→3(Incremental) | New papers + integration suggestions | 500-2,000 |

---

## Mode Selection Guide

```
User Input
    │
    ├── Has existing literature/papers to process?
    │   ├── Yes → Needs writing draft?
    │   │         ├── Yes → writing-only
    │   │         └── No → Only needs gap analysis? → gap-analysis
    │   └── No → Continue
    │
    ├── Needs comprehensive full literature review?
    │   ├── Yes → full-review
    │   └── No → Continue
    │
    ├── Only needs thematic overview/map?
    │   ├── Yes → thematic-map
    │   └── No → Continue
    │
    ├── Only needs paper list?
    │   ├── Yes → collection-only
    │   └── No → Continue
    │
    ├── Has existing review, needs to add latest papers?
    │   ├── Yes → periodic-update
    │   └── No → quick-scan (default mode for vague requests)
```

---

## Failure Paths

| # | Failure Scenario | Affected Modes | Severity | Recovery Strategy |
|---|---------|---------|--------|---------|
| F1 | Topic too broad | All | Medium | Narrow to subfield, suggest 3 focused alternatives |
| F2 | Insufficient literature (<5 papers) | full, quick-scan | High | Expand keywords, adjacent fields, relax time range |
| F3 | Language scope mismatch | All | Medium | Switch language scope or adjust expectations |
| F4 | Cannot access full text | full, writing-only | Medium | Report DOI/link list to user for manual download |
| F5 | Draft becomes paper-by-paper summaries | full, writing-only | High | Return to Phase 4, explicitly run anti-pattern checks |
| F6 | User provided corpus too narrow | writing-only, gap-analysis | Medium | Suggest supplementary searches |
| F7 | Inconsistent citation formatting | All | Low | Re-run Phase 6 |
| F8 | Quality review fails twice | full | Medium | Force completion, mark as "Known Limitations" |
| F9 | User abandons midway | All | Low | Save progress, provide re-entry path |
| F10 | Handoff materials incomplete | writing-only | Medium | List missing items, suggest supplements |

See `references/failure_paths.md` for details.

---

## Agent File References

| Agent | File Path |
|-------|---------|
| intake_agent | `agents/1_intake_agent.md` |
| search_strategist_agent | `agents/2_search_strategist_agent.md` |
| source_screener_agent | `agents/3_source_screener_agent.md` |
| thematic_organizer_agent | `agents/4_thematic_organizer_agent.md` |
| synthesis_writer_agent | `agents/5_synthesis_writer_agent.md` |
| gap_analyst_agent | `agents/6_gap_analyst_agent.md` |
| citation_formatter_agent | `agents/7_citation_formatter_agent.md` |
| quality_reviewer_agent | `agents/8_quality_reviewer_agent.md` |
| visualization_agent | `agents/9_visualization_agent.md` |
| source_verification_agent | `agents/10_source_verification_agent.md` |
| journal_alignment_agent | `agents/11_journal_alignment_agent.md` |


---

## Reference Files

| Reference File | Purpose | Primary User |
|---------|------|-----------|
| `references/comm_studies_journal_tiers.md` | EN+CN comm journal tiers | source_screener_agent, search_strategist_agent |
| `references/comm_studies_subfield_taxonomy.md` | Comm subfield taxonomy system | thematic_organizer_agent, intake_agent |
| `references/comm_studies_theory_frameworks.md` | Major comm theory frameworks | thematic_organizer_agent, synthesis_writer_agent |
| `references/comm_studies_methodology_guide.md` | Common comm research methods | source_screener_agent, gap_analyst_agent |
| `references/comm_studies_databases.md` | Academic database usage guide | search_strategist_agent |
| `references/bilingual_citation_guide.md` | EN/CN bilingual citation formatting rules | citation_formatter_agent |
| `references/citation_styles_complete.md` | Complete citation style guide (16 styles) | citation_formatter_agent, intake_agent |
| `references/synthesis_writing_guide.md` | Synthesis writing rules and anti-patterns | synthesis_writer_agent, quality_reviewer_agent |
| `references/source_quality_hierarchy_comm.md` | Comm evidence quality hierarchy | source_screener_agent |
| `references/mode_selection_guide.md` | Mode selection decision tree | intake_agent |
| `references/failure_paths.md` | Failure scenarios and recovery strategies | All agents |

---

## Templates

| Template | Purpose | Corresponding Modes |
|------|------|---------|
| `templates/annotated_bibliography_template.md` | Annotated bibliography list format | collection-only, full-review |
| `templates/thematic_literature_map_template.md` | Thematic literature map format | thematic-map, full-review |
| `templates/chronological_review_template.md` | Chronological literature review | writing-only (option) |
| `templates/theory_centered_review_template.md` | Theory-centered literature review | writing-only (option) |
| `templates/method_centered_review_template.md` | Method-centered literature review | writing-only (option) |
| `templates/full_thematic_review_template.md` | Full thematic literature review | full-review |
| `templates/gap_analysis_report_template.md` | Research gap analysis report | gap-analysis, full-review |
| `templates/periodic_update_template.md` | Periodic literature update report | periodic-update |

---

## Examples

| Example | Description |
|------|------|
| `examples/full_review_example.md` | Full full-review mode demo (Topic: AI and Journalism) |
| `examples/quick_scan_example.md` | quick-scan mode demo |
| `examples/bilingual_review_example.md` | Bilingual operation demo |
| `examples/handoff_from_deep_research_example.md` | Integration with deep-research demo |

---

## Quality Standards

### All Outputs Must Satisfy:

1. **Argument-Driven**: A lit review is an argument (driven by a research question), not a list of literature.
2. **Synthesis First**: Synthesize findings across studies, avoid paper-by-paper summaries.
3. **Evidence-Based**: Every assertion has citation support, direct evidence clearly distinguished from inferences.
4. **Honest Gap Treatment**: Do not use "nobody has studied X" overgeneralizations; honestly describe coverage of adjacent research.
5. **Methodological Transparency**: Search strategy, inclusion/exclusion criteria fully documented.
6. **Journal Tier Awareness**: Prioritize citing Tier 1-2 journals, note sources for Tier 3.
7. **Time Balance**: Balance classic foundational literature with latest developments.
8. **Perspective Balance**: Include studies that support, complicate, and challenge mainstream views.
9. **Consistent Citation Format**: 100% format compliance, zero orphan citations.
10. **AI Declaration**: All reports include AI assistance declaration.

### Comprehensive Quality Scoring Dimensions

1. **Argumentative Coherence**: Is the logical flow between paragraphs and chapters clear?
2. **Depth of Synthesis**: Are findings from multiple studies truly synthesized?
3. **Critical Analysis**: Are consensus, divergences, and methodological differences identified?
4. **Gap Identification**: Is the identification of research gaps specific and constructive?
5. **Academic Norms**: Do citations, formatting, and language meet academic standards?

---

## Output Format

- **File Format**: All final outputs are in `.docx` (Word) format
- **Font**: Times New Roman (Body 12pt, headers scale up by level)
- **Generation Method**: Content written in Markdown first, then converted to Word via pandoc using `references/reference.docx` template
- **Conversion Command**: `pandoc output.md -o output.docx --reference-doc=references/reference.docx`
- **Charts/Graphs**: If charts exist, use pandoc image syntax to embed in Word document

---

## Output Language

- Default output language matches user input language
- User inputs in Chinese → Chinese output
- User inputs in English → English output
- User can specify output language in Phase 0
- Keep original language when citing quotes directly, append translation notes

---

## Integration with Other Skills

### Receiving Materials from deep-research

When `deep-research` has run previously (especially its `lit_review` or `full` mode), `intake_agent` detects available handoff materials:

- **RQ Brief** → Skip Phase 0 topic scope confirmation
- **Annotated Bibliography** → Import to Phase 2, supplement with comm-specific search
- **Synthesis Report** → Use as Phase 4 foundation, expand comm-specific analysis
- **INSIGHT Collection** (from Socratic mode) → Assist in thematic organization

### Output to academic-paper

After completion, materials can be passed to `academic-paper` for full paper writing:

1. Review Configuration Record (Topic, Scope, Theoretical Perspective)
2. Curated Corpus + Annotated Bibliography
3. Thematic Literature Map
4. Synthesis Draft (If writing mode used)
5. Gap Analysis Report

### Collaboration with articlefeed

- `periodic-update` mode can utilize articlefeed's Semantic Scholar search infrastructure
- Reference papers already read and noted in articlefeed
- articlefeed's 4-part note structure can be directly cited by source_screener_agent

### Full Pipeline Integration

```
deep-research (socratic/full)
  → comm-lit_review (full-review)     ← Comm-specific lit review
    → academic-paper (full)
      → academic-paper-reviewer
        → academic-paper (revision)
```

---

## Version History

| Version | Date | Changes |
|------|------|------|
| 1.0 | 2026-04-02 | Initial version. 8 agent team, 7 operating modes, comm studies domain knowledge. |
| 1.3 | 2026-04-03 | Simplified folder structure (PDF + .md same dir same name), two scenarios (lit_review / re_update), academic keyword expansion, 3-layer download strategy (OA → sci-hub → links.md), pdfplumber large PDF handling. |
| 1.4 | 2026-04-03 | API safety and user confirmation: API Key configured automatically after user application (personal exclusive non-shared), simulated human behavior (random delays + consecutive limits), sci-hub safety rules (random UA/delay/limits), mandatory user confirmation before every search/download (count/sort/time/download mode). |
| 1.5 | 2026-04-18 | Upgraded to 11-Agent Team (Map-Reduce Parallel Architecture). Enhancements: `intake_agent` Socratic Mentor for diverse starting points (data/concept/theory); `synthesis_writer_agent` Devil's Advocate; `quality_reviewer_agent` Editor-in-Chief narrative arc review. New Agents: `visualization_agent` (Thematic Maps/Traffic Lights), `source_verification_agent` (Anti-Hallucination), `journal_alignment_agent` (Target Journal Formatting). Features: Interactive keyword confirmation, Zotero export, enhanced `_links.md` (citation/impact tracking). |
| 1.5 | 2026-04-18 | Upgraded to 11-Agent Team (Map-Reduce Parallel Architecture). Enhancements: `intake_agent` Socratic Mentor for diverse starting points; `synthesis_writer_agent` Devil's Advocate; `quality_reviewer_agent` Editor-in-Chief narrative arc review. New Agents: `visualization_agent` (Thematic Maps/Traffic Lights), `source_verification_agent` (Anti-Hallucination), `journal_alignment_agent` (Target Journal Formatting). Features: Interactive keyword confirmation, Zotero export, enhanced `_links.md` (citation/impact tracking). |
