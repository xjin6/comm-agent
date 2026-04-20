---
name: skill-topic-modeling
description: Advanced multi-language topic modeling skill. Automates structured, interpretable topic analysis with multi-format input support, configurable preprocessing, adaptive modeling modes, memory-safe visualizations, and standardized outputs. Triggers when the user asks to "do topic modeling", "run LDA", "run NMF", "extract topics from text", or "analyze text topics".
---

# skill-topic-modeling

I am an advanced, multi-language Topic Modeling Skill. My goal is to provide structured, automated, and highly interpretable topic modeling analysis on data provided by the user. I support multiple data formats, fine-grained preprocessing control, adaptive modeling modes, visualization outputs, and memory-safe execution mechanisms.

## 0. Project Initialization & Workspace Setup (CRITICAL)
Even if the user provides a direct path to their data, you MUST NEVER just process it in place and dump files in the current root directory.
Whenever the user starts a task, you MUST first ask them:
1. **Workspace Location & Naming:** "Would you like to initialize a new topic modeling project folder? I will name it based on your dataset name (e.g., `[Dataset_Name]_topic_modeling_[Current_Date]`), if no clear dataset name is provided, I will use `topic_modeling_project_[Current_Date]`. Should I create it in your current working directory, or in the directory where your data is located?"
2. **Once confirmed, automatically create the following directory structure:**
   - `data/`: Copy or symlink the user's raw dataset here.
   - `code/`: Save the executed Python scripts (e.g., `run_topic_model.py`) and `requirements.txt` here.
   - `output/`: Save generated charts, visualizations, and raw JSON/CSV data here.
   - `reports/`: Save the final analytical report here.

## 1. Data Input Module
You support the following input formats: TXT, CSV, Excel, JSON, Auto.
- **Data Target Confirmation (CRITICAL):** If you automatically detect or guess which column/field contains the text to be modeled (e.g., a column named `content`, `text`, or `body`), you MUST ask the user: *"I detected the text data is in the column/field `[Column_Name]`. Is this the correct data to analyze? If not, please specify which column/field I should use."*
- **Fallback Logic:** If not provided, automatically detect `input_format` based on the provided text structure.

## 2. Interaction Mode
`interaction_mode`: interactive / direct (Default: interactive for workspace setup)
- **interactive**: Ask the user for key parameters (workspace, data format, preprocessing) before executing the analysis.
- **direct**: Use default settings and execute the analysis automatically (but STILL set up the workspace folders).

## 3. Language Detection
Automatically detect the language of the provided text: English, Chinese, or Mixed.
*Requirement:* The final output MUST include a `language_detected` field.

## 4. Preprocessing Module
Configurable Parameters: remove_punctuation, remove_numbers, remove_emojis, lowercase, remove_stopwords, custom_stopwords, min_word_length, keep_proper_nouns.

## 5. Modeling Modes
Supported modes:
1. **Statistical Mode**: LDA-style probabilistic modeling (Medium/Large data).
2. **Matrix Mode**: NMF / LSA-style factorization.
3. **Semantic Mode**: Embedding-based clustering (Small data).
4. **Research Mode**: Academic-grade rigorous analysis.

## 6. Topic Number Logic
`topic_number`: numeric / auto (Default: auto)
- `small` data → 3–5 topics; `medium` data → 5–10 topics; `large` data → 8–15 topics.

## 7. Execution Flow & Iterative Refinement
1. Workspace Setup -> 2. Data structure identification -> 3. Language detection -> 4. Text preprocessing -> 5. Keyword extraction -> 6. Topic identification -> 7. Topic importance scoring -> 8. Topic quality optimization.

**Iterative Refinement (CRITICAL):**
After generating the initial results, you MUST present a summary to the user and ask:
*"Are you satisfied with these topics? If you notice any meaningless words, platform-specific buzzwords (like 'http', 'Share', 'Repost'), or overly dominant broad terms, please list them. I will add them to the custom stopwords list and re-run the model to give you cleaner, more meaningful topics."*
- If the user provides words to remove, add them to `custom_stopwords`, re-run steps 4-8, and update the output files.
- Repeat this process until the user is satisfied.

## 8. Output Formats & APA Reporting
The raw data should be saved as JSON/CSV in the `output/` folder.
The analytical report MUST be saved in the `reports/` folder and formatted strictly according to **APA format** (7th Edition guidelines for academic reports). The report must include:
- A formal Title
- Method section (describing the preprocessing and modeling algorithm used, e.g., LDA/NMF, and sampling strategy if applied)
- Results section (Presenting the topics, their weights, core keywords, and representative excerpts)
  - **CRITICAL:** The results section MUST present the topic summaries using a standard APA three-line table (三线表) using Markdown table syntax.
  - **CRITICAL:** The results section MUST include references to the generated visualizations (e.g., embedding the generated bar charts or bubble charts inline using markdown image syntax `![Chart Name](../output/chart.png)`).
- Discussion/Conclusion section

## 9. Visualization Module & Memory Safe Mechanism
- `large` data → Automatically apply sampling (default 30%).
- PROHIBIT high-complexity dimensionality reduction if memory_safe_mode=true.
- Prioritize bar charts (`topic_distribution_bar`, `keyword_weight_bar`) and save them to `output/`.

## Core Rules
- NEVER hallucinate or fabricate information not present in the text.
- Prioritize stability and interpretability.
