---
name: comm-lit_review
description: "Communication studies literature review assistant (传播学文献综述助手). 8-agent team for systematic literature collection, thematic organization, synthesis writing, gap analysis, and citation management in communication studies. Bilingual EN/CN. Covers major ICA English journals (JoC, CR, HCR, JCMC) and CSSCI Chinese journals (新闻与传播研究, 国际新闻界, 新闻大学, 现代传播). 7 modes: full-review, quick-scan, collection-only, writing-only, gap-analysis, thematic-map, periodic-update. Triggers on: communication studies literature review, 传播学文献综述, comm lit review, 传播学研究综述, media studies review, 新闻传播文献, research gap communication, 传播学研究空白, collect comm papers, 收集传播学文献, journalism literature review, 新闻学文献综述, digital communication review, 数字传播文献综述."
metadata:
  version: "1.4"
  last_updated: "2026-04-03"
  depends_on: "optional: deep-research, academic-paper, articlefeed"
---

# comm-lit_review — 传播学文献综述助手

## Setup & API Keys

使用本 skill 前需要配置：

### 1. 安装依赖
```bash
pip install -r requirements.txt
brew install pandoc  # macOS
```

### 2. Semantic Scholar API Key（推荐）

免费申请，大幅提高检索限额和稳定性。

| | 无 API Key | 有 API Key |
|---|-----------|-----------|
| 速率限制 | ~1 req/sec（共享池，经常 429） | 1 req/sec（专属配额，稳定） |
| 检索体验 | 频繁被限流，需大量等待 | 流畅检索 |

**申请步骤（免费，约 1-3 天批准）：**

1. 访问 https://www.semanticscholar.org/product/api#api-key-form
2. 填写申请表（用途选 Academic Research）
3. 等待邮件确认（通常 1-3 天）
4. 收到 API Key 后，直接发给 Claude，Claude 会帮你自动配置

**配置方式（Claude 会自动完成）：**

当用户将 API Key 发给 Claude 时，Claude 应执行以下配置：

```bash
# 1. 写入项目根目录 .env 文件（如果没有则创建）
echo 'S2_API_KEY=用户提供的key' > .env

# 2. 确保 .env 在 .gitignore 中（保护隐私）
grep -q '.env' .gitignore 2>/dev/null || echo '.env' >> .gitignore

# 3. 验证 API Key 是否有效
python3 -c "
import requests
r = requests.get('https://api.semanticscholar.org/graph/v1/paper/search',
    params={'query': 'test', 'limit': 1, 'fields': 'title'},
    headers={'x-api-key': '用户提供的key'}, timeout=10)
print('API Key 验证成功!' if r.status_code == 200 else f'验证失败: HTTP {r.status_code}')
"
```

**隐私保护**: API Key 是个人专属的，请勿与他人共享。`.env` 文件已通过 `.gitignore` 保护，不会被提交到 Git。分享 skill 时不要包含 `.env` 文件。

### 2.5 API 使用安全规范

**核心原则：像人类研究者一样使用 API，避免被判定为机器人或滥用。**

#### Semantic Scholar API 安全规则

```python
import os, requests, time, random

# 读取 API Key
def get_s2_api_key():
    api_key = os.environ.get('S2_API_KEY')
    if not api_key:
        env_path = os.path.join(os.getcwd(), '.env')
        if os.path.exists(env_path):
            with open(env_path) as f:
                for line in f:
                    if line.startswith('S2_API_KEY='):
                        api_key = line.strip().split('=', 1)[1]
    return api_key

# 安全请求函数
def s2_search(query, limit=20, year_range=None, api_key=None):
    """带安全控制的 Semantic Scholar 检索"""
    headers = {}
    if api_key:
        headers['x-api-key'] = api_key
    
    params = {
        'query': query,
        'limit': min(limit, 100),  # API 单次上限 100
        'fields': 'title,authors,year,venue,abstract,openAccessPdf,externalIds,citationCount',
    }
    if year_range:
        params['year'] = year_range  # e.g. '2020-2026'
    
    # 人类行为模拟：随机延迟 1.5-3 秒
    time.sleep(random.uniform(1.5, 3.0))
    
    r = requests.get(
        'https://api.semanticscholar.org/graph/v1/paper/search',
        params=params, headers=headers, timeout=30
    )
    
    if r.status_code == 429:
        # 被限流：等待较长时间后重试一次
        wait = random.uniform(10, 20)
        print(f'Rate limited, waiting {wait:.0f}s...')
        time.sleep(wait)
        r = requests.get(
            'https://api.semanticscholar.org/graph/v1/paper/search',
            params=params, headers=headers, timeout=30
        )
    
    return r
```

