# Handoff from deep-research Example

> **Topic:** Disinformation Networks on Encrypted Messaging Apps (WhatsApp, Telegram)
> **Mode:** Handoff to `full-review`

## Context
The user previously ran the `deep-research` skill, which generated a broad annotated bibliography and a synthesis report on "Disinformation." The user now wants a specialized Communication Studies literature review focusing strictly on the mechanics of encrypted platforms.

## Phase 0: Intake & Integration
- `intake_agent` detects `annotated_bibliography.md` and `synthesis_report.md` from the previous `deep-research` session.
- **Action:** Instead of starting from scratch, it asks the user: "I see you have 30 papers on general disinformation. Should I use these as the foundation and specifically extract the communication theories related to encrypted networks (e.g., strong-tie networks, affordances of end-to-end encryption)?"

## Phase 2: Targeted Screening
- `source_screener_agent` skips the general download phase.
- It re-reads the 30 PDFs, but this time applies the **Communication Studies Methodology Guide**. It specifically flags papers that use network analysis or digital ethnography to study WhatsApp groups.

## Phase 5: Thematic Map Generation
- `visualization_agent` reads the updated data and generates a Python network graph showing how "Echo Chambers" (a macro-level theory) connects to the micro-level "Forwarding Affordances" of WhatsApp in the literature.

## Phase 10: Target Journal Adaptation
- After the review is drafted, the `target_journal_adaptation_agent` recommends *New Media & Society*. It fetches the guidelines, learns from user-provided NMS sample papers, and rewrites the synthesis to match the high theoretical density expected by NMS editors.
