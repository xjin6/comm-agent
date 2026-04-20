# 中英双语引文处理指南 Bilingual Citation Guide

> 供 `citation_formatter_agent` 使用
> 处理中英文混合引文的格式规范

---

## APA 7 英文引文标准格式

### 期刊文章
```
Author, A. A., & Author, B. B. (Year). Title of article. Title of Periodical, Volume(Issue), Page–Page. https://doi.org/xxxxx
```

### 书籍
```
Author, A. A. (Year). Title of work: Capital letter also for subtitle. Publisher. https://doi.org/xxxxx
```

### 书籍章节
```
Author, A. A. (Year). Title of chapter. In E. E. Editor (Ed.), Title of book (pp. xx–xx). Publisher. https://doi.org/xxxxx
```

### 会议论文
```
Author, A. A. (Year, Month Day–Day). Title of paper [Conference presentation]. Name of Conference, Location. URL
```

---

## APA 7 中文引文格式

### 基本原则
1. 中文作者姓名使用**全名**（姓���前，名在后，无逗号分隔）
2. 中文文献标题使用**原文**，后附**英文翻译**（方括号内）
3. 参考文献列表中，中英文文献**混合排列**，按作者姓氏拼音/字母排序

### 中文期刊文章
```
作者全名（出版年）。文章标题 [Title in English]。期刊名称，卷（期），页码–页码。https://doi.org/xxxxx
```

**示例**:
```
彭兰（2023）。智能传播时代的信息生态 [Information ecology in the era of intelligent communication]。新闻与传播研究，30(5)，5–22。
```

### 中文书籍
```
作者全名（出版年）。书名 [Title in English]。出版社。
```

**示例**:
```
喻国明（2020）。未来传播：算法、智能与人 [Future communication: Algorithm, intelligence, and humans]。人民日报出版社。
```

### 中文书籍章节
```
作者全名（出版年）。章节标题 [Chapter title in English]。载 编者全名（编），书名 [Book title in English]（页码）。出版社。
```

### 中文学位论文
```
作者全名（出版年）。论文题目 [Title in English]（硕士/博士学位论文）。学校名称。
```

---

## GB/T 7714-2015 格式（中国国家标准）

> 部分中文期刊要求使用 GB/T 7714 而非 APA

### 期刊文章
```
[序号] 作者. 文章题名[J]. 期刊名, 出版年, 卷(期): 起页-止页.
```

### 书籍
```
[序号] 作者. 书名[M]. 出版地: 出版社, 出版年: 页码.
```

### 学位论文
```
[序号] 作者. 论文题目[D]. 学校所在地: 学校名称, 年份.
```

### 网络文献
```
[序号] 作者. 文献题名[EB/OL]. (发布日期)[引用日期]. URL.
```

---

## 中英文混合引文处理

### 文内引文

| 情况 | 格式 | 示例 |
|------|------|------|
| 英文文献在中文文本中 | 保留英文原文 | 研究表明 (McCombs & Shaw, 1972)... |
| 中文文献在中文文本中 | 中文格式 | 研��表明（彭兰，2023）... |
| 中文文献在英文文本中 | 拼音姓氏 + 年份 | Research shows (Peng, 2023)... |
| 两位中文作者 | 全名列出 | （彭兰、喻国明，2023） |
| 三位及以上中文作者 | 第一作者 + 等 | （彭兰等，2023） |

### 参考文献列表排序

1. **APA 7 标准**: 中英文文献混合排列，统一按作者姓氏字母/拼音排序
2. **部分中文期刊惯例**: 中文文献在前，英文文献在后，各自按作者排序
3. **默认**: 遵循用户指定格式；未指定时使用 APA 7 混合排列

### 特殊情况处理

| 情况 | 处理方式 |
|------|---------|
| 同一作者有中英文发表 | 按出版年排序，中文文献注明中文原名 |
| 中文作者的英文论文 | 使用英文论文中的作者名形式 |
| 翻译作品 | 原作者名（出版年/翻译年），注明译者 |
| 合作者中英混合 | 按论文原始作者排序不变 |

---

## 引文格式切换

### 支持的格式

| 格式 | 适用场景 | 特征 |
|------|---------|------|
| APA 7（默认） | 社会科学类期刊 | (Author, Year) |
| GB/T 7714 | 中国国内期刊 | [序号] 作者. 题名[J]. |
| Chicago (Author-Date) | 人文社科通用 | (Author Year) |
| MLA 9 | 人文学科 | (Author Page) |
| IEEE | 工程/技术类 | [1] |
| Vancouver | 医学/健康类 | (1) |

### 格式转换原则

1. 内部存储使用完整元数据（作者、年份、标题、期刊、卷期页码、DOI）
2. 最终输出时按用户指定格式渲染
3. 如用户未指定，默认 APA 7
4. 格式转换在 Phase 6 (citation_formatter_agent) 统一执行

---

## 常见引文错误检查

| 错误类型 | 检查方法 |
|---------|---------|
| 孤立引文（文内有、列表无） | 交叉比对 |
| 幽灵引文（列表有、文内无） | 交叉比对 |
| 年份不一致 | 文内 vs 列表 |
| 作者名拼写不一致 | 全文检索 |
| DOI 缺失 | 批量验证 |
| DOI 格式错误 | 正则匹配 `https://doi.org/` |
| 中文作者名格式 | 确认使用全名 |
| 页码格式 | en-dash (–) not hyphen (-) |
| 斜体使用 | 期刊名、书名斜体 |
| 标点符号 | 中文用中文标点，英文用英文标点 |
