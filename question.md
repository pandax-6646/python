
# Python 练习题库（前端转 AI 应用方向）

> 共 **58 道题 + 5 个综合项目**，按 5 个阶段组织。每阶段分「基础」「进阶」「挑战」三档。
>
> 用法建议：基础题快速过，卡住超过 15 分钟就看提示；进阶题必须独立写出来；挑战题可以查资料，但要用自己的话解释实现思路。提示默认收起，在 Markdown 预览里点击「提示」展开。
>
> 约定：所有题目默认不引入第三方库（除非题目明确说明）。标准库优先。

---

## 阶段 1：语法核心（14 题）

### 基础

**1.1 词频统计**给定 `"the quick brown fox jumps over the lazy dog the fox"`，统计每个词出现次数，按次数降序返回 `list[tuple[str, int]]`。

> 验收：`[('the', 3), ('fox', 2), ...]`

<details>
<summary>提示</summary>

`str.split()` + `dict.get(k, 0)` + `sorted(d.items(), key=lambda x: -x[1])`

</details>

<details>
<summary>答案</summary>

```python
text = "the quick brown fox jumps over the lazy dog the fox"
obj = {}
for strItem in text.split(" "):
    if obj.get(strItem):
        obj[strItem] += 1
    else:
        obj[strItem] = 1

new_obj = sorted(obj.items(), key=lambda x: x[1], reverse=True)



# 优化版本
text = "the quick brown fox jumps over the lazy dog the fox"
counts = {}

for word in text.split():
    counts[word] = counts.get(word, 0) + 1

new_counts = sorted(counts.items(), key=lambda x: x[1], reverse=True)



# 进阶写法
from collections import Counter

text = "the quick brown fox jumps over the lazy dog the fox"
result = Counter(text.split()).most_common()
print(result)
```

</details>

**1.2 保序去重**写 `unique(seq)`，去重且保持原顺序。

> 验收：`unique([3,1,3,2,1]) == [3,1,2]`

<details>
<summary>提示</summary>

`list(dict.fromkeys(seq))`，想想为什么比 `set` 好。

</details>

<details>
<summary>答案</summary>

```python
seq = [3, 1, 2, 1, 3, 2]

def unique(seq):
    result = []
    seen = set()
    for item in seq:
        if item not in seen:
            seen.add(item)
            result.append(item)

    return result


# 进阶写法
seq = [3, 1, 2, 1, 3, 2]
unique = list(dict.fromkeys(seq))
```

</details>

**1.3 嵌套 JSON 提取**

```python
data = {"name": "贵州茅台", "financials": [
    {"year": 2022, "roe": 30.3},
    {"year": 2023, "roe": 34.2},
    {"year": 2024, "roe": 36.0}
]}
```

写 `extract_roe(data) -> list[float]` 和 `average_roe(data) -> float`。

<details>
<summary>提示</summary>

列表推导式 `[x["roe"] for x in data["financials"]]`

</details>

**1.4 安全除法**