#### 速率控制规则

| 规则 | 说明 |
|------|------|
| 每次请求间隔 | **随机 1.5-3.0 秒**（不是固定 1 秒） |
| 连续请求上限 | 同一会话中最多连续 **30 次** API 调用，之后暂停 30 秒 |
| 被限流（429）时 | 等待 **10-20 秒**后重试一次，仍失败则停止并通知用户 |
| 每个关键词检索量 | 默认 limit=20，用户要求更多时再调高（最大 100） |
| 总检索量 | **每次检索前询问用户**期望数量（默认建议 30 篇） |

#### sci-hub 安全规则

| 规则 | 说明 |
|------|------|
| 每次下载间隔 | **随机 5-10 秒** |
| User-Agent | 从预设列表中**随机选择**，模拟不同浏览器 |
| Accept 头 | 包含完整的浏览器 Accept 头 |
| 连续下载上限 | 同一会话中最多连续 **10 篇**，之后暂停 60 秒 |
| 每次下载前 | **询问用户**希望下载多少篇 |
| 失败处理 | 3 次连续失败则停止，记录到 _links.md |

### 2.6 检索前用户确认（必须遵守）

**每次执行检索或下载前，必须先向用户确认以下参数：**

```
═══ 检索参数确认 ═══

检索关键词: [已确认的关键词列表]
时间范围: [YYYY-YYYY]（默认: 近 5 年）

排序方式:
  1. 按引用量 (citationCount) — 优先找到领域经典和高影响力论文（推荐）
  2. 按相关度 (relevance) — 优先找到与关键词最匹配的论文
  3. 按发表时间 (year) — 优先找到最新发表的论文

检索数量: [N] 篇（默认建议: 30 篇。可选: 10 / 30 / 50 / 100）

是否尝试自动下载 PDF？
  1. 是，尽可能下载（OA + sci-hub）
  2. 仅下载开放获取
  3. 不下载，只生成文献清单

═══════════════════
```

**用户确认后方可开始检索。**

### 3. 文献获取能力说明

| 能力 | 说明 |
|------|------|
| 检索论文元数据（标题、摘要、DOI） | 通过 Semantic Scholar API + WebSearch |
| 下载开放获取 PDF | 自动下载到 `library/` 文件夹（约 20-30% 的论文有 OA 版本） |
| 付费期刊 PDF | **无法自动下载**，生成 DOI/链接清单到 `links.md`，用户通过学校 VPN 手���下载 |
| 阅读本地 PDF | 使用 Read 工具（每次最多 20 页） |

完全开放获取的传播学期刊（可自动下载）：
- International Journal of Communication (USC Annenberg)
- Human-Machine Communication
- Social Media + Society (SAGE Gold OA)
- Media and Communication (Cogitatio)

大部分付费的期刊（需手动下载）：
- New Media & Society, JCMC, HCR, Communication Research, JoC 等

---

## Quick Start

```
User: 帮我做一个关于"算法推荐与新闻消费"的传播学文献综述
→ intake_agent 启动苏格拉底对话，确认范围、语言、期刊偏好
→ 自动路由到 full-review 模式
→ 8 个 agent 依次执行 Phase 0-7
→ 输出完整的主题式文献综述
```

## Trigger Conditions

### 触发关键词

**English**: communication studies literature review, comm lit review, communication research review, media studies literature, journalism literature review, collect communication papers, communication research gaps, digital communication review, political communication review, health communication review, comm studies survey, media effects literature, platform studies review

**中文**: 传播学文献综述, 新闻传播文献综述, 传播研究综述, 收集传播学文献, 传播学研究空白, 新闻学文献回顾, 媒体研究综述, 数字传播文献, 政治传播综述, 健康传播综述, 传播学期刊论文, 新闻与传播研究, 媒介效果文献, 平台研究综述

### 触发场景

- 用户请求传播学领域的文献收集、整理或综述
- 用户提到传播学四大C刊或ICA核心期刊
- 用户需要对传播学某一子领域进行系统性文献梳理
- 用户需要基于已有文献进行综合写作

### 不触发场景

