# Python 练习题库（前端转 AI 应用方向）

> 共 **58 道题 + 5 个综合项目**，按 5 个阶段组织。每阶段分「基础」「进阶」「挑战」三档。
>
> 用法建议：基础题快速过，卡住超过 15 分钟就看提示；进阶题必须独立写出来；挑战题可以查资料，但要用自己的话解释实现思路。提示和答案默认收起，在 Markdown 预览里点击「提示」或「答案」展开。答案块留给自己记录代码。
>
> 约定：所有题目默认不引入第三方库（除非题目明确说明）。标准库优先。

---

## 阶段 1：语法核心（14 题）

### 基础

**1.1 词频统计**

题意：给你一句英文，按空格拆成单词，统计每个单词出现了几次，再按出现次数从多到少排好。

任务：给定 `"the quick brown fox jumps over the lazy dog the fox"`，统计每个词出现次数，按次数降序返回 `list[tuple[str, int]]`。列表里每一项是 `(单词, 次数)`。次数相同的单词，相对顺序题目没有强制要求。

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

**1.2 保序去重**

题意：列表里有重复值。你要去掉重复，但第一次出现的先后顺序必须保持不变。例如 `3` 最先出现，去重后它仍然排在最前面。

任务：写函数 `unique(seq)`，接收一个序列，返回去重后的新列表。不要直接用 `set` 当最终结果，因为 `set` 不保证顺序。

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
# set()虽然也可以去重，但是会打乱原顺序
seq = [3, 1, 2, 1, 3, 2]
unique = list(dict.fromkeys(seq))
```

</details>

**1.3 嵌套 JSON 提取**

题意：接口或文件里常见这种嵌套数据：外层是一只股票，里面 `financials` 是按年份排列的财务记录。你要先把每年的 ROE 抽出来，再算平均值。ROE 是净资产收益率，这里已经是数字，不用再换算。

```python
data = {"name": "贵州茅台", "financials": [
    {"year": 2022, "roe": 30.3},
    {"year": 2023, "roe": 34.2},
    {"year": 2024, "roe": 36.0}
]}
```

任务：

- 写 `extract_roe(data) -> list[float]`，按原顺序返回每年的 `roe`，上面这份数据应得到 `[30.3, 34.2, 36.0]`
- 写 `average_roe(data) -> float`，返回这些 ROE 的算术平均值

<details>
<summary>提示</summary>

列表推导式 `[x["roe"] for x in data["financials"]]`

</details>

<details>
<summary>答案</summary>

```python

```

</details>

**1.4 安全除法**

题意：普通除法遇到除数为 `0` 会直接报错。业务里经常希望「算不了就返回空」，而不是让程序中断。

任务：写 `safe_divide(a, b) -> float | None`。

- `b` 不是 `0` 时，返回 `a / b`
- `b` 是 `0` 时，返回 `None`
- 不要抛出异常

例如：`safe_divide(10, 2) == 5.0`，`safe_divide(10, 0) is None`。

<details>
<summary>答案</summary>

```python

```

</details>

**1.5 格式化输出**

题意：页面上展示数字时，经常要把小数变成百分比，或给大数字加上千分位逗号。这题只练字符串格式化，不涉及计算业务逻辑。

任务：

- 把 `0.1966` 格式化成 `"19.66%"`。这里的 `0.1966` 表示比例，也就是 19.66%
- 把 `1234567` 格式化成 `"1,234,567"`

<details>
<summary>提示</summary>

f-string 的 `:.2%` 和 `:,` 格式符。

</details>

<details>
<summary>答案</summary>

```python

```

</details>

**1.6 字符串清洗**

题意：原始字符串前后有空格，中间也有多余空白，末尾还有换行。你要把它整理成三个干净字段：股票名称、股票代码、市场。

任务：给定 `"  招商银行 600036  SH  \n"`，提取出 `("招商银行", "600036", "SH")`。返回值是包含 3 个字符串的元组，每个字段都不能带多余空白。

<details>
<summary>提示</summary>

`strip()` + `split()`，一行搞定。

</details>

<details>
<summary>答案</summary>

```python

```

</details>

### 进阶

**1.7 股票代码规范化**

题意：不同系统里的股票代码写法不统一。有的只给 6 位数字，有的写成 `600036.SH`。后续查询通常要求统一成「小写市场前缀 + 6 位代码」，例如 `sh600036`。

任务：写 `normalize_code(code: str) -> str`，支持下面三种输入：

- `"600036"` → `"sh600036"`
- `"600036.SH"` → `"sh600036"`
- `"000001.SZ"` → `"sz000001"`

规则可以按常见约定理解：`6` 开头是上海 `sh`，`0` 或 `3` 开头是深圳 `sz`。如果输入里已经带了 `.SH` / `.SZ`，以这个后缀为准，并转成小写前缀。

<details>
<summary>提示</summary>

判断后缀，用 `startswith` 或 `in` 判断首位数字。

</details>

<details>
<summary>答案</summary>

```python