|                                 |                                       |
| ------------------------------- | ------------------------------------- |
| 写 \`safe_divide(a, b) -> float | None`，除零返回 `None\`，不抛异常。 |

**1.5 格式化输出**把 `0.1966` 格式化成 `"19.66%"`，把 `1234567` 格式化成 `"1,234,567"`。

<details>
<summary>提示</summary>

f-string 的 `:.2%` 和 `:,` 格式符。

</details>

**1.6 字符串清洗**给定 `"  招商银行 600036  SH  \n"`，提取出 `("招商银行", "600036", "SH")`，去掉所有空白。

<details>
<summary>提示</summary>

`strip()` + `split()`，一行搞定。

</details>

### 进阶

**1.7 股票代码规范化**写 `normalize_code(code: str) -> str`，支持三种输入：

- `"600036"` → `"sh600036"`
- `"600036.SH"` → `"sh600036"`
- `"000001.SZ"` → `"sz000001"`

<details>
<summary>提示</summary>

判断后缀，用 `startswith` 或 `in` 判断首位数字。

</details>

**1.8 列表推导式变换**给定 `prices = [36.5, 35.2, 38.1, 34.9]`，用**一行**列表推导式完成：

1. 所有价格打 9 折
2. 只保留高于 35 的价格
3. 生成 `["¥36.50", "¥35.20", ...]`

**1.9 字典合并与计数**给定两个持仓字典 `{"600036": 5900, "000568": 200}` 和 `{"600036": 100, "300750": 500}`，合并数量（同代码相加）。

<details>
<summary>提示</summary>

遍历 + `dict.get(k, 0)`，或看一眼 `collections.Counter`。

</details>

**1.10 集合运算**
持仓 A = `{"600036", "000568", "300750"}`，持仓 B = `{"600036", "000858"}`。
分别求：交集、并集、A 有 B 没有、对称差集。

|  |  |
| - | - |

<details>
<summary>提示</summary>

`&` `|` `-` `^`

</details>

**1.11 切片操作**给定 `s = "2024-03-15"`，用切片提取年、月、日字符串，再转成整数。

<details>
<summary>提示</summary>

`s[:4]`、`s[5:7]`、`s[8:]`

</details>

**1.12 递归遍历嵌套结构**
写 `flatten(data)`，把任意嵌套的 `dict`/`list` 拍平成 `{"a.b.c": value}`。

```python
flatten({"a": {"b": [{"c": 1}, {"c": 2}]}})
# {"a.b.0.c": 1, "a.b.1.c": 2}
```

<details>
<summary>提示</summary>

`isinstance(x, dict)` 判断后递归。AI 项目里处理模型返回的嵌套 JSON 常用。

</details>

### 挑战

**1.13 股票筛选器**给定股票列表（每只是 dict，含 `code`、`pe`、`pb`、`dividend_yield`、行业），写函数 `screen(stocks, min_yield=3.0, max_pe=20, industries=None)` 返回符合条件的股票，按股息率降序。

> 要求：支持 `industries` 为 None 时不过滤；用 lambda 或列表推导式实现。

**1.14 CSV 数据清洗**给定一段 CSV 文本（字符串），列包括 `date,code,price,volume`，其中部分行 price 为空或非法。写函数返回清洗后的 list of dict，跳过非法行并记录被跳过的行数。

<details>
<summary>提示</summary>

`csv.DictReader(io.StringIO(text))`，`float()` 用 try/except 包住。

</details>

---

## 阶段 2：Pythonic 特性（12 题）

### 基础

**2.1 大文件逐行统计**
用生成器写 `count_errors(path)`，统计 1GB 日志文件中含 `"ERROR"` 的行数，**不能一次性读入内存**。

**2.2 耗时装饰器**
实现 `timer` 装饰器，打印函数名和耗时，支持装饰任意参数的函数。

```python
@timer
def fetch(code: str, retries: int = 3): ...
```

**2.3 dataclass 定义股票**
用 `@dataclass` 定义 `Stock`：`code: str`、`name: str`、`pe: float`、`dividend_yield: float`；写 `sort_by_yield(stocks: list[Stock]) -> list[Stock]`。

**2.4 上下文管理器读文件**
不用 `with`，手写 try/finally 关闭文件；再用 `contextlib.contextmanager` 自己实现一个 `my_open` 上下文管理器。

### 进阶

**2.5 带参数的装饰器**
实现 `retry(times: int, delay: float)` 装饰器，函数失败时自动重试。

```python
@retry(times=3, delay=0.5)
def call_api(): ...
```

<details>
<summary>提示</summary>

三层嵌套函数。这是 AI 应用调用不稳定模型 API 的必备模式。

</details>

**2.6 生成器管道**
写三个生成器：`read_lines(path)` → `filter_errors(lines)` → `parse_json(lines)`，用管道方式串联，处理大体积日志文件。

**2.7 类型注解完整覆盖**
给 1.13 的 `screen` 函数补全类型注解，包括泛型 `list[dict]` → `list[Stock]`。可选安装 `mypy` 做静态检查。

**2.8 lru_cache 缓存**写一个递归的斐波那契函数，用 `functools.lru_cache` 加速；对比加装饰器前后的耗时。

> 理解缓存对重复 API 调用的价值。

**2.9 枚举类**
用 `enum.Enum` 定义 `Market`（SH / SZ / BJ），写函数根据股票代码前缀返回对应市场。

### 挑战

**2.10 描述符实现字段校验**用描述符（descriptor）实现一个 `PositiveFloat` 字段，赋值负数时抛 `ValueError`。用在 `Stock.pe` 上。

> 这是理解 Pydantic 底层原理的钥匙。

**2.11 装饰器注册路由**
仿写极简版 FastAPI 路由注册：

```python
routes = {}
def get(path):
    def deco(func):
        routes[path] = func
        return func
    return deco