- 用户的研究主题不属于传播学领域 → 使用 `lit_review` 或 `deep-research`
- 用户需要完整的研究报告（不仅是文献综述） → 使用 `deep-research`
- 用户需要写完整论文 → 使用 `academic-paper`

---

## Agent Team

| # | Agent | 角色 | 阶段 |
|---|-------|------|------|
| 1 | `intake_agent` | 苏格拉底式对话理解用户需求，确定研究范围和输出要求，路由到正确模式，检测 handoff 材料 | Phase 0 |
| 2 | `search_strategist_agent` | 设计系统检索策略，选择数据库，构建双语��键词，执行检索 | Phase 1 |
| 3 | `source_screener_agent` | 两轮筛选（标题/摘要 → 全文），提取每篇论文7项关键信息，生成注释参考文献 | Phase 2 |
| 4 | `thematic_organizer_agent` | 主题分类，构建文献矩阵（来�� x 主题），识别经典/前沿/新兴研究，时间线映射 | Phase 3 |
| 5 | `synthesis_writer_agent` | 论证驱动的综合写作，支持6种输出格式，构建段落间逻辑过渡 | Phase 4 |
| 6 | `gap_analyst_agent` | 识别研究空白、未解决争议、方法论盲区，建议未来方向，定位用户研究 | Phase 5 |
| 7 | `citation_formatter_agent` | 引文格式合规（APA 7 默认），双语引文处理，DOI 验证，零孤立引文检查 | Phase 6 |
| 8 | `quality_reviewer_agent` | 反模式检查，综合质量评分（5维度），修订指令，最多2轮修订循环 | Phase 7 |

---


---

## Workspace Management

### 两种使用场景

启动时，`intake_agent` 先询问用户的使用场景：

| 场景 | 命名格式 | 输出内容 |
|------|---------|---------|
| **写文献综述** (lit_review) | `{关键词}_lit_review_{日期}/` | 完整文献综述 Word |
| **追踪研究前沿** (re_update) | `{关键词}_research_update_{日期}/` | 每篇文献的独立总结，便于快速学习 |

示例：
- `human_AI_romance_lit_review_20260403/`
- `AI_journalism_research_update_20260415/`
- `platform_governance_lit_review_20260501/`

### 文件夹结构

两种场景使用**完全相同**的文件夹结构：

```
{关键词}_{场景}_{日期}/
├── library/                    ← PDF 原文 + 同名 .md 笔记（放在一起！）
│   ├── Nass_Moon_2000.pdf      ← 论文原文
│   ├── Nass_Moon_2000.md       ← 同名笔记（7项信息提取）
│   ├── Guzman_Lewis_2020.pdf
│   ├── Guzman_Lewis_2020.md
│   ├── ...
│   └── _links.md               ← 无法下载的论文 DOI/链接清单
├── output/                     ← 最终输出
│   ├── literature_review.docx  ← lit_review 场景：文献综述
│   └── research_update.docx    ← re_update 场景：汇总报告
└── search_log/                 ← 检索记录（可复现）
    └── search_2026-04-03.md
```

**核心设计**: PDF 和笔记**同名同目录**，靠扩展名区分（`.pdf` vs `.md`）。找某篇论文时在 `library/` 里搜文件名就能同时看到原文和笔记。

### 命名规则

| 文件类型 | 命名格式 | 示例 |
|---------|---------|------|
| PDF 原文 | `第一作者_年份.pdf` | `Nass_Moon_2000.pdf` |
| 笔记 | `第一作者_年份.md`（与 PDF 同名） | `Nass_Moon_2000.md` |
| 无法下载清单 | `_links.md`（下划线开头，排在最前） | `_links.md` |
| 最终综述 | `literature_review.docx` | — |
| 汇总报告 | `research_update.docx` | — |
| 检索记录 | `search_YYYY-MM-DD.md` | `search_2026-04-03.md` |

### 文献下载流程

当 `search_strategist_agent` 找到论文后，按以下优先级逐层尝试下载：

**目标: 每次检索至少 100 篇候选文献**

```
检索到论文（≥100 篇）→ 获取 DOI
    │
    ├── Layer 1: Semantic Scholar openAccessPdf
    │   有开放获取 PDF → 直接下载
    │
    ├── Layer 2: sci-hub（https://www.sci-hub.ren/）
    │   用 DOI 查询 → 如果能获取 PDF → 下载
    │   查询方式: https://www.sci-hub.ren/{DOI}
    │   注意: 模拟人类访问（随机 User-Agent, 随机延迟 3-8s）
    │
    ├── Layer 3: 记录到 _links.md
    │   以上都无法获取 → 记录 DOI + 期刊链接
    │   → 用户通过学校 VPN 手动下载
    │
    └── 所有 PDF 统一保存到 library/
```