```

</details>

**1.8 列表推导式变换**

题意：同一组价格，要分别做出三种结果。每一种都要求用**一行**列表推导式完成，不要写成普通 `for` 循环。

给定 `prices = [36.5, 35.2, 38.1, 34.9]`，分别得到：

1. 所有价格打 9 折，也就是每个价格乘以 `0.9`
2. 只保留高于 `35` 的价格
3. 生成带人民币符号、保留两位小数的字符串列表，例如 `["¥36.50", "¥35.20", ...]`

这是 3 个独立结果，不是把三步串成一个表达式。

<details>
<summary>答案</summary>

```python

```

</details>

**1.9 字典合并与计数**

题意：两份持仓都用「股票代码 → 持股数量」表示。同一只股票可能两边都有，合并时数量要相加；只出现在一边的股票也要保留。

任务：给定

- `{"600036": 5900, "000568": 200}`
- `{"600036": 100, "300750": 500}`

合并后应得到类似 `{"600036": 6000, "000568": 200, "300750": 500}` 的字典。键的顺序题目没有强制要求。

<details>
<summary>提示</summary>

遍历 + `dict.get(k, 0)`，或看一眼 `collections.Counter`。

</details>

<details>
<summary>答案</summary>

```python

```

</details>

**1.10 集合运算**

题意：两份持仓只关心「有哪些股票」，不关心数量。用集合可以快速回答：两边都有哪些、合在一起有哪些、只在 A 里有哪些、只在其中一边有哪些。

持仓 A = `{"600036", "000568", "300750"}`，持仓 B = `{"600036", "000858"}`。

分别求并打印：

- 交集：A 和 B 都有的股票
- 并集：A 或 B 里出现过的全部股票
- 差集：A 有、B 没有的股票
- 对称差集：只在 A 或只在 B 出现、两边不同时拥有的股票

<details>
<summary>提示</summary>

`&` `|` `-` `^`

</details>

<details>
<summary>答案</summary>

```python

```

</details>

**1.11 切片操作**

题意：日期字符串 `"2024-03-15"` 的位置是固定的：前 4 位是年，中间 2 位是月，最后 2 位是日。这题练的是按下标切片，再把字符串转成整数。

任务：给定 `s = "2024-03-15"`，用切片分别取出年、月、日的字符串，再转成整数。最终应得到 `2024`、`3`、`15`。注意月份 `"03"` 转成整数后是 `3`，不是字符串 `"03"`。

<details>
<summary>提示</summary>

`s[:4]`、`s[5:7]`、`s[8:]`

</details>

<details>
<summary>答案</summary>

```python

```

</details>

**1.12 递归遍历嵌套结构**

题意：模型或接口返回的 JSON 经常一层套一层。为了方便按路径取值，可以把它拍平成「路径 → 值」的字典。路径用点号连接；如果中间经过列表，就把列表下标也写进路径。

任务：写 `flatten(data)`，把任意嵌套的 `dict` / `list` 拍平成 `{"a.b.c": value}`。只有最里层的普通值需要保留，中间的字典和列表本身不用作为结果值。

```python
flatten({"a": {"b": [{"c": 1}, {"c": 2}]}})
# {"a.b.0.c": 1, "a.b.1.c": 2}
```

上面例子里，`b` 对应一个列表，所以路径里会出现 `0` 和 `1`。

<details>
<summary>提示</summary>

`isinstance(x, dict)` 判断后递归。AI 项目里处理模型返回的嵌套 JSON 常用。

</details>

<details>
<summary>答案</summary>

```python

```

</details>

### 挑战

**1.13 股票筛选器**

题意：给你一批股票，每只股票是一个字典，至少包含 `code`、`pe`、`pb`、`dividend_yield`、行业。你要按条件筛出合格股票，再按股息率从高到低排序。

任务：写函数 `screen(stocks, min_yield=3.0, max_pe=20, industries=None)`，返回符合条件的股票列表。

筛选规则：

- 股息率 `dividend_yield` 必须大于等于 `min_yield`
- 市盈率 `pe` 必须小于等于 `max_pe`
- 如果 `industries` 是 `None`，不按行业过滤
- 如果 `industries` 是列表，只保留行业在这个列表里的股票

> 要求：支持 `industries` 为 None 时不过滤；用 lambda 或列表推导式实现。

<details>
<summary>答案</summary>

```python

