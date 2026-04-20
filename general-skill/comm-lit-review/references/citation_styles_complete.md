# 引文格式完整指南 / Complete Citation Style Guide

> 供 `citation_formatter_agent` 和 `intake_agent` 使用
> 用户在 Phase 0 选择引文格式，Phase 6 统一格式化输出

---

## 支持的引文格式一览 / Supported Citation Styles

### 按学科分类 / By Discipline

| 格式 / Style | 版本 | 适用学科 / Discipline | 文内引用 / In-text | 常见期刊/领域 |
|-------------|------|---------------------|-------------------|-------------|
| **APA 7** | 第7版 (2020) | 社会科学（心理学、传播学、教育学、社会学）| (Author, Year) | 传播学四大C刊、SSCI 社科期刊 |
| **Chicago Author-Date** | 第17版 (2017) | 社会科学通用 | (Author Year) | 政治学、经济学、部分传播学 |
| **Chicago Notes-Bib** | 第17版 (2017) | 人文学科（历史、哲学、艺术）| 脚注¹ + 参考文献 | 历史学、哲学、文化研究 |
| **MLA 9** | 第9版 (2021) | 人文学科（文学、语言学、文化研究）| (Author Page) | 文学期刊、语言学 |
| **Harvard** | 无统一版本 | 英联邦国家通用 | (Author, Year) | 英国、澳洲大学广泛使用 |
| **IEEE** | 2024 | 工程、计算机科学、技术 | [1] 数字编号 | IEEE 期刊、CS 会议 |
| **Vancouver** | ICMJE | 医学、健康科学 | ¹ 或 (1) 数字编号 | 医学期刊 (NEJM, Lancet) |
| **AMA** | 第11版 (2020) | 医学（美国） | 上标¹ | JAMA、美国医学期刊 |
| **APSA** | 2018 | 政治学（美国） | (Author Year) | 政治学期刊 |
| **MHRA** | 第3版 (2013) | 人文学科（现代语言研究）| 脚注¹ + 参考文献 | 欧洲人文学科 |
| **Nature** | | 自然科学 | 上标¹ (标点前) | Nature及旗下子刊 |
| **Springer Basic** | | 科学技术、社会科学 | (Author Year) | Springer出版的期刊 |
| **GB/T 7714** | 2015版 | 中国国家标准 | [序号] | 中文期刊（CSSCI、北大核心）|
| **ACS** | 第3版 (2006) | 化学 | 上标¹ 或 (1) | 化学期刊 |
| **Turabian** | 第9版 (2018) | ��文+社科通用（Chicago 简化版） | 脚注 或 (Author Year) | 美国大学论文常用 |
| **OSCOLA** | 第4版 (2012) | 法学（英国） | 脚注 | 法学期刊 |
| **Bluebook** | 第21版 (2020) | 法学（美国） | 脚注 | 美国法律评论 |
| **CSE/CBE** | 第8版 (2014) | 生物科学 | (Author Year) 或 [1] | 生物学期刊 |
| **AAA** | 2009 | 人类学 | (Author Year) | 人类学期刊 |
| **ASA** | 第7版 (2022) | 社会学（美国） | (Author Year) | 社会学期刊 |

---

## 传播学常用格式推荐 / Recommended for Communication Studies

| 场景 | 推荐格式 | 原因 |
|------|---------|------|
| **投稿英文 SSCI 传播学期刊** | APA 7 | ICA、NCA 旗下期刊几乎全部要求 APA |
| **投稿中文 CSSCI 期刊** | GB/T 7714 或 APA 7 | 视具体期刊要求而定 |
| **投稿 CS/HCI 类期刊** | APA 7 或 IEEE | CHI 用 APA，IEEE 期刊用 IEEE |
| **人文方向传播学** | Chicago Notes-Bib | 媒介文化、批判研究类期刊 |
| **健康传播投医学期刊** | Vancouver 或 AMA | 医学期刊标准 |
| **英国/澳洲大学课程论文** | Harvard | 英联邦高校常用 |
| **美国大学课程论文** | APA 7 或 Turabian | 视院系要求 |

---

## 各格式详细规��� / Detailed Formats

### 1. APA 7（默认 / Default）

**适用**: 社会科学，传播学首选

**文内引用 (In-text)**:
- 单作者: (Smith, 2023)
- 双作者: (Smith & Jones, 2023)
- 三人及以上: (Smith et al., 2023)  ← APA 7 变化：首次即用 et al.
- 直接引用: (Smith, 2023, p. 45)
- 多篇: (Jones, 2020; Smith, 2023; Wang et al., 2021) — 按字母排序，分号分隔