@get("/stocks")
def list_stocks(): ...
```

打印 `routes` 验证。

> 做完这题，FastAPI 的 `@app.get` 对你就是透明的。

**2.12 异步生成器**写 `async def stream_tokens(text)`，按字符 yield，每字符间 `await asyncio.sleep(0.05)`。用 `async for` 消费它。

> 这是流式大模型输出的核心模型。

---

## 阶段 3：数据处理与 API（12 题）

### 基础

**3.1 pandas 计算股息率**

```python
df = pd.DataFrame({
    "date": ["2024-01", "2024-02", "2024-03"],
    "price": [36.5, 35.2, 38.1],
    "dividend_per_share": [1.97, 1.97, 1.97]
})
```

新增 `yield_rate` 列 = `dividend / price * 100`，按股息率降序。

**3.2 调用公开 API 并容错**
用 `httpx` 请求 `https://api.github.com/repos/torvalds/linux`，提取 `stargazers_count`。要求 5 秒超时、捕获网络异常与 HTTP 错误、失败返回 `None`。

**3.3 JSON 序列化 datetime**
构造含 `datetime` 的 dict，`json.dumps` 会报错。用 `default=str` 解决，并解释为什么模型 API 调用常遇到这个问题。

**3.4 DataFrame 筛选**
给定上面的 `df`，筛选出 `price > 36` 且日期是 `"2024-01"` 的行。

### 进阶

**3.5 分组聚合**给定股票 DataFrame（列：`industry`、`code`、`market_cap`），按行业分组，统计每组数量和市值总和，按总市值降序。

<details>
<summary>提示</summary>

`groupby("industry").agg(...)`

</details>

**3.6 缺失值处理**
给定含 `None` 和 `NaN` 的 DataFrame，分别用「前向填充」「均值填充」「删除」三种策略处理，比较结果。

**3.7 CSV 读写**
把 1.14 清洗后的数据写入 CSV，再用 pandas 读回来，验证数据一致。

**3.8 请求限流**写 `fetch_all(urls, max_concurrent=3)`，用信号量限制并发数，避免被 API 限流。同步版用 `threading.Semaphore`。

<details>
<summary>提示</summary>

AI API 都有 QPS 限制，这是刚需。

</details>

**3.9 时间序列重采样**给定日线价格 DataFrame（date 为 DatetimeIndex），重采样成月线，取每月最后一天收盘价。

<details>
<summary>提示</summary>

`df.resample("ME").last()`

</details>

### 挑战

**3.10 财报指标批量提取**给定一段真实财报文本（自己找一段贴进来），用正则提取：营业收入、净利润、ROE、每股收益。返回 dict。

<details>
<summary>提示</summary>

`re.search(r"营业收入[：:]\s*([\d.]+)\s*亿", text)`

</details>

**3.11 多数据源合并**
从两个 API（或本地 JSON 文件）分别获取「基础信息」和「财务数据」，按股票代码合并成一张完整表，处理某个源缺失的情况。

**3.12 数据质量报告**写一个函数，输入 DataFrame，输出一份质量报告：行数、各列缺失率、数值列的均值/中位数/极值、重复行数。

> 这是 RAG 项目里评估知识库数据质量的基础。

---

## 阶段 4：异步与 Web 工程（12 题）

### 基础

**4.1 并发请求**
准备 3 个公开 API 地址，用 `asyncio.gather` 并发请求，打印各自耗时和总耗时，与串行版对比。

**4.2 FastAPI 参数校验**
实现 `/ask` 接口，`question` 长度限 1-200，空串返回 422。用 `Field(min_length=1, max_length=200)`。

**4.3 流式响应**
用 `StreamingResponse` 实现接口，每 0.1 秒返回一段文字，模拟 token 流式输出。

**4.4 异步超时控制**
用 `asyncio.wait_for` 给 API 调用加 3 秒超时，超时返回友好提示。

### 进阶

**4.5 异步重试**
结合 2.5 的思路，实现 `async def fetch_with_retry(url, times=3)`，失败时指数退避（1s, 2s, 4s）。

**4.6 Pydantic 嵌套模型**
定义 `Financials`（roe、revenue）、`Stock`（code、name、financials: Financials），写接口接收 Stock 并返回校验后的数据。

**4.7 依赖注入**写 `get_current_user` 依赖函数，从 Header 读取 token，在两个接口中复用它。

> 这是 FastAPI 最核心的设计，理解它才能看懂 LangChain 服务的代码。

**4.8 中间件**
写一个中间件，记录每个请求的处理耗时和路径，打印到日志。

**4.9 后台任务**
实现 `/analyze` 接口，接收股票代码，用 `BackgroundTasks` 异步执行耗时分析，立即返回 `"任务已提交"`。

### 挑战