```

</details>

**1.14 CSV 数据清洗**

题意：CSV 文本里有的行价格是空的，有的价格根本不是数字。你要读出合法行，丢掉非法行，并记下丢掉了多少行。这里的输入是一整段字符串，不是磁盘上的文件。

任务：给定一段 CSV 文本，列包括 `date,code,price,volume`。写函数返回清洗后的 `list[dict]`，同时记录被跳过的行数。建议返回 `(清洗后的数据, 跳过行数)`，方便后面验收。

合法行的 `price` 必须能转成数字。空字符串、`None` 语义的空值、或 `abc` 这类内容都算非法，应跳过。

<details>
<summary>提示</summary>

`csv.DictReader(io.StringIO(text))`，`float()` 用 try/except 包住。

</details>

<details>
<summary>答案</summary>

```python

```

</details>

---

## 阶段 2：Pythonic 特性（12 题）

### 基础

**2.1 大文件逐行统计**

题意：日志文件可能有 1GB。如果一次性 `read()` 进内存，程序可能直接撑爆。正确做法是一行一行读，读一行处理一行。

任务：用生成器写 `count_errors(path)`，打开日志文件，统计包含 `"ERROR"` 的行数并返回这个整数。处理过程中不能把整个文件一次性读入内存。可以先自己准备一个小日志文件来验证。

<details>
<summary>答案</summary>

```python

```

</details>

**2.2 耗时装饰器**

题意：很多函数都想知道「跑了多久」。与其在每个函数里手写计时，不如做一个装饰器：套在函数外面，调用时自动打印函数名和耗时。

任务：实现 `timer` 装饰器，打印函数名和耗时，并且能装饰带任意参数的函数。下面这种写法应该能正常工作：

```python
@timer
def fetch(code: str, retries: int = 3): ...
```

调用 `fetch("600036")` 或 `fetch("600036", retries=5)` 时，原函数的参数都要原样传进去，返回值也要原样交回给调用方。

<details>
<summary>答案</summary>

```python

```

</details>

**2.3 dataclass 定义股票**

题意：股票信息不想一直用普通字典传来传去时，可以用 `dataclass` 定义一个明确的数据结构。字段名和类型写清楚后，后面排序、传参都会更直观。

任务：

- 用 `@dataclass` 定义 `Stock`，字段为 `code: str`、`name: str`、`pe: float`、`dividend_yield: float`
- 写 `sort_by_yield(stocks: list[Stock]) -> list[Stock]`，返回按 `dividend_yield` 从高到低排好的新列表

可以自己构造 3 只股票做验证。

<details>
<summary>答案</summary>

```python

```

</details>

**2.4 上下文管理器读文件**

题意：打开文件后必须关闭。`with open(...)` 能自动关闭，是因为它背后有上下文管理器。这题要求你先手写关闭逻辑，再自己做一个简化版的 `open`。

任务分两步：

1. 不用 `with`，用 `try/finally` 打开并读取一个文本文件，确保无论中间是否出错都会关闭文件
2. 用 `contextlib.contextmanager` 实现 `my_open(path)`，让它可以这样用：`with my_open("test.txt") as f:`，离开 `with` 代码块后文件被关闭

<details>
<summary>答案</summary>

```python

```

</details>

### 进阶

**2.5 带参数的装饰器**

题意：调用外部接口时，失败一次很常见。你希望函数失败后自动再试几次，并且每次重试前先等一会儿。因为「重试几次、等多久」是可配置的，所以装饰器本身还要再接收参数。

任务：实现 `retry(times: int, delay: float)`。被装饰的函数一旦抛出异常，就等待 `delay` 秒后再试。总共最多执行 `times` 次；如果最后一次仍然失败，把最后一次异常继续抛出去。

```python
@retry(times=3, delay=0.5)
def call_api(): ...
```

可以先写一个前两次故意失败、第三次成功的函数来验证。

<details>
<summary>提示</summary>

三层嵌套函数。这是 AI 应用调用不稳定模型 API 的必备模式。

</details>

<details>
<summary>答案</summary>

```python

```

</details>

**2.6 生成器管道**

题意：处理大日志时，不必先得到完整列表再交给下一步。可以做成管道：上一步每产出一行，下一步立刻处理这一行。这样内存占用更稳。

任务：写三个生成器，并按管道方式串联起来处理日志文件：

1. `read_lines(path)`：逐行读出文件内容
2. `filter_errors(lines)`：只留下包含错误信息的行
3. `parse_json(lines)`：把每一行解析成 JSON 对象

调用关系类似：`parse_json(filter_errors(read_lines(path)))`。可以先准备几行「普通日志 + JSON 错误日志」做验证。某一行不是合法 JSON 时，你可以选择跳过并打印提示。

<details>
<summary>答案</summary>

```python