**参考文献列表 (Reference List)**:

期刊文章:
```
Author, A. A., & Author, B. B. (Year). Title of article. Title of Periodical, Volume(Issue), Page–Page. https://doi.org/xxxxx
```
示例:
```
Brandtzaeg, P. B., Skjuve, M., & Følstad, A. (2022). My AI friend: How users of a social chatbot understand their human–AI friendship. Human Communication Research, 48(3), 404–429. https://doi.org/10.1093/hcr/hqac008
```

书籍:
```
Author, A. A. (Year). Title of work: Capital letter also for subtitle. Publisher. https://doi.org/xxxxx
```

编著章节:
```
Author, A. A. (Year). Title of chapter. In E. E. Editor (Ed.), Title of book (pp. xx–xx). Publisher.
```

**中文 APA 7**:
```
彭兰（2023）。��能传播时代的信息生态 [Information ecology in the era of intelligent communication]。新闻与传播研究，30(5)，5–22。
```

---

### 2. Chicago Author-Date（第17版）

**适用**: 社会科学通用，政治学

**文内引用**:
- (Smith 2023)  ← 注意：作者和年份之间无逗号
- (Smith 2023, 45) — 含页码
- (Smith and Jones 2023)

**参考文献列表 (Reference List)**:
```
Author Last, First. Year. "Article Title." Journal Title Volume (Issue): Pages. https://doi.org/xxxxx.
```
示例:
```
Brandtzaeg, Petter B., Marita Skjuve, and Asbjørn Følstad. 2022. "My AI Friend: How Users of a Social Chatbot Understand Their Human–AI Friendship." Human Communication Research 48 (3): 404–29. https://doi.org/10.1093/hcr/hqac008.
```

---

### 3. Chicago Notes-Bibliography（第17版）

**适用**: 人文学科（历史、哲学、文化研究）

**文内引用**: 脚注（footnotes）
```
¹ Petter B. Brandtzaeg, Marita Skjuve, and Asbjørn Følstad, "My AI Friend: How Users of a Social Chatbot Understand Their Human–AI Friendship," Human Communication Research 48, no. 3 (2022): 410.
```

**参考文献 (Bibliography)**:
```
Brandtzaeg, Petter B., Marita Skjuve, and Asbjørn Følstad. "My AI Friend: How Users of a Social Chatbot Understand Their Human–AI Friendship." Human Communication Research 48, no. 3 (2022): 404–29.
```

---

### 4. MLA 9（第9版）

**适用**: 文学、语言学、文化研究

**文内引用**: (Author Page)
- (Smith 45)
- (Smith and Jones 112)

**参考文献 (Works Cited)**:
```
Author Last, First. "Article Title." Journal Title, vol. X, no. X, Year, pp. xx–xx. Database/URL.
```
示例:
```
Brandtzaeg, Petter B., et al. "My AI Friend: How Users of a Social Chatbot Understand Their Human–AI Friendship." Human Communication Research, vol. 48, no. 3, 2022, pp. 404–29.
```

---

### 5. Harvard (Cite Them Right, 12th Edition)

**适用**: 英联邦国家大学

**文内引用**: (Author, Year) — 与 APA 类似但有细微差别
- (Smith, 2023)
- (Smith and Jones, 2023) — 注意用 and 不是 &
- (Smith et al., 2023)

**参考文献 (Reference List)**:
```
Author Last, First Initial. (Year) 'Article title', Journal Title, Volume(Issue), pp. xx–xx. Available at: https://doi.org/xxxxx.
```
示例:
```
Brandtzaeg, P.B., Skjuve, M. and Følstad, A. (2022) 'My AI friend: How users of a social chatbot understand their human–AI friendship', Human Communication Research, 48(3), pp. 404–429. Available at: https://doi.org/10.1093/hcr/hqac008.
```

---

### 6. IEEE

**适用**: 工程、计算机科学

**文内引用**: [数字编号]，按出现顺序编号
- [1], [2], [3]
- [1], [3]–[5]

**参考文献 (References)**:
```
[1] A. A. Author and B. B. Author, "Title of article," Title of Journal, vol. X, no. X, pp. xx–xx, Month Year, doi: xxxxx.
```
示例:
```
[1] P. B. Brandtzaeg, M. Skjuve, and A. Følstad, "My AI friend: How users of a social chatbot understand their human–AI friendship," Human Commun. Res., vol. 48, no. 3, pp. 404–429, Jul. 2022, doi: 10.1093/hcr/hqac008.
```

---

### 7. Vancouver / ICMJE

**适用**: 医学、健康科学

