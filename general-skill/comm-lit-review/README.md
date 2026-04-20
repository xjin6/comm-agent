# comm-lit-review — 传播学文献综述助手

Communication Studies Literature Review Assistant

---

## 如何触发 / How to Trigger

本 skill 通过**关键词自动触发**——用自然语言描述你的需求即可，无需 slash 命令。

This skill is **keyword-triggered** — describe what you need in natural language and it activates automatically. No slash command needed.

### 触发示例 / Trigger Examples

**English:**
```
"Help me do a communication studies literature review on [topic]"
"Collect papers on [topic] in communication journals"
"Scan recent literature on [topic]"
"Read and summarize the PDFs in my papers folder"
"Find research gaps in [topic]"
"Update my literature on [topic] with recent publications"
"Map the literature on [topic]"
```

**中文：**
```
"帮我做一个关于[主题]的传播学文献综述"
"收集关于[主题]的传播学文献"
"快速扫描[主题]领域的研究"
"帮我阅读和总结papers文件夹里的PDF"
"分析[主题]的研究空白"
"更新我的[主题]文献，补充最新论文"
"帮我整理[主题]的文献主题图谱"
```

### 触发关键词 / Trigger Keywords

**English**: communication studies literature review, comm lit review, media studies literature, journalism literature review, collect communication papers, communication research gaps, digital communication review, political communication review, health communication review

**中文**: 传播学文献综述, 新闻传播文献综述, 收集传播学文献, 传播学研究空白, 新闻学文献回顾, 媒体研究综述, 数字传播文献, 传播学期刊论文

### 不会触发的情况 / Will NOT Trigger When

| 场景 / Scenario | 替代方案 / Use Instead |
|----------------|----------------------|
| 主题不属于传播学 / Topic outside communication studies | `lit-review` 或 `deep-research` |
| 需要完整研究报告 / Need full research report | `deep-research` |
| 需要写完整论文 / Need to write a complete paper | `academic-paper` |

---

## 功能概览 / What This Skill Can Do

### 核心能力 / Core Capabilities

| 能力 / Capability | 说明 / Description |
|-------------------|-------------------|
| **文献检索 / Literature Search** | 中英双语检索，通过 Semantic Scholar API + WebSearch，覆盖 SSCI 和 CSSCI 期刊 / Bilingual search via Semantic Scholar API + WebSearch, covers SSCI and CSSCI journals |
| **自动下载 / Auto-Download** | 自动下载开放获取 PDF（约 20-30%）；付费论文生成 DOI/链接清单 / Auto-downloads open-access PDFs; generates DOI/link lists for paywalled papers |
| **PDF 阅读 / PDF Reading** | 读取已下载的 PDF，提取结构化信息 / Reads downloaded PDFs, extracts structured information |
| **逐篇总结 / Per-Paper Summary** | 为每篇论文生成独立 Word 总结（7 项关键信息），保存到 `summaries/` / Generates individual Word summary per paper (7 key fields) |
| **主题组织 / Thematic Organization** | 按主题聚类，构建文献矩阵，生成主题地图 / Clusters papers by theme, builds literature matrix |
| **综合写作 / Synthesis Writing** | 论证驱动的文献综述写作（非逐篇概述），输出 Word / Argument-driven lit review writing, outputs Word (.docx) |
| **空白分析 / Gap Analysis** | 识别经验、方法、理论空白，映射争议，建议未来���向 / Identifies gaps, maps controversies, suggests directions |
| **引文管理 / Citation Management** | 支持 16 种引文格式（APA 7, Chicago, MLA 9, Harvard, IEEE, Vancouver, AMA, GB/T 7714 等），双语引文，零孤立检查 / 16 citation styles supported, bilingual citations, zero-orphan checks |
| **定期更新 / Periodic Updates** | 追踪指定期刊最新发表，下载+总结新论文 / Tracks latest publications, downloads + summarizes new papers |

### 每篇论文提取的 7 项信息 / 7 Key Fields Per Paper

| # | 中文 | English |
|---|------|---------|
| 1 | 研究问题 | Research Question — 论文试图回答什么 |
| 2 | 理论框架 | Theoretical Framework — 使用了哪些理论 |
| 3 | 研究方法 | Methodology — 研究设计和方法 |
| 4 | 数据/来源 | Data/Sources — 样本、数据类型、时间范围 |
| 5 | 主要发现 | Key Findings — 核心结果（2-3 句） |
| 6 | 局限性 | Limitations — 作者承认的不足 |
| 7 | 对领域的贡献 | Contribution — 推进了什么 |