```

</details>

**2.7 类型注解完整覆盖**

题意：1.13 的 `screen` 如果参数和返回值都没有类型，别人很难知道该传什么。这题不改业务逻辑，只把类型补全，让编辑器和静态检查能看懂。

任务：给 1.13 的 `screen` 函数补全类型注解。输入从「元素是 dict 的列表」进一步明确到股票结构，返回值也写成明确的列表类型。股票结构可以复用 2.3 的 `Stock`，也可以自己定义。可选安装 `mypy`，对这个函数做一次静态检查。

<details>
<summary>答案</summary>

```python

```

</details>

**2.8 lru_cache 缓存**

题意：递归算斐波那契时，同一个子问题会被反复计算，数字一大就非常慢。`lru_cache` 会把已经算过的结果存起来，下次直接取，用来体会「缓存」到底省了什么。

任务：写一个递归的斐波那契函数，再用 `functools.lru_cache` 装饰它。分别计算同一个较大的 `n`，打印加缓存前后的耗时并对比。`n` 可以先取 30 到 35，太小可能看不出差别。

> 理解缓存对重复 API 调用的价值。

<details>
<summary>答案</summary>

```python

```

</details>

**2.9 枚举类**

题意：市场名称如果到处写 `"SH"`、`"SZ"` 这种字符串，很容易拼错。`Enum` 用来把这些固定选项收成一组有名字的常量。

任务：

- 用 `enum.Enum` 定义 `Market`，成员包括 `SH`、`SZ`、`BJ`
- 写函数，根据股票代码前缀返回对应市场

可以按常见规则判断：`6` 开头为上海，`0` 或 `3` 开头为深圳，`8` 或 `4` 开头为北京。返回值用 `Market` 成员，不要直接返回裸字符串。

<details>
<summary>答案</summary>

```python

```

</details>

### 挑战

**2.10 描述符实现字段校验**

题意：普通属性赋值时，Python 不会自动检查「这个值合不合法」。描述符可以在赋值时插入校验逻辑。Pydantic 一类库底层也有类似思想：字段被赋值时先检查，不合法就报错。

任务：用描述符实现 `PositiveFloat`。当有人给这个字段赋负数时，抛出 `ValueError`；合法数字则正常保存。然后把它用在 `Stock.pe` 上，验证 `stock.pe = -1` 会报错，`stock.pe = 12.5` 能成功。

> 这是理解 Pydantic 底层原理的钥匙。

<details>
<summary>答案</summary>

```python

```

</details>

**2.11 装饰器注册路由**

题意：FastAPI 里写 `@app.get("/stocks")`，并不是函数自己去启动服务，而是装饰器先把「路径 → 函数」登记下来。这题就是手写这个登记过程。

任务：仿写极简版路由注册。准备一个字典 `routes`，再写装饰器 `get(path)`。函数被 `@get("/stocks")` 装饰后，`routes["/stocks"]` 应该能取到这个函数。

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

最后打印 `routes`，确认路径和函数已经对应上。

> 做完这题，FastAPI 的 `@app.get` 对你就是透明的。

<details>
<summary>答案</summary>

```python

```

</details>

**2.12 异步生成器**

题意：大模型回复通常不是一次性给完整文本，而是一个字或一个词慢慢出来。异步生成器可以一边等待、一边产出下一段内容。

任务：写 `async def stream_tokens(text)`，按字符 `yield`，每产出一个字符前 `await asyncio.sleep(0.05)`。再用 `async for` 消费它，把字符陆续打印出来。运行这段代码需要放在 `asyncio.run(...)` 里。

> 这是流式大模型输出的核心模型。

<details>
<summary>答案</summary>

```python

```

</details>

---

## 阶段 3：数据处理与 API（12 题）

本阶段开始会用到 `pandas`、`httpx` 等第三方库，题目里写明了就可以安装使用。

### 基础

**3.1 pandas 计算股息率**

题意：股息率可以理解成「每股分红 ÷ 股价」。表格里已经有价格和每股分红，你要新增一列股息率，再按这列从高到低排序。

```python
df = pd.DataFrame({
    "date": ["2024-01", "2024-02", "2024-03"],
    "price": [36.5, 35.2, 38.1],
    "dividend_per_share": [1.97, 1.97, 1.97]
})
```

任务：新增 `yield_rate` 列，值为 `dividend_per_share / price * 100`，然后按 `yield_rate` 降序排列并打印结果。这里乘以 100，是为了让结果更接近常见的百分比数字，例如 `5.4` 表示 5.4%。

<details>
<summary>答案</summary>

```python

```

</details>

**3.2 调用公开 API 并容错**

题意：真实请求可能超时、断网，或服务器返回 404/500。调用方通常希望失败时拿到 `None`，而不是让整个程序崩掉。

任务：用 `httpx` 请求 `https://api.github.com/repos/torvalds/linux`，从返回的 JSON 里提取 `stargazers_count`。