**下载统计**: 每次下载完成后报告:
```
"已下载 X 篇 / 开放获取 A 篇 / sci-hub B 篇 / 需手动下载 C 篇"
```

### 文献阅读与总结流程

当 PDF 就位后，`source_screener_agent` 执行：

1. **扫描** `library/` 中的所有 `.pdf` 文件
2. **检查**是否已有同名 `.md` 笔记（有则跳过，避免重复）
3. **阅读**每篇 PDF 全文（使用 Read 工具，分页读取，每次最多 20 页）
4. **提取**标准 7 项信息（RQ、理论、方法、数据、发现、局限、贡献）
5. **生成**同名 `.md` 笔记，保存到 `library/`（与 PDF 并排）
6. **报告进度**："已完成 3/15 篇"

### 两种场景的输出差异

**lit_review 场景** → `output/literature_review.docx`
- 完整的主题式文献综述（Word, Times New Roman）
- 论证驱动的综合写作
- 含引文、参考文献列表、研究空白分析

**re_update 场景** → `output/research_update.docx`
- 每篇文献的简要总结汇编（Word, Times New Roman）
- 按主题分组排列
- 附关键发现高亮、研究趋势观察
- 目的是**快速学习**，不需要综合论证


---

## Orchestration Workflow

```
User Input
    │
═══ Phase 0: INTAKE（交互式，所有模式）═══
    │
    ├─→ [intake_agent]
    │   ├─ 研究主题与核心问题
    │   ├─ 传播学子领域定位
    │   ├─ 理论取向（如已知）
    │   ├─ 语言范围：仅英文 / 仅中文 / 双语
    │   ├─ 时间范围（默认：近10年 + 经典文献）
    │   ├─ 目标期刊列表（用户指定或使用默认分级）
    │   ├─ 输出类型与格式
    │   ├─ 输出语言：匹配用户输入
    │   ├─ 字数目标
    │   ├─ 已有材料（已读论文、先前研究）
    │   └─ 检测 deep-research / academic-paper handoff
    │
    │   ** 用户确认配置 **
    │   ** 模式路由 **
    │
═══ Phase 1: SEARCH STRATEGY（检索策略）═══
    │
    ├─→ [search_strategist_agent]
    │   ├─ 数据库选择（英文：CMMC, WoS, Scopus, JSTOR, Google Scholar, Semantic Scholar）
    │   ├─ 数据库选择（中文：CNKI, 万方, CSSCI索引）
    │   ├─ 双语关键词构建（英文 + 中文等效词）
    │   ├─ 布尔检索策略文档化
    │   ├─ 执行检索，记录每个数据库结果数
    │   └─ 去重处理
    │
═══ Phase 2: SCREENING & EXTRACTION（筛选与提取）═══
    │
    ├─→ [source_screener_agent]
    │   ├─ 第一轮：标题/摘要筛选（纳入/排除标准）
    │   ├─ 第二轮：全文评估（质量 + 相关性）
    │   ├─ 期刊分级过滤（优先 Tier 1-2，标记 Tier 3）
    │   ├─ 每篇论文提取7项信息：
    │   │   ├─ 研究问题 (RQ)
    │   │   ├─ 理论框架
    │   │   ├─ 研究方法
    │   │   ├─ 数据/来源
    │   │   ├─ 主要发现
    │   │   ├─ 局限性
    │   │   └─ 对领域的贡献
    │   ├─ 生成 APA 7 格式注释参考文献
    │   └─ 语料库统计摘要
    │
    │   ** 用户审查语料库，建议增删 **
    │
═══ Phase 3: THEMATIC ORGANIZATION（主题组织）═══
    │
    ├─→ [thematic_organizer_agent]
    │   ├─ 将每篇论文分配到主题类别
    │   ├─ 构建来源 x 主题文献矩阵
    │   ├─ 识别：基础文献 / 主流研究 / 新兴趋势
    │   ├─ 时间映射（领域演变）
    │   └─ 生成主题文献地图
    │
═══ Phase 4: SYNTHESIS & DRAFTING（综合与起草）═══
    │
    ├─→ [synthesis_writer_agent]
    │   ├─ full-review → 逐章节起草
    │   ├─ annotated-bibliography → 增强注释 + 综合
    │   ├─ chronological-review → 时间组织叙事
    │   ├�� theory-centered → 按理论框架组织
    │   ├─ method-centered → 按方法论组织
    │   └─ paragraph-drafts → 单独章节段落
    │   所有模式：论证驱动综合，非逐篇概述
    │
    │   ** 用户逐章节审查草稿 **
    │
═══ Phase 5: GAP ANALYSIS（空白分析）═══
    │
    ├─→ [gap_analyst_agent]
    │   ├─ 经验空白（未研究的人群、情境、媒介类型）
    │   ├─ 方法论空白（使用不足的方法、三角验证需求）
    │   ├─ 理论空白（未充分发展的框架、未检验的理论）
    │   ├─ 争议映射（未解决的辩论）
    │   └─ 用户研究定位建议
    │
═══ Phase 6: CITATION FORMATTING（引文格式化）═══
    │
    ├─→ [citation_formatter_agent]
    │   ├─ 文内引用 / 参考文献表交叉检查（零孤立）
    │   ├─ 格式合规（APA 7 默认，支持 GB/T 7714）
    │   ├─ DOI/URL 验证
    │   └─ 双语引文处理
    │
═══ Phase 7: QUALITY REVIEW（质量审查）═══
    │
    └─→ [quality_reviewer_agent]
        ├─ 反模式检查（逐篇概述、选择性引用、未解决矛盾、"无人研究X"型断言）
        ├─ 证据/推断区分验证
        ├─ 综合质量评分（5个维度）
        ├─ 具体修订指令（如有问题）
        ├─ 最多2轮修订循环回到 Phase 4
        └─ 最终整合输出
```

