# Quick-Scan 模式示例：社交媒体与政治极化

> **主题**：社交媒体与政治极化（Social Media and Political Polarization）
> **模式**：`quick-scan`（快速扫描，简化流程）
> **语言**：中文为主

---

## Phase 0: Quick Intake（快速需求确认）

**用户输入**：
> 帮我快速梳理一下"社交媒体与政治极化"的研究现状，不需要太详细，给个大致图景就行。

**intake_agent 响应**：

```
已进入 quick-scan 模式。
识别主题：社交媒体与政治极化
默认参数：
  - 时���范围：2015-2025
  - 文献上限：20篇核心论文
  - 输出：主题摘要 + 简要空白提示
  - 跳过阶段：详细质量评分（Phase 7 简化为通过/不通过）

即刻开始检索。
```

---

## Phase 1: Search Strategy（简化检索）

**search_agent 快速检索方案**：

```
英文关键词："social media" AND "political polarization"
          "echo chamber" AND "partisan"
          "filter bubble" AND "political attitudes"
中文关键词："社交媒体" AND "政治极化"
          "信息茧房" AND "政治态度"

数据库：Web of Science (SSCI) + CNKI (CSSCI) + Google Scholar Top Cited
策略：优先纳入高被引论文（>50次）和近三年高影响力期刊发表
```

---

## Phase 2: Screening（快速筛选）

**screen_agent 纳入的20篇核心论文**：

| # | 作者 | 年份 | 标题（简） | 期刊 | 被引 | 语言 |
|---|------|------|-----------|------|------|------|
| 1 | Sunstein, C. | 2017 | #Republic: Divided Democracy | 专著 | 2100+ | EN |
| 2 | Bail, C. et al. | 2018 | Exposure to opposing views on Twitter | PNAS | 1800+ | EN |
| 3 | Barberá, P. | 2015 | Birds of the same feather tweet together | Psychological Science | 900+ | EN |
| 4 | Guess, A. et al. | 2023 | Reshares on social media and political... | Science | 350+ | EN |
| 5 | Boxell, L. et al. | 2017 | Greater internet use is not associated with... | PNAS | 700+ | EN |
| 6 | Levy, R. | 2021 | Social media, news consumption, and polarization | APSR | 400+ | EN |
| 7 | 陈昌凤, 王彦博 | 2021 | 算法推荐与信息茧房：一个批判性考察 | 新闻与传播研究 | 180+ | CN |
| 8 | Zuiderveen Borgesius et al. | 2016 | Should we worry about filter bubbles? | Internet Policy Review | 600+ | EN |
| 9 | Tucker, J. et al. | 2018 | Social media, political polarization, and... | Hewlett Foundation Report | 500+ | EN |
| 10 | Settle, J. | 2018 | Frenemies: How Social Media Polarizes America | 专著 | 300+ | EN |
| 11 | 胡泳 | 2019 | 社交媒体时代的公共领域与极化 | 国际新闻界 | 120+ | CN |
| 12 | Nyhan, B. et al. | 2023 | Like-minded sources on Facebook... | Science | 280+ | EN |
| 13 | 刘海龙, 陈阳 | 2020 | 中国网络舆论极化的特征与成因 | 新闻大学 | 95+ | CN |
| 14 | Rathje, S. et al. | 2021 | Out-group animosity drives engagement on social media | PNAS | 350+ | EN |
| 15 | Prior, M. | 2013 | Media and political polarization | Annual Review of Political Science | 1100+ | EN |
| 16 | 彭兰 | 2022 | 智能传播时代的极化风险与治理 | 编辑之友 | 70+ | CN |
| 17 | Kubin, E. & von Sikorski, C. | 2021 | The role of (social) media in political polarization | Annals of the ICA | 400+ | EN |
| 18 | Bakshy, E. et al. | 2015 | Exposure to ideologically diverse news... | Science | 1500+ | EN |
| 19 | 林如鹏, 张萌 | 2023 | 短视频平台的政治信息接触与态度极化 | 现代传播 | 40+ | CN |
| 20 | Gonzalez-Bailon, S. et al. | 2023 | Asymmetric ideological segregation... | Science | 200+ | EN |