要求：

- 超时时间设为 5 秒
- 捕获网络异常
- 捕获 HTTP 错误，例如状态码不是成功
- 任何失败都返回 `None`
- 成功时返回这个整数

<details>
<summary>答案</summary>

```python

```

</details>

**3.3 JSON 序列化 datetime**

题意：`json.dumps` 只能直接处理字符串、数字、列表、字典这类 JSON 原生类型。`datetime` 是 Python 对象，默认会报 `TypeError`。接口里又经常出现时间字段，所以这个问题很常见。

任务：

1. 构造一个包含 `datetime` 的字典，直接 `json.dumps`，观察报错
2. 改用 `json.dumps(..., default=str)` 让它成功转成 JSON 字符串
3. 用自己的话解释：为什么调用模型 API 时经常遇到这类问题

<details>
<summary>答案</summary>

```python

```

</details>

**3.4 DataFrame 筛选**

题意：表格筛选就是按条件留下部分行。这题要同时满足两个条件：价格足够高，并且日期是指定那一天。

任务：使用 3.1 的 `df`，筛选出 `price > 36` 且 `date` 等于 `"2024-01"` 的行，打印结果。两个条件要同时成立。

<details>
<summary>答案</summary>

```python

```

</details>

### 进阶

**3.5 分组聚合**

题意：你有一张股票表，想按行业汇总：每个行业有几只股票，这些股票的市值加起来是多少，再按行业总市值从高到低看。

任务：给定股票 DataFrame，列包括 `industry`、`code`、`market_cap`。按行业分组，统计每组的股票数量和市值总和，再按总市值降序。请先自己造几行示例数据，至少覆盖 2 个行业。

<details>
<summary>提示</summary>

`groupby("industry").agg(...)`

</details>

<details>
<summary>答案</summary>

```python

```

</details>

**3.6 缺失值处理**

题意：表格里经常有空值。`None` 和 `NaN` 都表示「这里没有有效数据」。处理空值没有唯一正确答案，常见做法是沿用上一个有效值、用平均值填上，或者直接删掉缺失行。

任务：自己构造一个同时含有 `None` 和 `NaN` 的 DataFrame，分别用下面三种策略处理，并打印比较结果：

1. 前向填充：用前面最近的有效值填当前空值
2. 均值填充：用该列平均值填空值
3. 删除：丢掉含有缺失值的行

<details>
<summary>答案</summary>

```python

```

</details>

**3.7 CSV 读写**

题意：清洗后的数据通常要落盘，下次再读回来。这题用来确认「写出去再读回来」之后，关键字段没有丢、没有被悄悄改掉。

任务：把 1.14 清洗后的数据写入 CSV 文件，再用 pandas 读回来，检查行数和主要字段是否与写入前一致。读回来后类型可能变成字符串或数字，比较时注意这一点。

<details>
<summary>答案</summary>

```python

```

</details>

**3.8 请求限流**

题意：如果同时对很多地址发请求，对方服务器可能认为你在刷接口，直接拒绝。限流的意思是：同一时刻最多只允许固定数量的请求在进行，多出来的先排队等着。

任务：写 `fetch_all(urls, max_concurrent=3)`，请求一组 URL，但同时进行中的请求数不能超过 `max_concurrent`。本题先做同步版本，用 `threading.Semaphore` 控制并发数。返回每个 URL 对应的结果即可；某个请求失败时，可以在对应位置放 `None`。

<details>
<summary>提示</summary>

AI API 都有 QPS 限制，这是刚需。

</details>

<details>
<summary>答案</summary>

```python

```

</details>

**3.9 时间序列重采样**

题意：日线数据是每个交易日一条。月线则是每个月留一条。常见做法是取这个月最后一个交易日的收盘价，作为该月的代表价格。

任务：给定日线价格 DataFrame，并且 `date` 已经是 `DatetimeIndex`。把它重采样成月线，每个月取最后一天的收盘价。请先自己造一段跨两个月以上的日线数据再验证。

<details>
<summary>提示</summary>

`df.resample("ME").last()`

</details>

<details>
<summary>答案</summary>

```python

```

</details>

### 挑战

**3.10 财报指标批量提取**

题意：财报正文是一大段中文，关键数字夹在句子里。你要用正则把指定指标抠出来，整理成字典，方便后续计算或展示。

任务：自己找一段真实财报文本贴进代码。用正则提取这 4 个指标：营业收入、净利润、ROE、每股收益。返回一个 `dict`，键用这 4 个中文名，值用提取到的内容。如果某项没找到，对应值可以是 `None`。不同公司的写法可能略有差别，所以提取规则要按你贴进来的原文来写。

