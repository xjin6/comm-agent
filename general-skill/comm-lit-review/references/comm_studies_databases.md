# Communication Studies Databases & Search Tools

This guide outlines the primary databases, academic search engines, and APIs used for conducting systematic literature reviews in Communication Studies, Media Studies, and Journalism.

## 1. Primary APIs Used by Agents

### Semantic Scholar API (Primary English/Bilingual Source)
- **Scope**: Highly comprehensive, covers almost all major communication journals (ICA, NCA, AEJMC).
- **Features**: Excellent for citation tracking, provides citation count and highly influential citations.
- **Language**: Best for English, partially supports Chinese titles/abstracts.
- **Access**: Free API tier (100 req/min with API key), ideal for automated agents.

### Crossref API
- **Scope**: Access to DOI metadata for millions of articles.
- **Features**: Good for verifying citations and extracting exact publication dates.
- **Access**: Free (polite pool recommended).

## 2. WebSearch Targets (For Manual/WebSearch Tool Verification)

When the Semantic Scholar API fails or the user requests Chinese literature specifically, agents should use the `WebSearch` tool targeting these domains:

### English Databases
- **Web of Science (Clarivate)**: `site:webofscience.com` - The gold standard for SSCI Communication journals.
- **Scopus**: `site:scopus.com` - Broader coverage than Web of Science.
- **Communication Source (EBSCO)**: `site:ebsco.com` - The most comprehensive database specifically for communication studies. Contains full text for many journals.
- **ProQuest Communication & Mass Media Complete**: `site:proquest.com`
- **Google Scholar**: `site:scholar.google.com` - Broadest coverage, but includes non-peer-reviewed sources.

### Chinese Databases (CSSCI)
- **CNKI (Chinese National Knowledge Infrastructure / 中国知网)**: `site:cnki.net`
  - *Usage*: The absolute standard for Chinese communication literature (CSSCI).
  - *Keywords*: Journalism and Communication (新闻与传播), Media (媒介), etc.
- **Wanfang Data (万方数据)**: `site:wanfangdata.com.cn`
- **CSSCI Official Database**: `site:cssci.nju.edu.cn`

## 3. Top-Tier Communication Publishers

When verifying the quality of a source, agents should recognize these major publishers of communication journals:

1. **Oxford University Press (OUP)** (e.g., Journal of Communication, Human Communication Research)
2. **Taylor & Francis / SAGE** (e.g., New Media & Society, Social Media + Society, Communication Research)
3. **Routledge (Taylor & Francis)** (e.g., Mass Communication and Society, Journalism Studies)
4. **Wiley** (e.g., Information, Communication & Society)
5. **Elsevier** (e.g., Computers in Human Behavior)

## 4. Search Strategy Best Practices for Communication

### Boolean Logic Patterns
- **Concept A** AND **Concept B** AND **Context/Method**
- *Example*: `("algorithmic curation" OR "algorithmic recommendation") AND ("news consumption" OR "news exposure") AND ("polarization" OR "echo chambers")`

### Handling "Fuzzy" Communication Concepts
Communication constructs often have multiple terms. Agents MUST expand search queries with synonyms:
- *Digital Literacy*: media literacy, information literacy, digital inequalities, algorithmic literacy.
- *Social Media*: SNS, networking sites, specific platforms (Twitter/X, TikTok, Weibo, WeChat).
- *Fake News*: misinformation, disinformation, malinformation, rumors.

## 5. Paywall Bypass & PDF Retrieval (For Users)

Agents cannot automatically bypass institutional paywalls using credentials. For paywalled papers, agents must log the DOI in `_links.md` and recommend:
1. **Institutional VPN/Proxy**: The user logs in via their university library.
2. **Zotero Integration**: User imports the generated `.ris` file while connected to campus Wi-Fi.
3. **Unpaywall / OA.mg**: Check if an Open Access pre-print exists.
4. **Anna's Archive / Sci-Hub**: (Note: Provide DOI only, do not host illegal content).