```
语料统计：英文 15篇 / 中文 5篇
方法分布：大规模计算实证 8 | 实验 5 | 理论分析 4 | 质性 1 | 综述 2
```

---

## Phase 3-4: Thematic Summary（主题综合摘要）

### 主题一：回音室与过滤气泡——争论与证据

"回音室"假说是该领域最核心也最具争议的命题。Sunstein（2017）的理论奠基性工作指出，��联网的信息选择性暴露将加剧群体极化。然而实证证据呈现矛盾图景：Bakshy et al.（2015）基于Facebook的大规模数据分析发现，算法确实减少了跨意识形态的信息暴露，但效应量较小，且用户自身选择的影响大于算法。Guess et al.（2023）和Nyhan et al.（2023）通过Facebook和Instagram的准实验进一步表明，关闭算法推荐对政治态度和极化程度几乎无显著影响，对"过滤气泡导致极化"这一叙事构成了重要挑战。在中国语境下，陈昌凤和王彦博（2021）对"信息茧房"概念进行批判性考察，指出该概念在中国学术界存在泛化滥用的问题。

### 主题二：社交媒体的情感极化机制

近年研究从意识形态极化转向情感极化（affective polarization）。Rathje et al.（2021）发现，包含外群体贬损（out-group animosity）的帖子在Facebook和Twitter上获得的互动量显著更高，揭示了平台参与度指标（engagement metrics）与极化内容传播的结构性耦合。Bail et al.（2018）的经典实验则显示，暴露于对立观点不仅未能减少极化，反而加剧了共和党人的保守倾向，提示"更多信息接触"的朴素去极化策略可能适得其反。胡泳（2019）从���贝马斯公共领域理论出发，分析了中国微博空间中情感动员如何取代理性讨论。

### 主题三：媒介生态与制度语境的调节作用

第三组研究强调，极化并非纯粹的技术现象。Prior（2013）指出，美国政治极化的加剧早于社交媒体兴起，有线电视和媒体生态碎片化是更深层的制度驱动力。Boxell et al.（2017）发现，在美国互联网使用率最低的65岁以上群体中极化增速反而最快，进一步削弱了"社交媒体是极化主因"的论点。刘海龙和陈阳（2020）及林如鹏和张萌（2023）则分析了中国特有的平台治理逻辑和审核机制如何以不同方式塑造舆论极化的表现形式。

---

## 空白提示（Quick Gap Notes）

1. **因果识别不足**：多数研究为相关性分析，真正的因果推断设计（如2023年 Science 系列的准实验）仍属少数，需更多随机对照实验。
2. **非西方民主体制下的极化**：现有理论高度嵌入于美国两党制语境，对威权体制下或多党制下社交媒体与极化关系的理解极为有限。
3. **短视频与新平台形态**：TikTok/抖音、YouTube Shorts 等短视频平台的极化效应研究刚刚起步（林如鹏、张萌，2023），亟需扩展。

---

## 质量检查（Quick Pass/Fail）

```
检索覆盖：PASS — 核心高被引文献均已纳入
主题连贯：PASS — 三个主题形成"现象-机制-语境"的递进逻辑
引文格式：PASS — 快速模式下采用简化引用，格式一致
时效性：  PASS — 含2023年Science系列最新实证

Quick-scan 评估：通过 ✓
如需完整评分和详细综述，请切换至 full-review 模式。
```

> 本示例展示了 `quick-scan` 模式的精简流程。与 `full-review` 相比，跳过了详细的引文核查（Phase 6）和量化评分（Phase 7），综述正文压缩为主题摘要形式。适用于课题立项前的文献预调研或研究方向探索。