<details>
<summary>提示</summary>

`re.search(r"营业收入[：:]\s*([\d.]+)\s*亿", text)`

</details>

<details>
<summary>答案</summary>

```python

```

</details>

**3.11 多数据源合并**

题意：股票的基础信息和财务数据常常来自两个地方。你要按股票代码把它们拼成一张完整表。现实里经常出现「基础信息有这只股票，财务数据却没有」的情况，这时不能把整行丢掉，而要保留已有字段，并标明缺失。

任务：从两个 API，或两个本地 JSON 文件，分别读取「基础信息」和「财务数据」。按股票代码合并。某个源代码缺失时，结果里仍保留这只股票，缺失的字段留空。最终打印或返回合并后的完整表。

<details>
<summary>答案</summary>

```python

```

</details>

**3.12 数据质量报告**

题意：后面做检索或分析前，要先知道这张表脏不脏：有多少行、哪些列空得多、数值列大概分布怎样、有没有重复行。这题就是生成这份体检报告。

任务：写一个函数，输入 DataFrame，输出一份质量报告，至少包括：

- 总行数
- 每一列的缺失率
- 每个数值列的均值、中位数、最小值、最大值
- 重复行数

报告可以是字典，也可以是打印出来的文字，但字段要齐全。

> 这是 RAG 项目里评估知识库数据质量的基础。

<details>
<summary>答案</summary>

```python

```

</details>

---

## 阶段 4：异步与 Web 工程（12 题）

本阶段默认可以使用 `fastapi`、`httpx`、`uvicorn` 等题目所需的第三方库。

### 基础

**4.1 并发请求**

题意：如果 3 个请求一个接一个发，总耗时大约是三次相加。如果同时发出去，总耗时更接近最慢的那一次。这题就是把这两种做法的时间差跑出来。

任务：准备 3 个可访问的公开 API 地址。先写串行版本，再写用 `asyncio.gather` 的并发版本。两个版本都要打印每个请求的耗时，以及全部完成的总耗时，并对比结果。

<details>
<summary>答案</summary>

```python

```

</details>

**4.2 FastAPI 参数校验**

题意：接口不能什么字符串都收。问题太短或太长都应该在进入业务逻辑前被拒绝。FastAPI 可以靠类型和 `Field` 自动做这件事，校验失败时返回 422。

任务：实现 `/ask` 接口，接收参数 `question`。长度必须在 1 到 200 之间；空字符串也算不合法，应返回 422。用 `Field(min_length=1, max_length=200)` 声明这个限制。合法请求可以先简单返回 `{"question": question}`。

<details>
<summary>答案</summary>

```python

```

</details>

**4.3 流式响应**

题意：普通接口会等全部内容准备好再一次性返回。流式响应则是准备好一段就先发给客户端一段，所以页面上会看到文字陆续出现。

任务：用 `StreamingResponse` 实现一个接口，每隔 0.1 秒返回一小段文字，模拟 token 一段段出来的效果。可以用浏览器或 `curl` 访问，观察内容是否分批到达。

<details>
<summary>答案</summary>

```python

```

</details>

**4.4 异步超时控制**

题意：外部接口如果一直不返回，当前请求就会一直卡住。超时控制的意思是：最多等 3 秒，到点还没结果，就停止等待并给出明确提示。

任务：写一个异步 API 调用，并用 `asyncio.wait_for` 加上 3 秒超时。如果超时，返回友好提示，例如 `"请求超时，请稍后重试"`，不要让程序直接抛出未处理异常。可以故意调用一个很慢的地址，或在函数里 `sleep` 超过 3 秒来验证。

<details>
<summary>答案</summary>

```python

```

</details>

### 进阶

**4.5 异步重试**

题意：这是 2.5 的异步版本。失败后不要立刻狂着重试，而是越等越久：第一次失败等 1 秒，第二次失败等 2 秒，第三次失败等 4 秒。这样可以避开对方短暂故障或限流。

任务：实现 `async def fetch_with_retry(url, times=3)`。请求失败时按指数退避等待后重试，等待时间依次为 1 秒、2 秒、4 秒。`times` 表示最多尝试次数。全部失败后，返回 `None` 或抛出最后一次异常，选一种并在代码里保持一致。

<details>
<summary>答案</summary>

```python

```

</details>

**4.6 Pydantic 嵌套模型**

题意：接口收到的 JSON 往往是对象里再套对象。Pydantic 可以按你定义的结构检查数据：字段缺了、类型不对，都会在进入业务代码前被拦住。

任务：

- 定义 `Financials`，包含 `roe`、`revenue`
- 定义 `Stock`，包含 `code`、`name`，以及嵌套字段 `financials: Financials`
- 写一个接口，接收 `Stock` 结构的请求体，校验通过后把校验后的数据返回