### 7 种运行模式 / 7 Operating Modes

| 模式 / Mode | 触发词 / Trigger | 功能 / What It Does | 输出 / Output |
|-------------|-----------------|--------------------|--------------| 
| `full-review` | "完整文献综述" / "full literature review" | 全流程：检索→筛选→组织→写作→审查 / Full pipeline | 完整文献综述 Word (5k-15k 词) |
| `quick-scan` | "快速扫描" / "quick scan" | 精选论文列表+简要主题总结 / Curated list + summary | 摘要 Word (1k-3k 词) |
| `collection-only` | "收集文献" / "collect papers" | 仅检索、筛选和整理论文 / Search & organize only | 注释参考文献 Word |
| `writing-only` | "根据这些文献写综述" / "write from these" | 基于用户提供的论文写综述 / Write from user papers | 综述草稿 Word (3k-10k 词) |
| `gap-analysis` | "研究空白" / "research gaps" | 识别空白、争议、未来方向 / Identify gaps & directions | 空白报告 Word (1.5k-4k 词) |
| `thematic-map` | "文献主题图谱" / "map the literature" | 主题聚类和文献矩阵 / Theme clustering & matrix | 主题地图 Word |
| `periodic-update` | "更新文献" / "update literature" | 检索并总结最新发表的论文 / Find & summarize recent papers | 更新报告 Word |

---

## 工作区结构 / Workspace Structure

首次运行时，skill 在你指定的位置自动创建以下文件夹结构：

On first run, the skill auto-creates this folder structure:

```
your_project/
├── library/                 ← PDF 文献库（按月归档）/ PDFs by month
│   ├── 2026-04/
│   │   ├── downloaded/      ← 自动下载的 OA PDF + 手动下载的 PDF
│   │   └── links.md         ← 付费论文的 DOI/链接（通过 VPN 下载）
│   └── ...
├── summaries/               ← 每篇文献的独立 Word 总结（自动生成）
│   ├── summary_Skjuve_2021.docx
│   ├── summary_Brandtzaeg_2022.docx
│   └── ...
├── output/                  ← 最终文献综述和报告（自动生成）
│   ├── literature_review.docx
│   ├── annotated_bibliography.docx
│   └── gap_analysis.docx
├── reading_notes/           ← 你的个人笔记（可选）/ Your personal notes
└── search_log/              ← 检索记录（可复现）/ Search records
    └── search_2026-04-03.md
```

### 典型工作流程 / Typical Workflow

```
1. 你说 / You say:    "帮我做关于AI伴侣的传播学文献综述"
2. 创建文件夹 /        Skill creates workspace folders
3. 检索论文 /          Searches via Semantic Scholar + WebSearch
4. 开放获取 PDF /      Auto-downloaded to library/
5. 付费论文 /          Links saved to links.md → you download via school VPN
6. 你放入 PDF /        You put PDFs in library/ folder
7. 逐篇阅读总结 /      Reads each PDF → summary in summaries/
8. 主题组织 /          Organizes by theme → literature matrix
9. 综合写作 /          Writes synthesis → literature_review.docx in output/
```

---

## 安装 / Installation

### 项目级安装 / Project-Level
已安装在 `.claude/skills/comm-lit-review/`。仅在当前项目目录下可用。

Already at `.claude/skills/comm-lit-review/`. Only available in this project.

### 全局安装（通过软链接）/ Global (via Symlink)
```bash
mkdir -p ~/.claude/skills
ln -s /path/to/your/project/.claude/skills/comm-lit-review ~/.claude/skills/comm-lit-review
```
软链接方式：在任何目录下都能触发，且修改项目副本时全局自动同步。

Symlink: triggers from any directory, edits to project copy auto-sync globally.

### 依赖安装 / Dependencies

