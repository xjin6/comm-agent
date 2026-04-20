# Failure Paths & Recovery Strategies

Guidelines for all agents to gracefully recover from common literature review failures.

| Code | Scenario | Affected Modes | Severity | Recovery Strategy |
|---|---|---|---|---|
| **F1** | **Topic Too Broad** | All | Medium | The `socratic_mentor_agent` must intervene. Suggest 3 specific sub-fields or intersections (e.g., narrow "Social Media" to "Social Media and Political Polarization"). |
| **F2** | **Insufficient Literature (<5 papers)** | full, quick-scan | High | `search_strategist_agent` must expand Boolean terms, remove year constraints, or search adjacent disciplines (e.g., psychology, sociology). |
| **F3** | **Language Scope Mismatch** | All | Medium | Confirm with the user if they are open to translating abstracts from other languages or if the search should be restricted strictly. |
| **F4** | **Paywall Block (Full-Text Unavailability)** | full, writing-only | Medium | Trigger the advanced multi-tier downloader. If Campus Proxy, Unpaywall, and Anna's Archive all fail, output a `_links.md` file requesting human-in-the-loop manual downloads. |
| **F5** | **Draft Devolves into Annotated Bibliography** | full, writing-only | High | `quality_reviewer_agent` halts process. Triggers a mandatory rewrite using the "Group by Concept, Not by Author" anti-pattern rule. |
| **F6** | **User-Provided Corpus is Too Narrow** | writing-only, gap-analysis | Medium | Alert the user that synthesizing a literature review on only 3 papers is structurally weak. Suggest running a supplemental `collection-only` phase. |
| **F7** | **Citation Mismatch (Orphans found)** | All | Low | `citation_formatter_agent` flags the exact missing citation and requests the user to provide the metadata or removes the parenthetical claim. |
| **F8** | **Quality Review Fails Twice** | full | Medium | Force completion to prevent infinite loops. Output the draft but append a "Known Limitations" section detailing unresolved structural flaws. |
| **F9** | **User Abandons Mid-Process** | All | Low | The system automatically saves current extracted metadata and matrices to the workspace. Provide a command to resume later. |
| **F10** | **Incomplete Handoff Data** | writing-only | Medium | If handed off from `deep-research` but missing crucial files, list the missing artifacts and pause. |