可以分别用一份合法 JSON 和一份缺字段的 JSON 试一下。

<details>
<summary>答案</summary>

```python

```

</details>

**4.7 依赖注入**

题意：多个接口都要先检查登录 token。如果每个接口都自己读 Header，代码会重复。FastAPI 的依赖注入允许你把「取出当前用户」写成一个公共函数，接口声明自己依赖它即可。

任务：写 `get_current_user` 依赖函数，从请求 Header 读取 token。没有 token 或 token 不合法时返回 401。再写两个接口，都通过依赖复用这个函数。Header 名称可以自定，例如 `Authorization` 或 `X-Token`。

> 这是 FastAPI 最核心的设计，理解它才能看懂 LangChain 服务的代码。

<details>
<summary>答案</summary>

```python

```

</details>

**4.8 中间件**

题意：中间件会包在所有接口外面。请求进来时它先看到，响应回去前它再看到。所以很适合做统一日志，而不用在每个接口里手写计时。

任务：写一个中间件，记录每个请求的路径和处理耗时，并打印到日志或控制台。至少验证两个不同路径，确认每个请求都会留下一条记录。

<details>
<summary>答案</summary>

```python

```

</details>

**4.9 后台任务**

题意：有些分析要跑好几秒。如果接口一直等到分析结束才返回，前端会感觉卡住。后台任务的做法是：先告诉调用方「已经受理」，真正的耗时工作放到返回之后再做。

任务：实现 `/analyze` 接口，接收股票代码。接口里用 `BackgroundTasks` 把耗时分析放到后台执行，并立即返回 `"任务已提交"`。后台任务里可以先用 `sleep` 模拟耗时，再打印「分析完成」。

<details>
<summary>答案</summary>

```python

```

</details>

### 挑战

**4.10 WebSocket 实时对话**

题意：普通 HTTP 是一问一答，问完连接就结束。WebSocket 会保持连接，双方可以随时发消息。对话产品里，模型一边生成、页面一边显示，常用这种方式。

任务：实现 WebSocket 端点 `/ws/chat`。服务端收到一条消息后，把这条消息逐字返回给客户端。再写一个很小的前端页面，或用现成的 WebSocket 调试工具连上它，发送文字后能看到字符陆续出现。

> 这是 AI 对话产品的标准通信方式。

<details>
<summary>答案</summary>

```python

```

</details>

**4.11 接口限流**

题意：同一个 IP 如果在很短时间内请求太多次，就先拒绝，避免服务被刷爆。超过限制时，HTTP 状态码用 429，表示「请求过多」。

任务：用中间件实现简单限流：同一 IP 每分钟最多 10 次请求。第 11 次开始返回 429。可以用脚本连续请求同一个接口来验证。计数可以先放在内存字典里，按 IP 记录最近一分钟的请求次数。

<details>
<summary>答案</summary>

```python

```

</details>

**4.12 完整 CRUD**

题意：CRUD 就是增删改查。这题要求你用内存字典当临时数据库，把一只股票从创建、查询、修改到删除的接口都做出来，并在数据不合法或找不到时返回明确错误。

任务：用内存 `dict` 存储股票，实现四个接口：

- `GET`：查询列表，或按代码查询单只股票
- `POST`：新增股票
- `PUT`：按代码更新股票
- `DELETE`：按代码删除股票

请求体用 Pydantic 模型校验。股票不存在时返回 404；参数不合法时返回 422。不要求接真实数据库。

> 做完这题，你已经有了一个可部署的后端服务。

<details>
<summary>答案</summary>

```python

```

</details>

---

## 阶段 5：AI 应用衔接（8 题）

本阶段需要你准备一个可用的模型 API Key，并放到环境变量里，不要把 Key 写进代码。

### 基础

**5.1 第一个模型调用**

题意：先跑通最小闭环：从环境变量读取 API Key，向兼容 OpenAI 格式的接口发一条用户消息，再把模型返回的文本打印出来。

任务：用 `httpx` 调用一个 OpenAI 兼容接口，例如 DeepSeek。请求里至少包含模型名和一条 user 消息。API Key 从环境变量读取。需要处理两类失败：请求超时，以及触发限流。成功时打印模型回复的正文；失败时打印你能看懂的错误信息。

<details>
<summary>答案</summary>

```python

```

</details>

**5.2 多轮对话上下文**

题意：模型本身不记得上一句聊了什么。所谓多轮对话，就是你的程序把历史消息保存下来，每次提问时把「之前的对话 + 这一句新问题」一起发给模型。

任务：实现 `ChatSession` 类。

