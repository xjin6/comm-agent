# paper-fetcher

An intelligent academic literature retrieval assistant for Claude Code. This skill helps researchers seamlessly search for academic papers via Semantic Scholar and automatically download full-text PDFs using Sci-Hub or Open Access links.

## 🌟 Key Features

- **Semantic Search**: Search for literature using natural language queries, keywords, or specific topics.
- **Smart PDF Downloading**: Automatically attempts to fetch full-text PDFs using Sci-Hub or direct Open Access URLs.
- **DOI & Identifier Support**: Fetch specific papers instantly by providing a DOI, PMID, arXiv ID, or exact title.
- **Automatic Organization**: Automatically creates a structured `literature/` directory in your current workspace and renames downloaded PDFs uniformly (e.g., `[Year]_[Author]_[First_Words_of_Title].pdf`).
- **Citation Generation**: Generates APA 7th edition reference entries for every paper found.

## 🚀 How to Use

You can trigger this skill using natural language or by explicitly calling the slash command in Claude Code:

### 1. General Search
```bash
/paper-fetcher Find recent papers about "large language models and prompt engineering"
```
*or just say:*
> "Can you search for some literature on topic modeling in communication studies?"

### 2. Fetch Specific Papers
```bash
/paper-fetcher Get the PDF for DOI: 10.1145/3313831.3376281
```
*or just say:*
> "Download the paper titled 'Attention is All You Need'."

## 📂 Workflow

When invoked, the skill will follow this process:

1. **Workspace Setup**: Checks if a `literature/` folder exists in your current directory. If not, it creates one.
2. **Query API**: Uses the Semantic Scholar API to find the most relevant papers matching your criteria.
3. **Present Results**: Shows you a curated list of papers (including Title, Year, Authors, Venue, Citation Count, and a brief summary/abstract).
4. **Interactive Download**: Asks which papers you would like to download.
5. **Fetch & Save**: Uses `curl` or Python to download the selected PDFs (via Sci-Hub or direct links) and saves them cleanly into your `literature/` folder.

## ⚙️ Prerequisites

This skill relies on external APIs and standard command-line tools.
- `curl` or `wget` (available by default on macOS/Linux)
- Internet connection to access `api.semanticscholar.org` and Sci-Hub domains.

## ⚠️ Notes & Disclaimers
- **Sci-Hub Domains**: Sci-Hub domains frequently change. The skill includes a list of fallback mirrors (e.g., `sci-hub.se`, `sci-hub.st`, `sci-hub.ru`).
- **Paywalls**: If a paper is not Open Access and not yet indexed by Sci-Hub, the download step might fail, but the skill will still provide the abstract and DOI for manual retrieval.