```bash
# 1. Python 包 / Python packages
pip install -r requirements.txt

# 2. pandoc（Markdown → Word 转换）
# macOS:
brew install pandoc
# Linux:
sudo apt install pandoc
# Windows:
choco install pandoc

# 3.（推荐）Semantic Scholar API key — 免费，大幅提高检索稳定性
#   (Recommended) Free API key — greatly improves search stability
#   申请 / Apply: https://www.semanticscholar.org/product/api#api-key-form
#   收到后直接发给 Claude，Claude 会自动配置到 .env
#   After receiving, send it to Claude, who will auto-configure .env

# 4. 验证 / Verify
python -c "import pdfplumber, semanticscholar, bertopic, docx; print('All good!')"
pandoc --version
```

**为什么需要 API key？/ Why the API key?**

| | 无 API Key / Without | 有 API Key / With |
|---|---------------------|-------------------|
| 速率 / Rate | ~1 req/sec（共享池，经常 429）/ Shared pool, frequent 429 | 1 req/sec（专属配额）/ Dedicated quota |
| 体验 / Experience | 频繁被限流 / Frequently rate-limited | 流畅检索 / Smooth search |

**配置方�� / How to configure:**
1. 申请 API Key（免费，1-3 天）/ Apply for free key (1-3 days)
2. 收到后发给 Claude / Send to Claude after receiving
3. Claude 自动写入 `.env` + 加入 `.gitignore`（保护隐私）/ Claude auto-writes `.env` + adds `.gitignore`
4. API Key 是**个人专属**的，请勿分享 / Key is **personal**, do not share

**API 安全使用规范 / API Safety Rules:**
- 每次请求间隔随机 1.5-3 秒（模拟人类）/ Random 1.5-3s delay between requests
- 连续最多 30 次 API 调用后暂停 / Max 30 consecutive calls, then pause
- sci-hub 下载间隔随机 5-10 秒 / Random 5-10s delay for sci-hub downloads
- **���次检索/下载前询问用户数量和排序方式** / **Always ask user for count & sort before searching**

### 依赖包清单 / Key Packages

| 包 / Package | 用途 / Purpose | 必需？/ Required? |
|-------------|---------------|------------------|
| `pandas`, `openpyxl` | 数据处理、Excel 读写 / Data processing, Excel I/O | 是 / Yes |
| `python-docx` | Word 文件读写 / Word creation | 是 / Yes |
| `pdfplumber` | PDF 文本提取 / PDF text extraction | 是 / Yes |
| `requests` | HTTP 下载 / HTTP downloads | 是 / Yes |
| `jieba` | 中文分词 / Chinese segmentation | 是 / Yes |
| `semanticscholar` | Semantic Scholar API | 推荐 / Recommended |
| `bertopic`, `sentence-transformers`, `hdbscan`, `umap-learn` | 主题建模 / Topic modeling | full-review 模式需要 |
| `matplotlib`, `numpy` | 可视化 / Visualization | 生成图表时需要 |
| `pandoc`（系统工具）| Markdown → Word 转换 | 是 / Yes |

---

## 内置领域知识 / Built-in Domain Knowledge

| 参考文件 / Reference | 内容 / Content |
|---------------------|----------------|
| 期刊分级 / Journal tiers | 英文 Tier 1-2 期刊（含 h5-index）+ 中文 CSSCI 核心期刊 + HCI/互联网研究期刊 / EN Tier 1-2 (with h5-index) + CN CSSCI + HCI journals |
| 子领域分类 / Subfield taxonomy | 传播学 12 个子领域，含关键理论、方法和代表期刊 / 12 subfields with theories, methods, journals |
| 理论框架 / Theory frameworks | 5 大理论传统：效果研究、批判文化、网络结构、技术媒介、人际社会 / 5 traditions: Effects, Critical, Network, Technology, Interpersonal |
| 方法指南 / Methodology guide | 量化、质性、计算、混合方法及评估标准 / Quantitative, qualitative, computational, mixed methods |
| 引文指南 / Citation guide | 16 种引文格式完整规范（APA 7, Chicago Author-Date, Chicago Notes-Bib, MLA 9, Harvard, IEEE, Vancouver, AMA, ACS, Turabian, OSCOLA, Bluebook, GB/T 7714, ASA, APSA, CSE）+ 中英双语处理 / 16 styles with full specs + bilingual rules |
| 质量标准 / Quality standards | 反模式检查清单、5 维度质量评分、综合写作规范 / Anti-pattern checklist, 5-dim scoring, writing norms |

