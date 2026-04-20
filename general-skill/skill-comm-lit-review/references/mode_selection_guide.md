# Mode Selection Decision Tree

This logic tree guides the `intake_agent` in routing the user's request to the correct operational mode based on their initial input.

## Decision Logic:

1. **Does the user already have a folder full of PDFs or a pre-existing bibliography?**
   - YES $\rightarrow$ Do they want a fully written draft based *only* on these papers? 
     - YES $\rightarrow$ Route to **`writing-only`**
     - NO $\rightarrow$ Do they just want to know what's missing from their collection?
       - YES $\rightarrow$ Route to **`gap-analysis`**

2. **Does the user want a complete, publication-ready literature review from scratch?**
   - YES $\rightarrow$ Route to **`full-review`** (Activates all 12 agents, Phases 0-10).

3. **Does the user only want to see a visual/structural overview of the field without full synthesis text?**
   - YES $\rightarrow$ Route to **`thematic-map`** (Focuses on Phase 3 and Phase 5 Visualization).

4. **Does the user just need a list of relevant papers and their abstracts/summaries?**
   - YES $\rightarrow$ Route to **`collection-only`** (Stops after Phase 2).

5. **Does the user have an existing literature review and just wants to find papers published in the last 6 months?**
   - YES $\rightarrow$ Route to **`periodic-update`**.

6. **Is the user's request vague (e.g., "Tell me about AI and journalism")?**
   - YES $\rightarrow$ Default to **`quick-scan`** (Returns a curated list of top 10 papers and a brief thematic summary) OR invoke `socratic_mentor_agent` to clarify.
