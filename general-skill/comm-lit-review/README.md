# comm-lit-review — Communication Studies Literature Review Assistant

Communication Studies Literature Review Assistant

---

## How to Trigger

This skill is **keyword-triggered** — describe what you need in natural language and it activates automatically. No slash command needed.

### Trigger Examples

**English:**
```
"Help me do a communication studies literature review on [topic]"
"Collect papers on [topic] in communication journals"
"Scan recent literature on [topic]"
"Read and summarize the PDFs in my papers folder"
"Find research gaps in [topic]"
"Update my literature on [topic] with recent publications"
"Map the literature on [topic]"
```

### Trigger Keywords

**English**: communication studies literature review, comm lit review, media studies literature, journalism literature review, collect communication papers, communication research gaps, digital communication review, political communication review, health communication review

### Will NOT Trigger When

| Scenario | Use Instead |
|----------------|----------------------|
| Topic outside communication studies | `lit-review` or `deep-research` |
| Need full research report | `deep-research` |
| Need to write a complete paper | `academic-paper` |

---

## What This Skill Can Do

### Core Capabilities

| Capability | Description |
|-------------------|-------------------|
| **Literature Search** | Bilingual search via Semantic Scholar API + WebSearch, covers SSCI and CSSCI journals |
| **Auto-Download & Zotero** | Downloads OA & paywalled PDFs via institutional cookies/proxies. Syncs with Zotero. |
| **PDF Reading** | Reads downloaded PDFs, extracts structured information |
| **Master Summary** | Compiles 7 key fields for all papers into a single `corpus_notes.md` |
| **Thematic Organization** | Clusters papers by theme, builds literature matrix |
| **Synthesis Writing** | Argument-driven lit review writing, outputs Word (.docx) |
| **Gap Analysis** | Identifies gaps, maps controversies, suggests directions |
| **Citation Management** | 16 citation styles supported, bilingual citations, zero-orphan checks |
| **Periodic Updates** | Tracks latest publications, downloads + summarizes new papers |

### 7 Key Fields Per Paper

| # | Field | Description |
|---|------|---------|
| 1 | Research Question | What the paper tries to answer |
| 2 | Theoretical Framework | Theories used |
| 3 | Methodology | Research design and methods |
| 4 | Data/Sources | Sample, data type, Time Range |
| 5 | Key Findings | Core results (2-3 sentences) |
| 6 | Limitations | Shortcomings acknowledged by authors |
| 7 | Contribution | How it advances the field |

### 7 Operating Modes

| Mode | Trigger | What It Does | Output |
|-------------|-----------------|--------------------|--------------| 
| `full-review` | "full literature review" | Full pipeline | Complete lit review in Word (5k-15k words) |
| `quick-scan` | "quick scan" | Curated list + summary | Summary Word (1k-3k words) |
| `collection-only` | "collect papers" | Search & organize only | Annotated bibliography Word (No draft generated, just structured summaries and directions) |
| `writing-only` | "write from these" | Write from user papers | Draft Word (3k-10k words) |
| `gap-analysis` | "research gaps" | Identify gaps & directions | Gap report Word (1.5k-4k words) |
| `thematic-map` | "map the literature" | Theme clustering & matrix | Map Word |
| `periodic-update` | "update literature" | Find & summarize recent papers | Update report Word |

---

## Workspace Structure

On first run, the skill auto-creates this folder structure:

```
your_project/
├── library/                 ← PDFs by month
│   ├── 2026-04/
│   │   ├── downloaded/      ← Auto-downloaded OA PDF + manual PDF
│   │   └── _links.md        ← DOI/links for paywalled papers (use VPN). Includes manual download checkboxes `[ ]`, citations, and impact factors.
│   └─�� ...
├── data/                    ← Symlinks to user's external datasets/codebooks

├── output/                  ← Final reports
│   ├── literature_review.docx
│   ├── annotated_bibliography.docx
│   └── gap_analysis.docx
├── reading_notes/           ← Your personal notes
└── search_log/              ← Search records
    └── search_2026-04-03.md   (Records final keywords, date, platform)
```

### Typical Workflow

```
1. You say:            "Help me do a comm lit review on AI companions"
2. Skill creates workspace folders
3. Searches via Semantic Scholar + WebSearch
4. Auto-downloads OA PDFs to library/
5. Saves links for paywalled papers to _links.md → you download via VPN
6. You put PDFs in library/ folder
7. Reads each PDF → appends summary to corpus_notes.md
8. Organizes by theme → literature matrix
9. Writes synthesis → literature_review.docx in output/
```

---

## Installation

### Project-Level Installation
Already at `.claude/skills/comm-lit-review/`. Only available in this project.

### Global Installation (via Symlink)
```bash
mkdir -p ~/.claude/skills
ln -s /path/to/your/project/.claude/skills/comm-lit-review ~/.claude/skills/comm-lit-review
```
Symlink: triggers from any directory, edits to project copy auto-sync globally.

### Dependencies