---

## 输出格式 / Output Format

- 所有最终输出为 **Word (.docx)** 格式 / All outputs in Word
- 字体 / Font: **Times New Roman**（正文 12pt，标题 16/14/13pt）
- 通过 pandoc + 内置 `references/reference.docx` 模板转换 / Via pandoc with bundled template
- 每篇文献总结 / Per-paper summaries: `summaries/` 文件夹中的独立 Word 文件
- 最终文献综述 / Final review: `output/literature_review.docx`

---

## 8 Agent 团队 / 8 Agent Team

| # | Agent | 角色 / Role | 阶段 / Phase |
|---|-------|------------|-------------|
| 1 | `intake_agent` | 理解需求、创建工作区、路由模式 / Understand needs, create workspace, route mode | Phase 0 |
| 2 | `search_strategist_agent` | 设计检索策略、执行检索、自动下载 OA 论文 / Design search, execute, auto-download | Phase 1 |
| 3 | `source_screener_agent` | 筛选文献、阅读 PDF、提取 7 项信息、生成逐篇总结 / Screen, read PDFs, extract, summarize | Phase 2 |
| 4 | `thematic_organizer_agent` | 主题分类、构建文献矩阵、生成主题地图 / Classify themes, build matrix, create map | Phase 3 |
| 5 | `synthesis_writer_agent` | 论证驱动的综合写作（6 种输出格式）/ Argument-driven synthesis (6 formats) | Phase 4 |
| 6 | `gap_analyst_agent` | 识别空白、映射争议、建议未来方向 / Identify gaps, map controversies, suggest directions | Phase 5 |
| 7 | `citation_formatter_agent` | 引文格式合规、双语格式化、DOI 验证 / Citation compliance, bilingual formatting | Phase 6 |
| 8 | `quality_reviewer_agent` | 反模式检查、质量评分、修订控制（最多 2 轮）/ Quality check, scoring, revision (max 2 rounds) | Phase 7 |

---

## 版本历史 / Version History

| 版本 / Version | 日期 / Date | 变更 / Changes |
|---------------|------------|---------------|
| 1.0 | 2026-04-02 | 初始版本：8 agent、7 模式、传播学领域知识 / Initial: 8 agents, 7 modes, comm studies knowledge |
| 1.1 | 2026-04-03 | 新增：工作区管理（library/summaries/output）、PDF 阅读与逐篇 Word 总结、Semantic Scholar API 自动下载、API key 配���、requirements.txt、全局软链接安装 / Added: workspace mgmt, PDF reading & summaries, auto-download, API key, requirements, global symlink |
| 1.2 | 2026-04-03 | 新增：完整引文格式指南（16 种格式：APA 7, Chicago, MLA 9, Harvard, IEEE, Vancouver, AMA, ACS, Turabian, OSCOLA, Bluebook, GB/T 7714, CSE, AAA, ASA, APSA），Phase 0 格式选择菜单 / Added: complete citation style guide (16 styles), format selection menu in Phase 0 |
| 1.3 | 2026-04-03 | 重大更新: (1) 简化文件夹——PDF 和 .md 笔记同目录同名；(2) 两种场景——lit_review 和 re_update，按关键词_场景_日期命名；(3) 学术关键词联想（Semantic Scholar 反向推导 + 学科词表 + 同义词扩展）；(4) 三层下载（OA → sci-hub → links.md）；(5) pdfplumber 处理大 PDF / Major: flat library/ structure, lit_review vs re_update scenes, academic keyword expansion, 3-layer download (OA→sci-hub→links), pdfplumber for large PDFs |
| 1.4 | 2026-04-03 | API 安全与用户确认: (1) API Key 由用户申请后发给 Claude 自动配置（个人专属，不共享）；(2) 模拟人类行为使用 API（随机延迟 1.5-3s、连续上限 30 次）；(3) sci-hub 安全规则（随机 5-10s、随机 UA、连续上限 10 篇）；(4) **每次检索/下载前必须向用户确认**参数（数量、排序方式、时间范围、下载方式）；(5) 检索排序支持引用量/相关度/发表时间 / API safety: user-owned keys auto-configured by Claude, human-like delays, **mandatory user confirmation before every search/download** (count, sort, time range, download mode) |
