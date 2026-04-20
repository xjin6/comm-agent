# Synthesis Writing Guide & Anti-Patterns

This document instructs the `synthesis_writer_agent` and `quality_reviewer_agent` on how to produce publication-ready, argument-driven literature reviews.

## Core Principle: Argument-Driven, Not Author-Driven
A literature review is an argument about the state of knowledge, not a chronological summary of who published what. **Every paragraph must advance a claim, using citations as evidence.**

## The Golden Rules of Synthesis

### 1. Group by Concept, Not by Author
- **BAD (The "Laundry List"):** "Smith (2019) found that algorithms increase polarization. Jones (2020) argued that echo chambers are overstated. Wang (2021) showed that algorithmic curation affects news diversity."
- **GOOD (The Synthesized Claim):** "While early research emphasized the polarizing effects of algorithmic curation (Smith, 2019; Wang, 2021), more recent empirical work suggests the 'echo chamber' phenomenon may be overstated in diverse media environments (Jones, 2020)."

### 2. Use Parenthetical Clustering
- Do not name researchers in the text unless they coined a foundational theory or their specific methodology is the subject of debate.
- **BAD:** "According to a study by Lee and Chen (2022), TikTok's algorithm prioritizes emotional resonance."
- **GOOD:** "Algorithmic amplification on short-video platforms heavily prioritizes emotional resonance over informational depth (Lee & Chen, 2022)."

### 3. Transitions Must Be Arguments
- Do not use lazy transitions like "Moving on to the next topic" or "Another area of research is."
- **GOOD:** "However, this focus on individual cognitive effects obscures the broader political economy of platform governance. Consequently, a distinct body of literature has emerged to address..."

### 4. Be Honest About Research Gaps
- **BAD:** "No one has ever studied X." (This is almost always false and makes the author look ignorant).
- **GOOD:** "While extensive research has documented X (Author, Year) and Y (Author, Year), the specific intersection of X and Y in the context of [Your Specific Context] remains underexplored."

## Anti-Patterns to Detect & Eliminate
The `quality_reviewer_agent` must actively scan for and reject drafts containing these anti-patterns:
1. **The Annotated Bibliography Disguise:** Paragraphs that simply summarize one paper after another without connecting them to a broader theme.
2. **Selective Citing:** Ignoring major studies that contradict the review's main argument. A good review addresses counter-evidence.
3. **Over-Reliance on Direct Quotes:** Academic literature reviews should synthesize ideas in the author's own words. Direct quotes should be exceedingly rare and reserved only for defining specific, contested terminology.
4. **"Studies Show" Syndrome:** Starting too many sentences with "Studies show," "Research indicates," or "Scholars argue." State the claim directly.