**文内引用**: (数字编号)，按出现顺序
- (1), (2), (3)
- (1,3-5)

**参考文献 (References)**:
```
1. Author AA, Author BB. Title of article. Journal Abbreviation. Year;Volume(Issue):Pages. doi:xxxxx.
```
示例:
```
1. Brandtzaeg PB, Skjuve M, Følstad A. My AI friend: How users of a social chatbot understand their human-AI friendship. Hum Commun Res. 2022;48(3):404-429. doi:10.1093/hcr/hqac008.
```

---

### 8. AMA（第11版）

**适用**: 美国医学期刊

**文内引用**: 上标数字编号
- Smith found that...¹

**参考文献**:
```
1. Author AA, Author BB. Title of article. Journal Abbreviation. Year;Volume(Issue):Pages. doi:xxxxx
```
（格式与 Vancouver 接近，但上标引用）

---

### 9. GB/T 7714-2015（中国国家标准）

**适用**: 中国国内期刊

**文内引用**: [序号]
- [1], [2], [3]

**参考文献**:

期刊文章:
```
[1] 作者. 文章题名[J]. 期刊名, 出版年, 卷(期): 起页-止页.
```
书籍:
```
[2] 作者. 书名[M]. 出版地: 出版社, 出版年: 页码.
```
学位论文:
```
[3] 作者. 论文题目[D]. 城市: 学校名称, 年份.
```
网络文献:
```
[4] 作者. 文献题名[EB/OL]. (发布日期)[引用日期]. URL.
```

示例:
```
[1] 彭兰. 智能传播时代的信息生态[J]. 新闻与传播研究, 2023, 30(5): 5-22.
[2] BRANDTZAEG P B, SKJUVE M, FØLSTAD A. My AI friend: How users of a social chatbot understand their human-AI friendship[J]. Human Communication Research, 2022, 48(3): 404-429.
```

---

### 10. Turabian（第9版）

**适用**: 美国大学课程论文（Chicago 简化版）

支持两种风格：
- **Notes-Bibliography**（同 Chicago Notes-Bib）
- **Author-Date**（同 Chicago Author-Date）

格式规范与 Chicago 相同，但简化了部分规则。

---

### 11. ASA（第7版）

**适用**: 社会学（美国社会学协会）

**文内引用**: (Author Year)
- (Smith 2023)
- (Smith 2023:45) — 含页码，用冒号

**参考文献**:
```
Author Last, First. Year. "Article Title." Journal Title Volume(Issue):Pages. doi:xxxxx.
```

---

### 12. APSA

**适用**: 政治学（美国政治学协会）

**文内引用**: (Author Year)
- (Smith 2023)
- (Smith 2023, 45)

格式与 Chicago Author-Date 接近。

---

## 格式转换规则 / Conversion Rules

### 内部存储

所有文献在内部统一存储完整元数据：
- 作者（全名 + 缩写）
- 年份
- 标题
- 期刊/出版社
- 卷/期/页码
- DOI
- URL
- 语言（EN/CN）

### 转换时机

格式转换在 **Phase 6**（citation_formatter_agent）统一执行，之前所有阶段使用内部格式。

### 转换优先级

1. 用户在 Phase 0 指定的格式
2. 如未指定，根据目标期刊/学科自动推荐
3. 如仍未明确，默认 **APA 7**

### 中英文混合引文处理

| 格式 | 中英文混合规则 |
|------|-------------|
| APA 7 | 中英文混合排列，统一按作者姓氏字母/拼音排序；中文文献附英文翻译标题 |
| GB/T 7714 | 可选：中文在前英文在后各自排序，或混合排列 |
| Chicago | 同 APA，混合排列 |
| 其他 | 默认混合排列，按姓氏排序 |

---

## Phase 0 格式选择提示 / Selection Prompt

`intake_agent` 在 Phase 0 向用户询问引文格式时，使用以下提示：

```
请选择引文格式 / Please select citation style:

推荐 / Recommended:
  1. APA 7        — 传播学/社会科学（默认）
  2. GB/T 7714    — 中文期刊国标

其他选项 / Other options:
  3. Chicago (Author-Date)  — 社科通用
  4. Chicago (Notes-Bib)    — 人文学科
  5. MLA 9                  — 文学/语言学
  6. Harvard                — 英联邦大学
  7. IEEE                   — 工程/计算机
  8. Vancouver              — 医学/健康
  9. AMA                    — 美国医学
 10. Turabian               — 美国大学论文
 11. ASA                    — 社会学
 12. APSA                   — 政治学
 13. Other (specify)        — 其他（请说明）
```