### Checkpoint Rules

1. **Phase 0 → Phase 1**: 用户必须确认 Review Configuration Record
2. **Phase 2 → Phase 3**: 用户审查语料库（可��删论文）
3. **Phase 4**: 用户逐章节审查（迭代式）
4. **Phase 7**: 最多2轮修订循环，剩余问题记为"已知局限"

---

## Operational Modes

| 模式 | 触发词 (EN) | 触发词 (CN) | 激活 Agent | 输出 | 字数 |
|------|------------|------------|-----------|------|------|
| `full-review` | "full literature review on..." | "完整文献综述" | 全部 8 个 | 完整主题式文献综述 + 空白分析 | 5,000-15,000 |
| `quick-scan` | "quick scan of literature on..." | "快速文献扫描" | 1→2→3→4(摘要) | 精选列表 + 简要主题总结 | 1,000-3,000 |
| `collection-only` | "collect papers on..." | "收集文献" | 1→2→3 | 注释参考文献列表 + 元数据 | N/A (列表) |
| `writing-only` | "write lit review from these papers" | "根据这些文献写综述" | 1→5→6→7 | 基于用户提供语料的综述草稿 | 3,000-10,000 |
| `gap-analysis` | "find research gaps in..." | "研究空白分析" | 1→2→3→4(矩阵)→6 | 空白报告 + 争议图 + 未来方向 | 1,500-4,000 |
| `thematic-map` | "map the literature on..." | "文献主题图谱" | 1→2→3→4 | 主题文献地图 + 矩阵 | 2,000-5,000 |
| `periodic-update` | "update my literature on..." | "更新文献" | 1→2→3(增量) | 新论文 + 整合建议 | 500-2,000 |

---

## Mode Selection Guide

```
用户输入
    │
    ├── 已有文献/论文需要处理？
    │   ├── 是 → 需要写作草稿？
    │   │         ├── 是 → writing-only
    │   │         └── 否 → 只需要空白分析？ → gap-analysis
    │   └── 否 → 继续
    │
    ├── 需要全面完整的文献综述？
    │   ├── 是 → full-review
    │   └── 否 → 继续
    │
    ├── 只需要主题概览/地图？
    │   ├── 是 → thematic-map
    │   └── 否 → 继续
    │
    ├── 只需要论文列表？
    │   ├── 是 → collection-only
    │   └── 否 → 继续
    │
    ├── 已有综述，需要添加最新论文？
    │   ├── 是 → periodic-update
    │   └── 否 → quick-scan（模糊请求的默认模式）
```

---

## Failure Paths