```bash
# 1. Python packages
pip install -r requirements.txt

# 2. pandoc (Markdown -> Word conversion)
# macOS:
brew install pandoc
# Linux:
sudo apt install pandoc
# Windows:
choco install pandoc

# 3. (Recommended) Free API key — greatly improves search stability
#   Apply: https://www.semanticscholar.org/product/api#api-key-form
#   After receiving, send it to Claude, who will auto-configure .env

# 4. Verify
python -c "import pdfplumber, semanticscholar, bertopic, docx; print('All good!')"
pandoc --version
```

**Why the API key?**

| | Without API Key | With API Key |
|---|---------------------|-------------------|
| Rate | Shared pool, frequent 429 | 1 req/sec Dedicated quota |
| Experience | Frequently rate-limited | Smooth search |

**How to configure:**
1. Apply for free key (1-3 days)
2. Send to Claude after receiving
3. Claude auto-writes `.env` + adds `.gitignore`
4. Key is **personal**, do not share

**API Safety Rules:**
- Random 1.5-3s delay between requests
- Max 30 consecutive calls, then pause
- Random 5-10s delay for sci-hub downloads
- **Always ask user for count & sort before searching**

### Key Packages

| Package | Purpose | Required? |
|-------------|---------------|------------------|
| `pandas`, `openpyxl` | Data processing, Excel I/O | Yes |
| `python-docx` | Word creation | Yes |
| `pdfplumber` | PDF text extraction | Yes |
| `requests` | HTTP downloads | Yes |
| `jieba` | Chinese segmentation | Yes |
| `semanticscholar` | Semantic Scholar API | Recommended |
| `bertopic`, `sentence-transformers`, `hdbscan`, `umap-learn` | Topic modeling | For full-review |
| `matplotlib`, `numpy` | Visualization | For charts |
| `pandoc` | Markdown -> Word conversion | Yes |

---

## Built-in Domain Knowledge

| Reference | Content |
|---------------------|----------------|
| Journal tiers | EN Tier 1-2 (with h5-index) + CN CSSCI + HCI journals |
| Subfield taxonomy | 12 subfields with theories, methods, journals |
| Theory frameworks | 5 traditions: Effects, Critical, Network, Technology, Interpersonal |
| Methodology guide | Quantitative, qualitative, computational, mixed methods |
| Citation guide | 16 styles with full specs + bilingual rules |
| Quality standards | Anti-pattern checklist, 5-dim scoring, writing norms |

---

## Output Format

- All outputs in Word **(.docx)** format
- Font: **Times New Roman** (body 12pt, headers 16/14/13pt)
- Via pandoc with bundled template
- Per-paper summaries: independent Word files in `summaries/`
- Final review: `output/literature_review.docx`

---

## 11 Agent Team

| # | Agent | Role | Phase |
|---|-------|------------|-------------|
| 1 | `intake_agent` | Socratic mentor: Understand needs, setup workspace | Phase 0 |
| 2 | `search_strategist_agent` | Design search, execute, auto-download, Zotero export | Phase 1 |
| 3 | `source_screener_agent` | Screen, read PDFs, extract, summarize | Phase 2 |
| 4 | `thematic_organizer_agent` | Classify themes, build matrix, create map | Phase 3 |
| 5 | `synthesis_writer_agent` | Argument-driven synthesis, devil's advocate | Phase 4 |
| 6 | `gap_analyst_agent` | Identify gaps, map controversies, suggest directions | Phase 5 |
| 7 | `citation_formatter_agent` | Citation compliance, bilingual formatting | Phase 6 |
| 8 | `quality_reviewer_agent` | Quality check (Editor-in-Chief), scoring, revision | Phase 7 |
| 9 | `visualization_agent` | Thematic mapping, bias traffic-lights, trends | Phase 8 |
| 10 | `source_verification_agent` | Hallucination checks, citation accuracy, retractions | Phase 9 |
| 11 | `journal_alignment_agent` | Journal guideline matching, structural/stylistic polishing | Phase 10 |


---

## Version History

| Version | Date | Changes |
|---------------|------------|---------------|
| 1.0 | 2026-04-02 | Initial: 8 agents, 7 modes, comm studies knowledge |
| 1.1 | 2026-04-03 | Added: workspace mgmt, PDF reading & summaries, auto-download, API key, requirements, global symlink |
| 1.2 | 2026-04-03 | Added: complete citation style guide (16 styles), format selection menu in Phase 0 |
| 1.3 | 2026-04-03 | Major: flat library/ structure, lit_review vs re_update scenes, academic keyword expansion, 3-layer download (OA->sci-hub->links), pdfplumber for large PDFs |
| 1.4 | 2026-04-03 | API safety: user-owned keys auto-configured by Claude, human-like delays, **mandatory user confirmation before every search/download** (count, sort, time range, download mode) |
| 1.5 | 2026-04-18 | Upgraded to 11-Agent Team (Map-Reduce Parallel Architecture). Enhancements: `intake_agent` Socratic Mentor for diverse starting points (data/concept/theory); `synthesis_writer_agent` Devil's Advocate; `quality_reviewer_agent` Editor-in-Chief narrative arc review. New Agents: `visualization_agent` (Thematic Maps/Traffic Lights), `source_verification_agent` (Anti-Hallucination), `journal_alignment_agent` (Target Journal Formatting). Features: Interactive keyword confirmation, Zotero export, enhanced `_links.md` (citation/impact tracking). |
