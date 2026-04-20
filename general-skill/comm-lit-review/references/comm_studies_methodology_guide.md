# Communication Studies Methodology Guide

This guide helps the `methodology_evaluator_agent` and `gap_analyst_agent` assess the rigorousness of empirical research in communication.

## 1. Quantitative Content Analysis
- **Key Quality Indicators:** 
  - **Intercoder Reliability (ICR):** Must report rigorous metrics (e.g., Krippendorff's alpha, Cohen's kappa, Scott's pi). Simple percent agreement is insufficient.
  - **Sampling Frame:** Is the selection of media artifacts (e.g., specific news sites, dates of tweets) justified and representative?
  - **Codebook Validity:** Are the operational definitions clear, mutually exclusive, and exhaustive?

## 2. Surveys & Experiments (Media Effects)
- **Key Quality Indicators:**
  - **Sampling Bias:** Beware of overreliance on WEIRD (Western, Educated, Industrialized, Rich, Democratic) populations or convenience samples (e.g., MTurk, university students) without acknowledging limitations.
  - **Construct Validity:** Are the scales used to measure attitudes or behaviors psychometrically validated (e.g., Cronbach's alpha)?
  - **Ecological Validity (Experiments):** Do the experimental stimuli (e.g., reading a fake news article in a lab) accurately reflect real-world media consumption environments?
  - **Causality vs. Correlation:** Ensure cross-sectional surveys do not make unwarranted causal claims.

## 3. Qualitative & Ethnographic Methods
- **Key Quality Indicators:**
  - **Reflexivity:** Does the researcher acknowledge their own positionality and how it might influence data collection and interpretation?
  - **Theoretical Saturation:** Is the sample size of interviews or observations justified by reaching a point where no new themes emerge?
  - **Thick Description:** Does the analysis provide rich, contextual details rather than superficial summaries?
  - **Triangulation:** Are multiple data sources (e.g., interviews + participant observation + document analysis) used to corroborate findings?

## 4. Computational Communication (Big Data / Network Analysis)
- **Key Quality Indicators:**
  - **API Limitations & Data Bias:** Does the study acknowledge what data was *unavailable* (e.g., Twitter/X API rate limits, deleted posts, algorithmically hidden content)?
  - **Algorithmic Transparency:** Are the proprietary algorithms or machine learning models (e.g., sentiment analysis, topic modeling) validated against a human-coded gold standard?
  - **Ethical Considerations:** Were user privacy and consent handled appropriately when scraping large-scale public data?