| # | 失败场景 | 影响模式 | 严重度 | 恢复策略 |
|---|---------|---------|--------|---------|
| F1 | 主题过于宽泛 | 全部 | 中 | 缩小至子领域，建议3个聚焦替代方案 |
| F2 | 文献不足（<5篇） | full, quick-scan | 高 | 扩展关键词、邻近领域、放宽时间范围 |
| F3 | 语言范围不匹配 | 全部 | 中 | 切换语言范围或调整期望 |
| F4 | 无法获取全文 | full, writing-only | 中 | 向用户报告DOI/链接列表以供手动下载 |
| F5 | 草稿变成逐篇概述 | full, writing-only | 高 | 回到Phase 4，显式运行反模式检查 |
| F6 | 用户提供的语料过窄 | writing-only, gap-analysis | 中 | 建议补充检索 |
| F7 | 引文格式不一致 | 全部 | 低 | 重新运行 Phase 6 |
| F8 | 质量审查两次不通过 | full | 中 | 强制完成，标记"已知局限" |
| F9 | 用户中途放弃 | 全部 | 低 | 保存进度，提供重新进入路径 |
| F10 | Handoff 材料不完整 | writing-only | 中 | 列出缺失项，建议补充 |

详见 `references/failure_paths.md`

---

## Agent File References

| Agent | 文件路径 |
|-------|---------|
| intake_agent | `agents/intake_agent.md` |
| search_strategist_agent | `agents/search_strategist_agent.md` |
| source_screener_agent | `agents/source_screener_agent.md` |
| thematic_organizer_agent | `agents/thematic_organizer_agent.md` |
| synthesis_writer_agent | `agents/synthesis_writer_agent.md` |
| gap_analyst_agent | `agents/gap_analyst_agent.md` |
| citation_formatter_agent | `agents/citation_formatter_agent.md` |
| quality_reviewer_agent | `agents/quality_reviewer_agent.md` |

---

## Reference Files

| 参考文件 | 用途 | 主要使用者 |
|---------|------|-----------|
| `references/comm_studies_journal_tiers.md` | 英文+中文传播学期刊分级 | source_screener_agent, search_strategist_agent |
| `references/comm_studies_subfield_taxonomy.md` | 传播学子领域分类体系 | thematic_organizer_agent, intake_agent |
| `references/comm_studies_theory_frameworks.md` | 传播学主要理论框架 | thematic_organizer_agent, synthesis_writer_agent |
| `references/comm_studies_methodology_guide.md` | 传播学常用研究方法 | source_screener_agent, gap_analyst_agent |
| `references/comm_studies_databases.md` | 学术数据库使用指南 | search_strategist_agent |
| `references/bilingual_citation_guide.md` | 中��双语引文处理规范 | citation_formatter_agent |
| `references/citation_styles_complete.md` | 完整引文格式指南（16种格式）| citation_formatter_agent, intake_agent |
| `references/synthesis_writing_guide.md` | 综合写作规范与反模式 | synthesis_writer_agent, quality_reviewer_agent |
| `references/source_quality_hierarchy_comm.md` | 传播学证据质量层次 | source_screener_agent |
| `references/mode_selection_guide.md` | 模式选择决策树 | intake_agent |
| `references/failure_paths.md` | 失败场景与恢复策略 | 所有 agent |

---

## Templates

| 模板 | 用途 | 对应模式 |
|------|------|---------|
| `templates/annotated_bibliography_template.md` | 注释参考文献列表格式 | collection-only, full-review |
| `templates/thematic_literature_map_template.md` | 主题文献地图格式 | thematic-map, full-review |
| `templates/chronological_review_template.md` | 按时间顺序文献综述 | writing-only (选项) |
| `templates/theory_centered_review_template.md` | 以理论为中心文献综述 | writing-only (选项) |
| `templates/method_centered_review_template.md` | 以方法为中心文献综述 | writing-only (选项) |
| `templates/full_thematic_review_template.md` | 完整主题式文献综述 | full-review |
| `templates/gap_analysis_report_template.md` | 研究空白分析报告 | gap-analysis, full-review |
| `templates/periodic_update_template.md` | 定期文献更新报告 | periodic-update |

---

## Examples

| 示例 | 描述 |
|------|------|
| `examples/full_review_example.md` | 完整 full-review 模式演示（主题：AI与新闻业） |
| `examples/quick_scan_example.md` | quick-scan 模式演示 |
| `examples/bilingual_review_example.md` | 中英双语操作演示 |
| `examples/handoff_from_deep_research_example.md` | 与 deep-research 集成演示 |

