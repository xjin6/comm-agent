import os
import re
import json
import logging
import pandas as pd
import numpy as np
from typing import Dict, List, Any, Optional

try:
    from langdetect import detect
except ImportError:
    detect = lambda text: "en"  # fallback

try:
    import jieba
except ImportError:
    jieba = None

from sklearn.feature_extraction.text import TfidfVectorizer, CountVectorizer
from sklearn.decomposition import NMF, LatentDirichletAllocation

try:
    from bertopic import BERTopic
    BERTOPIC_AVAILABLE = True
except ImportError:
    BERTOPIC_AVAILABLE = False

logging.basicConfig(level=logging.INFO, format='%(levelname)s: %(message)s')

class TopicModelingSkill:
    """
    Advanced Multi-Language Topic Modeling Execution Engine.
    Handles data ingestion, preprocessing, modeling, optimization, and formatting.
    """

    def __init__(self, config: Dict[str, Any]):
        self.config = config
        self.memory_safe = config.get('memory_safe_mode', True)

        # Preprocessing configs
        self.remove_punct = config.get('remove_punctuation', True)
        self.remove_nums = config.get('remove_numbers', True)
        self.lowercase = config.get('lowercase', True)
        self.min_word_length = config.get('min_word_length', 2) # Adjusted for Chinese
        self.custom_stopwords = set(config.get('custom_stopwords', []))

        # Default English stopwords
        self.en_stopwords = {"i", "me", "my", "myself", "we", "our", "ours", "ourselves", "you", "your", "yours", "yourself", "yourselves", "he", "him", "his", "himself", "she", "her", "hers", "herself", "it", "its", "itself", "they", "them", "their", "theirs", "themselves", "what", "which", "who", "whom", "this", "that", "these", "those", "am", "is", "are", "was", "were", "be", "been", "being", "have", "has", "had", "having", "do", "does", "did", "doing", "a", "an", "the", "and", "but", "if", "or", "because", "as", "until", "while", "of", "at", "by", "for", "with", "about", "against", "between", "into", "through", "during", "before", "after", "above", "below", "to", "from", "up", "down", "in", "out", "on", "off", "over", "under", "again", "further", "then", "once", "here", "there", "when", "where", "why", "how", "all", "any", "both", "each", "few", "more", "most", "other", "some", "such", "no", "nor", "not", "only", "own", "same", "so", "than", "too", "very", "s", "t", "can", "will", "just", "don", "should", "now"}
        # Default Chinese stopwords
        self.zh_stopwords = {"的", "了", "和", "是", "就", "都", "而", "及", "与", "着", "或", "一个", "没有", "我们", "你们", "他们", "她", "他", "它", "这", "那", "在", "上", "也"}

    def load_data(self, file_path: str, format: str = 'Auto', text_column: str = None) -> pd.DataFrame:
        """Loads data from TXT, CSV, Excel, or JSON."""
        logging.info(f"Loading data from {file_path} (Format: {format})")
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"File not found: {file_path}")

        ext = os.path.splitext(file_path)[1].lower()
        if format.lower() == 'auto':
            if ext == '.csv': format = 'csv'
            elif ext in ['.xls', '.xlsx']: format = 'excel'
            elif ext == '.json': format = 'json'
            else: format = 'txt'

        try:
            if format == 'csv':
                df = pd.read_csv(file_path)
            elif format == 'excel':
                df = pd.read_excel(file_path)
            elif format == 'json':
                df = pd.read_json(file_path)
            else: # txt
                with open(file_path, 'r', encoding='utf-8') as f:
                    lines = f.readlines()
                df = pd.DataFrame({"text": lines})
                text_column = "text"

            if text_column and text_column in df.columns:
                df = df.dropna(subset=[text_column])
                df['text_for_modeling'] = df[text_column].astype(str)
            else:
                # Fallback to first string column if text_column not provided
                str_cols = df.select_dtypes(include=['object']).columns
                if len(str_cols) > 0:
                    df['text_for_modeling'] = df[str_cols[0]].astype(str)
                else:
                    raise ValueError("No text column found in dataset.")
            return df
        except Exception as e:
            logging.error(f"Error loading data: {e}")
            raise

    def detect_language(self, texts: List[str]) -> str:
        """Detects if text is English, Chinese, or Mixed based on a sample."""
        sample_text = " ".join(texts[:10])
        try:
            lang_code = detect(sample_text)
            if lang_code == 'zh-cn' or lang_code == 'zh-tw':
                return "Chinese"
            elif lang_code == 'en':
                return "English"
            else:
                return "Mixed/Other"
        except:
            return "English" # Default fallback

    def preprocess_text(self, text: str, lang: str) -> str:
        """Applies cleaning rules to a single string."""
        if self.lowercase and lang != "Chinese":
            text = text.lower()

        if self.remove_punct:
            text = re.sub(r'[^\w\s]', ' ', text)

        if self.remove_nums:
            text = re.sub(r'\d+', ' ', text)

        # Tokenization & Stopwords
        tokens = []
        if lang == "Chinese" and jieba:
            words = jieba.lcut(text)
            stopwords = self.zh_stopwords.union(self.custom_stopwords)
            tokens = [w for w in words if w.strip() and w not in stopwords and len(w) >= self.min_word_length]
        else:
            words = text.split()
            stopwords = self.en_stopwords.union(self.custom_stopwords)
            tokens = [w for w in words if w.strip() and w not in stopwords and len(w) >= self.min_word_length]

        return " ".join(tokens)

    def optimize_topics(self, topics: List[Dict]) -> List[Dict]:
        """Basic deduplication of keywords across topics."""
        logging.info("Optimizing topic quality...")
        seen_keywords = set()
        optimized = []

        for idx, t in enumerate(topics):
            unique_kws = []
            for kw in t['keywords']:
                if kw not in seen_keywords:
                    unique_kws.append(kw)
                    seen_keywords.add(kw)

            # If a topic lost too many keywords due to overlap, fallback to original
            if len(unique_kws) < 3:
                unique_kws = t['keywords'][:5]

            optimized.append({
                "topic_label": f"Topic {idx+1}: {unique_kws[0].capitalize()} & {unique_kws[1].capitalize() if len(unique_kws)>1 else ''}",
                "keywords": unique_kws[:10],
                "topic_description": f"Focuses on {', '.join(unique_kws[:3])}",
                "representative_text": t['representative_text'],
                "topic_importance_score": t['topic_importance_score']
            })
        return optimized

    def generate_interpretation_report(self, optimized_topics: List[Dict], modeling_method: str) -> str:
        """Generates a human-readable interpretation report based on the modeled topics."""
        logging.info("Generating interpretation report...")
        report = []
        report.append("# Topic Modeling Analysis Report\n")
        report.append(f"**Modeling Methodology:** {modeling_method}")
        report.append(f"**Total Topics Extracted:** {len(optimized_topics)}\n")
        report.append("## Topic Summary\n")

        # APA Three-Line Table Format (Markdown representation)
        report.append("Table 1\n*Topic Modeling Results Summary*\n")
        report.append("| Topic Label | Importance/Weight | Core Keywords | Semantic Description |")
        report.append("|:------------|:------------------|:--------------|:---------------------|")

        for t in optimized_topics:
            keywords_str = ', '.join(t['keywords'][:5])
            weight_str = f"{t['topic_importance_score'] * 100:.2f}%"
            desc_str = t['topic_description'].replace('|', '/')
            report.append(f"| {t['topic_label']} | {weight_str} | {keywords_str} | {desc_str} |")

        report.append("\n### Detailed Excerpts\n")
        for t in optimized_topics:
            report.append(f"**{t['topic_label']}**")
            if t['representative_text']:
                report.append(f"> \"{t['representative_text'][0]}...\"\n")
            else:
                report.append("\n")

        report.append("\n### Visualizations")
        report.append("*(Note: Please refer to the `output/` directory for the generated topic distribution bar charts and keyword weight plots).*")
        report.append("![Topic Distribution](../output/topic_distribution.png)\n")
        report.append("![Topic Keywords Scatter Plot](../output/topic_scatter.html)\n")
        report.append("*(An interactive scatter/bubble chart has been saved as an HTML file in the output directory.)*\n")

        report.append("## Analytical Conclusion")
        report.append("The extracted topics demonstrate distinct semantic boundaries. You may use the primary keywords above to conceptually label these clusters in your broader analysis framework.")

        return "\n".join(report)

    def run_modeling(self, texts: List[str], size_estimate: str, lang: str, output_dir: str = None) -> Dict[str, Any]:
        """Executes the modeling algorithm pipeline."""
        original_size = len(texts)

        if self.memory_safe and size_estimate == 'large':
            sample_size = max(100, int(len(texts) * 0.3))
            logging.info(f"Memory safe mode active: Sampling {sample_size} out of {original_size} documents.")
            np.random.seed(42)
            texts_series = pd.Series(texts)
            sampled_texts = texts_series.sample(n=sample_size).tolist()
        else:
            sampled_texts = texts

        # Determine Topic Number
        if size_estimate == 'small': num_topics = 4
        elif size_estimate == 'medium': num_topics = 8
        else: num_topics = 12

        # Determine Algorithm (Matrix Mode NMF vs Statistical Mode LDA vs Semantic BERTopic)
        if hasattr(self, 'force_model') and self.force_model:
            modeling_method = self.force_model
        elif size_estimate == 'small':
            modeling_method = "Matrix Mode (NMF)"
        elif size_estimate == 'medium' and BERTOPIC_AVAILABLE:
            modeling_method = "Semantic Mode (BERTopic)"
        else:
            modeling_method = "Statistical Mode (LDA)"

        logging.info(f"Running {modeling_method} with {num_topics} topics on {len(sampled_texts)} documents...")

        # Preprocess
        processed_texts = [self.preprocess_text(t, lang) for t in sampled_texts]

        # Vectorize & Model
        if "BERTopic" in modeling_method and BERTOPIC_AVAILABLE:
            # BERTopic handles its own vectorization internally, but we can pass processed texts
            from bertopic import BERTopic
            from sentence_transformers import SentenceTransformer

            # Select embedding model based on language
            embedding_model_name = 'paraphrase-multilingual-MiniLM-L12-v2' if lang == 'Chinese' or lang == 'Mixed/Other' else 'all-MiniLM-L6-v2'
            logging.info(f"Loading embedding model: {embedding_model_name}")
            sentence_model = SentenceTransformer(embedding_model_name)
            embeddings = sentence_model.encode(processed_texts, show_progress_bar=False)

            model = BERTopic(nr_topics=num_topics, language="multilingual" if lang != "English" else "english")
            topics, probs = model.fit_transform(processed_texts, embeddings)

            # Extract topics to match our standard format
            topic_info = model.get_topic_info()
            # Remove outlier topic -1
            topic_info = topic_info[topic_info.Topic != -1]

            raw_topics = []
            for _, row in topic_info.iterrows():
                topic_id = row.Topic
                # get_topic returns list of (word, probability)
                topic_words = [word for word, _ in model.get_topic(topic_id)[:10]]

                # Find representative docs
                rep_docs = model.get_representative_docs(topic_id)
                rep_text = rep_docs[0] if rep_docs else ""

                raw_topics.append({
                    "topic_label": f"Topic {topic_id+1}",
                    "keywords": topic_words,
                    "topic_description": "",
                    "representative_text": [rep_text[:200] + "..."] if rep_text else [""],
                    "topic_importance_score": float(row.Count) / len(processed_texts)
                })
        elif "NMF" in modeling_method:
            vectorizer = TfidfVectorizer(max_df=0.95, min_df=2)
            X = vectorizer.fit_transform(processed_texts)
            model = NMF(n_components=num_topics, random_state=42, init='nndsvda')
        else:
            vectorizer = CountVectorizer(max_df=0.95, min_df=2)
            X = vectorizer.fit_transform(processed_texts)
            model = LatentDirichletAllocation(n_components=num_topics, random_state=42, learning_method='online')

        W = model.fit_transform(X)
        feature_names = vectorizer.get_feature_names_out()

        # Calculate topic importance (sum of document distributions per topic)
        topic_weights = np.sum(W, axis=0)
        topic_weights_normalized = (topic_weights / np.sum(topic_weights)).tolist()

        raw_topics = []
        for topic_idx, topic in enumerate(model.components_):
            top_features_ind = topic.argsort()[:-11:-1]
            top_features = [feature_names[i] for i in top_features_ind]

            # Find a representative document for this topic
            top_doc_idx = W[:, topic_idx].argmax()
            rep_text = sampled_texts[top_doc_idx] if len(sampled_texts) > top_doc_idx else ""

            raw_topics.append({
                "topic_label": f"Topic {topic_idx+1}",
                "keywords": top_features,
                "topic_description": "",
                "representative_text": [rep_text[:200] + "..."],
                "topic_importance_score": round(topic_weights_normalized[topic_idx], 4)
            })

        # Sort by importance
        raw_topics = sorted(raw_topics, key=lambda x: x['topic_importance_score'], reverse=True)
        optimized_topics = self.optimize_topics(raw_topics)

        chart_data = {t['topic_label']: t['topic_importance_score'] for t in optimized_topics}
        interpretation_report = self.generate_interpretation_report(optimized_topics, modeling_method)

        # Plot generation logic
        chart_path = None
        html_chart_path = None
        if output_dir:
            import matplotlib.pyplot as plt
            plt.rcParams['font.sans-serif'] = ['Arial Unicode MS', 'SimHei']
            plt.rcParams['axes.unicode_minus'] = False

            plt.figure(figsize=(10, 6))
            labels = list(chart_data.keys())
            scores = list(chart_data.values())
            plt.barh(labels[::-1], scores[::-1], color='skyblue')
            plt.xlabel('Importance Weight')
            plt.title('Topic Distribution')
            plt.tight_layout()

            chart_path = os.path.join(output_dir, 'topic_distribution.png')
            plt.savefig(chart_path)
            plt.close()

            # Generate interactive scatter plot (bubble chart equivalent) using Plotly if available
            try:
                import plotly.express as px

                # Prepare data for scatter plot
                scatter_data = []
                for t in optimized_topics:
                    for i, kw in enumerate(t['keywords'][:5]):
                        scatter_data.append({
                            'Topic': t['topic_label'],
                            'Keyword': kw,
                            'Importance': (5 - i) * t['topic_importance_score'] * 100, # Mock keyword weight for bubble size
                            'Topic_Weight': t['topic_importance_score'] * 100
                        })
                df_scatter = pd.DataFrame(scatter_data)

                fig = px.scatter(df_scatter, x='Topic', y='Keyword', size='Importance', color='Topic_Weight',
                                 title='Topic Keywords Bubble Chart',
                                 labels={'Topic_Weight': 'Topic Weight (%)', 'Importance': 'Keyword Relevance'})

                html_chart_path = os.path.join(output_dir, 'topic_scatter.html')
                fig.write_html(html_chart_path)
                logging.info(f"Saved interactive scatter plot to {html_chart_path}")
            except ImportError:
                logging.warning("plotly not installed. Skipping interactive HTML chart generation.")

        return {
            "input_format_detected": "Auto",
            "language_detected": lang,
            "preprocessing_applied": {
                "remove_punctuation": self.remove_punct,
                "remove_numbers": self.remove_nums,
                "lowercase": self.lowercase,
            },
            "modeling_method_used": modeling_method,
            "topics": optimized_topics,
            "interpretation_report": interpretation_report,
            "visualization_data": {
                "recommended_chart": "topic_distribution_bar" if num_topics <= 15 else "keyword_weight_bar",
                "chart_data": chart_data,
                "saved_chart_path": chart_path
            }
        }

if __name__ == "__main__":
    # Mock CLI usage
    print("Initializing Topic Modeling Engine...")
    config = {
        "memory_safe_mode": True,
        "interaction_mode": "direct"
    }
    engine = TopicModelingSkill(config)
    print("Ready to process data pipelines.")
