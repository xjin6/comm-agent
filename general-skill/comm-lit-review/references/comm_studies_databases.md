# 传播学学术数据库指南 Communication Studies Databases Guide

> 供 `search_strategist_agent` 使用
> 帮助选择合适的数据库进行文献检索

---

## 英文数据库

### 核心数据库（必须检索）

| 数据库 | 覆盖范围 | 获取方式 | 最适用于 |
|--------|---------|---------|---------|
| Communication & Mass Media Complete (CMMC) | 传播学最全面的索引数据库，含 700+ 期刊 | EBSCO（机构订阅） | 传播学专用主检索数据库 |
| Web of Science (SSCI) | SSCI 索引期刊，含引文数据 | Clarivate（机构订阅） | 引文分析、影响因子、核心期刊 |
| Scopus | 比 WoS 更广的覆盖，含引文数据 | Elsevier（机构订阅） | 综合覆盖、作者档案、h-index |

### 补充数据库

| 数据库 | 覆盖范围 | 获取方式 | 最适用于 |
|--------|---------|---------|---------|
| Google Scholar | 最广泛覆盖，含灰色文献 | 免费 | 补充检索、引文追踪、滚雪球法 |
| Semantic Scholar | AI 驱动学术搜索，2亿+ 论文 | 免费（API 可用） | 滚雪球扩展、引文网络、论文推荐 |
| JSTOR | 历史档案，含早期传播学期刊 | JSTOR（机构订阅） | 经典/基础性文献 |
| PsycINFO | 心理学数据库，含传播心理研究 | APA/EBSCO（机构订阅） | 媒体心理学、说服、人际传播 |
| PubMed / MEDLINE | 生物医学与健康科学 | 免费 | 健康传播、医疗信息 |
| ERIC | 教育资源信息中心 | 免费 | 媒体素养、教育传播 |
| ACM Digital Library | 计算机科学 | ACM（机构订阅） | HCI、计算传播、人机交互 |
| IEEE Xplore | 电子工程与计算机科学 | IEEE（机构订阅） | 技术驱动的传播研究 |

### 免费/开放获取

| 数据库 | 说明 |
|--------|------|
| Google Scholar | 全覆盖免费搜索 |
| Semantic Scholar | AI 驱动论文推荐 |
| DOAJ (Directory of Open Access Journals) | 开放获取期刊目录 |
| OpenAlex | 开放学术图谱，替代 Microsoft Academic |
| BASE (Bielefeld Academic Search Engine) | 学术搜索引擎 |
| CORE | 全球开放获取论文聚合 |
| arXiv | 预印本（计算传播相关） |
| SSRN | 社会科学预印本 |

---

## 中文数据库

### 核心数据库

| 数据库 | 覆盖范围 | 获取方式 | 最适用于 |
|--------|---------|---------|---------|
| CNKI（中国知网） | 中国最全面的学术数据库 | 机构订阅 | 中文传播学主检索 |
| 万方数据 | 中国第二大学术数据库 | 机构订阅 | 补充 CNKI 检索 |
| CSSCI 索引 | 南京大学编制的中国人文社科引文索引 | 南京大学（查询） | 期刊质量过滤 |
| 维普期刊 | 中文科技期刊 | 机构订阅 | 补充检索 |

### 特殊来源

| 数据库 | 说明 |
|--------|------|
| 华艺数位 (Airiti Library) | 台湾学术文献 |
| 超星发现 | 图书 + 期刊整合搜索 |
| 百度学术 | 中文学术搜索引擎（免费） |
| 国家哲学社会科学文献中心 | 国家级开放获取平台 |

---

## 检索策略设计

### 第一步：关键词构建

```
研究主题 → 核心概念拆解 → 同义词/近义词扩展 → 双语关键词

示例：算法推荐与新闻消费
  英文：
    概念1: algorithm* OR "algorithmic recommendation" OR "algorithmic curation" OR "news feed algorithm"
    概念2: "news consumption" OR "news use" OR "news exposure" OR "news engagement" OR "news avoidance"
    组合: (概念1) AND (概念2)
  
  中文：
    概念1: 算法推荐 OR 算法分发 OR 信息流 OR 个性化推荐
    概念2: 新闻消费 OR 新闻使用 OR 新闻接触 OR 新闻回避
    组合: (概念1) AND (概念2)
```

### 第二步：数据库选择

| 研究方向 | 推荐数据库组合 |
|---------|-------------|
| 一般传播学 | CMMC + WoS/Scopus + Google Scholar + CNKI |
| 政治传播 | CMMC + WoS + JSTOR + CNKI |
| 健康传播 | CMMC + PubMed + PsycINFO + CNKI |
| 计算传播/HCI | CMMC + ACM DL + Scopus + arXiv + CNKI |
| 新闻学 | CMMC + WoS + JSTOR + CNKI |
| 媒体心理学 | PsycINFO + CMMC + WoS + CNKI |
| 互联网研究 | CMMC + ACM DL + Scopus + Google Scholar + CNKI |

### 第三步：检索记录模板

```
数据库: [名称]
检索日期: [YYYY-MM-DD]
检索式: [完整布尔表达式]
时间范围: [YYYY-YYYY]
语言限制: [English / Chinese / Both]
文献类型: [期刊文章 / 会议论文 / 书籍章节 / 全部]
命中数量: [N]
导入数量: [N]（去重后）
```

### 第四步：滚雪球法

1. **前向追踪**: 从核心论文的参考文献中寻找相关来源
2. **后向追踪**: 通过 Google Scholar / Semantic Scholar 查找引用了核心论文的后续研究
3. **作者追踪**: 关注核心论文作者的其他相关发表
4. **期刊追踪**: 在核心期刊中浏览近期目录

---

## 全文获取策略

### 获取优先级

1. 机构数��库直接下载
2. 开放获取版本（检查 Unpaywall, CORE, 作者个人页面）
3. 预印本版本（arXiv, SSRN, 作者 ResearchGate/Academia.edu）
4. 馆际互借请求
5. 报告给用户手动获取（提供 DOI 和链接列表）

### 无法获取全文时的处理

- 记录在缺失列表中，提供 DOI/URL
- 基于标题/摘要信息进行初步评估
- 在最终报告中标注"基于摘要评估"
- 不基于无法验证的摘要做出强论断