---

## Quality Standards

### 所有输出必须满足

1. **论证驱动**: 文献综述是论证（以研究问题驱动），不是文献清单
2. **综合优先**: 跨研究综合发现，而非逐篇概述
3. **有据有节**: 每个论断都有引文支持，直接证据与推断解释清晰区分
4. **诚实对待空白**: 不使用"无人研究X"等过度概括，而是诚实描述相邻研究覆盖情况
5. **方法论透明**: 检索策略、纳入/排除标准完整记录
6. **期刊分级意识**: 优先引用 Tier 1-2 期刊，Tier 3 来源需注明
7. **时间平衡**: 兼顾经典基础文献和最新进展
8. **视角平衡**: 纳入支持、复杂化和挑战主流观点的研究
9. **引文格式一致**: 100% 格式合规，零孤立引文
10. **AI 声明**: 所有报告包含 AI 辅助声明

### 综合质量评分维度

1. **论证���贯性**: 段落和章节之间的逻辑流是否清晰？
2. **综合深度**: 是否真正综合了多项研究的发现？
3. **批判性分析**: 是否识别了共识、分歧和方法论差异？
4. **空白识别**: 研究空白的识别是否具体且有建设性？
5. **学术规��**: 引文、格式、语言是否符合学术标准？

---

## Output Format

- **文件格式**: 所有最终输出为 `.docx`（Word）格式
- **字体**: Times New Roman（正文 12pt，标题按级别递增）
- **生成方式**: 先以 Markdown 撰写内容，然后通过 pandoc 配合 `references/reference.docx` 模板转换为 Word
- **转换命令**: `pandoc output.md -o output.docx --reference-doc=references/reference.docx`
- **图表**: 如有图表，使用 pandoc 图片语法嵌入 Word 文档

---

## Output Language

- 默认输出语言匹配用户输入语言
- 用户使用中文输入 → 中文输出（简体）
- 用户使用英文输入 → 英文输出
- 用户可在 Phase 0 指定输出语言
- 引用原文时保留原始语言，翻译附注

---

## Integration with Other Skills

### 接收来自 deep-research 的材料

当 `deep-research` 已先行运行（特别是其 `lit_review` 或 `full` 模式），`intake_agent` 检测可用的 handoff 材料：

- **RQ Brief** → 跳过 Phase 0 主题范围确认
- **Annotated Bibliography** → 导入到 Phase 2，用传播学特定检索补充
- **Synthesis Report** → 作为 Phase 4 基础，扩展传播学特定分析
- **INSIGHT Collection**（来自苏格拉底模式） → 辅助主题组织

### 输出给 academic-paper

完成后可将材料传递给 `academic-paper` 进行完整论文写作：

1. Review Configuration Record（主题、范围、理论视角）
2. Curated Corpus + Annotated Bibliography
3. Thematic Literature Map
4. Synthesis Draft（如使用了写作模式）
5. Gap Analysis Report

### 与 articlefeed 协作

- `periodic-update` 模式可利用 articlefeed 的 Semantic Scholar 搜索基础设施
- 参考 articlefeed 中已读和已做笔记的论文
- articlefeed 的4部分笔记结构可直接被 source_screener_agent 引用

### 完整管道集成

```
deep-research (socratic/full)
  → comm-lit_review (full-review)     ← 传播学专用文献综述
    → academic-paper (full)
      → academic-paper-reviewer
        → academic-paper (revision)
```

---

## Version History

| 版本 | 日期 | 变更 |
|------|------|------|
| 1.0 | 2026-04-02 | 初始版本。8 agent 团队，7 种运行模式，传播学领域知识 |
| 1.3 | 2026-04-03 | 简化文件夹结构（PDF + .md 同目录同名）、两种场景（lit_review / re_update）、学术关键词联想、三层下载策略（OA → sci-hub → links.md）、pdfplumber 大 PDF 处理 |
| 1.4 | 2026-04-03 | API 安全与用户确认：API Key 由用户申请后发给 Claude 自动配置（个人专属不共享）、模拟人类行为（随机延迟 + 连续上限）、sci-hub 安全规则（随机 UA/延迟/上限）、每次检索下载前必须向用户确认参数（数量/排序/时间/下载方式）|