- 内部维护 `messages` 列表
- 提供 `ask(question) -> str`
- 每次 `ask` 时，把用户问题追加进历史，带上完整历史去调用模型，再把模型回复也追加进历史，最后返回这句回复

连续问两句相关的问题，确认第二句时程序确实带上了第一轮内容。

> 本质是理解「上下文窗口」如何被代码管理。

<details>
<summary>答案</summary>

```python

```

</details>

**5.3 Prompt 模板**

题意：不要每次手写一大段提示词。把固定要求做成模板，调用时只填入「用户问题」和「参考资料」。这样能稳定约束模型：它是谁、能依据什么回答、不知道时怎么说、输出长什么样。

任务：写 `build_prompt(question: str, context: str) -> str`，用模板字符串拼出完整提示词，并且同时满足：

- 明确角色设定，例如「你是一名财务分析助手」
- 要求模型基于 `context` 回答；如果 `context` 里没有依据，就回答「不知道」
- 给出输出格式约束，例如先给结论，再给依据

函数返回拼好的字符串即可，这题可以先不真正调用模型。

<details>
<summary>答案</summary>

```python

```

</details>

### 进阶

**5.4 结构化输出解析**

题意：你希望模型返回 JSON，方便程序读取字段。但模型经常在 JSON 前后多写几句解释，直接 `json.loads` 整段文本就会失败。所以要先把 JSON 那一块提取出来，再解析。

任务：

1. 在提示词里要求模型按 JSON 返回，并写明需要哪些字段
2. 拿到模型返回的文本后，处理「JSON 前后夹杂多余文字」的情况，提取出 JSON 对象或代码块
3. 用 `json.loads` 解析；解析失败时给出明确错误，不要让程序直接崩溃

<details>
<summary>答案</summary>

```python

```

</details>

**5.5 token 计数与成本估算**

题意：模型按 token 计费，不是按汉字个数计费。上线前要能估算：这段提示词大概多少 token，按当前单价一次调用要花多少钱。

任务：用 `tiktoken` 统计一段 prompt 的 token 数，再按你所用模型的单价估算一次调用成本。打印 token 数、单价和估算费用。如果暂时拿不到精确单价，可以先假设一个单价，并在输出里写明这是估算。

> AI 应用上线必算的账。

<details>
<summary>答案</summary>

```python

```

</details>

**5.6 流式生成**

题意：4.3 只是用固定文字模拟流式输出。这题要把真实模型的流式回复接进来，让前端随着模型生成陆续显示文字，而不是等整段回答结束才出现。

任务：把 4.3 的流式接口接上真实模型 API。用户发起提问后，后端一边接收模型陆续返回的内容，一边推给前端；前端逐字或逐段展示模型回复。

<details>
<summary>答案</summary>

```python

```

</details>

**5.7 检索质量评估**

题意：检索系统好不好，不能只靠感觉。你要准备几道已知答案的查询，看系统找回的第一段资料是不是标准答案对应的那一段，再算出准确率。

任务：自己准备 5 个查询，以及每个查询对应的标准答案文本块。实现一个简单检索：按关键词匹配，返回最相关的 1 个文本块。然后计算 Top-1 准确率，也就是「第一名就命中标准答案」的查询数除以 5。

> 这是 RAG 项目的评估闭环，没有它你不知道优化有没有效果。

<details>
<summary>答案</summary>

```python

```

</details>

### 挑战

**5.8 财报 RAG 端到端**

题意：RAG 的意思是先从资料里找出相关原文，再让模型基于这些原文回答。这题要把前面练过的读文本、切块、检索、拼提示词、调用模型串成一条完整流程。

任务：按下面顺序做完，并输出最终答案，以及这次回答引用了哪段原文：

1. 读取一份财报文本，按大约 500 字切块，相邻块重叠大约 50 字，避免一句话刚好被切断后两边都看不懂
2. 用关键词检索，找出和问题最相关的文本块
3. 把检索到的原文和用户问题一起拼进 Prompt
4. 调用模型生成摘要或回答
5. 输出模型答案，以及引用的原文片段

> 这是你简历上的第一个完整 AI 应用项目。

<details>
<summary>答案</summary>

```python

```

</details>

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
2. **每道题先自己写，卡 15 分钟再看提示**。看提示后仍写不出，就把题目标记为「回头做」，三天后再来。写完后把代码记到该题的「答案」折叠块里。
3. **挑战题允许查资料**，但写完后要能不看代码讲清楚思路——这才是面试考察的东西。
4. **综合项目优先级高于练习题**。时间有限时，宁可少做 20 道练习题，也要把项目 A 和 B 做出来。

> 记住：题目是手段，不是目的。目标是让你能独立完成阶段 5 那道「财报 RAG 端到端」——那道题做出来，整个路线就通了。