**4.10 WebSocket 实时对话**实现 WebSocket 端点 `/ws/chat`，接收消息后逐字返回，前端用 `ws` 连接并展示。

> 这是 AI 对话产品的标准通信方式。

**4.11 接口限流**
用中间件实现简单限流：同一 IP 每分钟最多 10 次请求，超限返回 429。

**4.12 完整 CRUD**用内存 dict 做存储，实现股票的增删改查四个接口（GET/POST/PUT/DELETE），配 Pydantic 模型和错误处理。

> 做完这题，你已经有了一个可部署的后端服务。

---

## 阶段 5：AI 应用衔接（8 题）

### 基础

**5.1 第一个模型调用**
用 `httpx` 调一个 OpenAI 兼容接口（如 DeepSeek），发一条消息，打印返回内容。API Key 从环境变量读，处理超时和限流错误。

**5.2 多轮对话上下文**实现 `ChatSession` 类，维护 `messages` 列表，提供 `ask(question) -> str`。

> 本质是理解「上下文窗口」如何被代码管理。

**5.3 Prompt 模板**写 `build_prompt(question: str, context: str) -> str`，用模板字符串拼接，要求:

- 明确角色设定
- 要求模型基于 context 回答，无依据时回答"不知道"
- 输出格式约束

### 进阶

**5.4 结构化输出解析**
让模型返回 JSON 格式（`"输出格式为 JSON，字段包括 ..."`），用 `json.loads` 解析并处理模型偶尔输出多余文字的情况（提取 `json ... ` 块）。

**5.5 token 计数与成本估算**用 `tiktoken` 统计 prompt 的 token 数，按模型单价估算一次调用的成本。

> AI 应用上线必算的账。

**5.6 流式生成**
把 4.3 的流式接口接上真实模型 API，前端逐字展示模型回复。

**5.7 检索质量评估**给定 5 个查询和对应的标准答案文本块，实现简单检索（关键词匹配），计算 Top-1 准确率。

> 这是 RAG 项目的评估闭环，没有它你不知道优化有没有效果。

### 挑战

**5.8 财报 RAG 端到端**把前面所有能力串起来：

1. 读取财报文本 → 切块（500 字，重叠 50 字）
2. 关键词检索最相关块
3. 拼进 Prompt
4. 调用模型生成摘要
5. 输出答案 + 引用的原文片段

> 这是你简历上的第一个完整 AI 应用项目。

---

## 综合项目（5 个）

这些不是练习题，是可以放进简历、切实体会“从需求到上线”的小项目。按难度递增：

### 项目 A：股息率监控脚本（1-2 天）

定时抓取几只持仓股的 Dividend Yield，超过阈值时输出到控制台/发邮件。

> 用到：阶段 1 + 3。技术点：CSV 读写、httpx、异常容错。

### 项目 B：财报问答 CLI（3-5 天）

命令行工具，输入问题和财报文件路径，输出基于财报的回答。

> 用到：阶段 2 + 3 + 5。技术点：文本切块、检索、Prompt 构造、模型调用。

### 项目 C：AI 股票分析助手 Web 版（1 周）

把项目 B 包装成 FastAPI 服务，前端用你熟悉的 React/Vue 做一个聊天界面。

> 用到：阶段 4 + 5。技术点：流式输出、WebSocket、前后联调。**这个项目最能体现“前端 + AI”的复合优势。**

### 项目 D：多 Agent 财报研究团队（1-2 周）

设计三个 Agent：一个负责提取财务数据、一个负责估值分析、一个负责生成结论。用 LangGraph 或手写状态机编排。

> 用到：全部阶段。技术点：Agent 编排、工具调用、状态管理。

### 项目 E：个人 AI 投研工作台（持续迭代）

把 A-D 整合：数据抓取 → 存储 → 检索 → 分析 → 报告生成 → 可视化。

> 这是你**自己会真实使用**的工具，也是面试时最有说服力的作品。

---

## 使用建议

1. **不要按顺序死磕**。阶段 1 的题做完 1.1-1.6 就可以往前走，遇到卡点再回头补。
2. **每道题先自己写，卡 15 分钟再看提示**。看提示后仍写不出，就把题目标记为「回头做」，三天后再来。
3. **挑战题允许查资料**，但写完后要能不看代码讲清楚思路——这才是面试考察的东西。
4. **综合项目优先级高于练习题**。时间有限时，宁可少做 20 道练习题，也要把项目 A 和 B 做出来。

> 记住：题目是手段，不是目的。目标是让你能独立完成阶段 5 那道「财报 RAG 端到端」——那道题做出来，整个路线就通了。
