# Topic Modeling Skill

An advanced, multi-language topic modeling assistant designed to automate structured, highly interpretable topic analysis directly from user-provided data. This skill natively supports multiple input formats, offers fine-grained control over text preprocessing, automatically adapts its modeling strategy based on data size, and employs memory-safe mechanisms for visualization.

## Key Features

### 1. Multi-Format Input Detection
The skill automatically detects and parses various data structures:
- **TXT** (Plain text)
- **CSV** (Identify text columns automatically or explicitly via `text_column_name`)
- **Excel** (Support for specific `sheet_name` and text columns)
- **JSON** (Identify text fields automatically)

### 2. Multi-Language Support
Automatically detects the language of the provided text (e.g., English, Chinese, or mixed).
- English text triggers English NLP parsing logic.
- Chinese text triggers Chinese semantic analysis.
- Mixed-language data is processed separately and fused for unified modeling.

### 3. Adaptive Modeling Modes
Automatically selects the optimal algorithm based on the estimated data size (`small`, `medium`, `large`):
- **Semantic Mode (e.g., BERTopic-style):** Best for small, short-text datasets.
- **Statistical Mode (e.g., LDA-style):** Best for medium to large datasets.
- **Matrix Mode (e.g., NMF/LSA-style):** Factorization-based modeling.
- **Research Mode:** High-rigor analysis tailored for academic texts.

*Note:* Topic counts are also adaptive (e.g., 3-5 topics for small datasets, 8-15 for large datasets).

### 4. Automated Topic Quality Optimization
The execution pipeline includes a strict optimization step:
- Merges highly overlapping topics.
- Refines and splits overly broad topics.
- Reassigns duplicate keywords to ensure distinct, non-overlapping semantic clusters.

### 5. Iterative Refinement
Topic modeling often requires multiple passes. The skill features an interactive refinement loop:
- After the first pass, it will show you the core keywords.
- If you notice meaningless buzzwords, platform jargon (like 'http', 'share', 'forward'), or overly broad terms, simply tell the skill to ignore them.
- It will automatically update the `custom_stopwords` dictionary and re-run the model for a cleaner analysis.

### 5. Memory Safe Execution
To prevent memory crashes or excessively slow generation on large datasets, the `memory_safe_mode` (enabled by default) enforces:
- Automatic 30% down-sampling for large data.
- Strict prohibition of high-complexity dimensionality reduction.
- Prevention of bubble charts if there are more than 15 topics.
- Prioritization of lightweight bar charts.

## Output Formats

You can request the output in your preferred format using the `output_format` parameter. The skill guarantees strict formatting without conversational filler.

### Supported Formats:
- **JSON (Default):** Returns a deeply structured JSON object containing input diagnostics, applied preprocessing, detected language, topics (labels, keywords, descriptions, representative text, importance score), and raw chart data.
- **CSV:** Returns a structured table (`topic_label, keywords, topic_description, representative_text, topic_importance_score`).
- **Excel:** Generates a two-sheet structure (Summary and Topics).
- **Markdown/TXT:** Outputs a clean, highly structured academic report in APA format.

## Workspace Organization
When you run the skill, it will enforce a strict workspace organization to keep your files clean:
- `data/`: Contains your raw dataset.
- `code/`: Contains the executed Python scripts and `requirements.txt`.
- `output/`: Contains the generated raw JSON/CSV data and visualizations.
- `reports/`: Contains the final analytical report formatted strictly according to APA 7th Edition guidelines.

## Iterative Refinement
Topic modeling often requires multiple passes. The skill features an interactive refinement loop:
- After the first pass, it will show you the core keywords.
- If you notice meaningless buzzwords, platform jargon (like 'http', 'share', 'forward'), or overly broad terms, simply tell the skill to ignore them.
- It will automatically update the `custom_stopwords` dictionary and re-run the model for a cleaner analysis.

## How to Use

### Direct Mode (Default)
Simply paste your data into the chat and tell the skill what you want. It will apply the optimal defaults.
> *"Here is a JSON array of customer feedback. Run topic modeling using 5 topics and output the results as a CSV."*

### Interactive Mode
If you prefer a guided step-by-step experience, set the interaction mode to interactive.
> *"Set `interaction_mode` to interactive. I have a large dataset of Chinese social media posts I want to analyze."*

The skill will then ask you for your data format, preferred preprocessing settings (like custom stopwords), and visualization preferences before executing the analysis.