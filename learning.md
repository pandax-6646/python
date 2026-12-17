# Python 基础教程（详解版）

> 零基础入门教程，**只讲基础**：环境、变量、数据类型、字符串、列表/字典/集合、条件循环、函数、文件与异常、模块。不涉及面向对象、并发等进阶内容。
>
> 与"速查版"的区别：每个语法点都讲清楚**是什么、为什么、还有哪些用法、容易踩什么坑**。建议按顺序读，代码都敲一遍。

---

## 目录

1. [环境搭建与第一个程序](#1-环境搭建与第一个程序)
2. [变量与数据类型](#2-变量与数据类型)
3. [字符串](#3-字符串)
4. [列表 list](#4-列表-list)
5. [元组、集合、字典](#5-元组集合字典)
6. [条件判断](#6-条件判断)
7. [循环](#7-循环)
8. [函数](#8-函数)
9. [推导式](#9-推导式)
10. [文件读写](#10-文件读写)
11. [异常处理](#11-异常处理)
12. [模块与包](#12-模块与包)
13. [一个综合小例子](#13-一个综合小例子)
14. [常见坑与下一步](#14-常见坑与下一步)

---

## 1. 环境搭建与第一个程序

### 1.1 Python 是什么，为什么选它

Python 是一门**解释型**语言——代码不需要预先编译成机器码，而是由解释器逐行执行。这带来了两个直接好处：写完立刻能跑（适合快速试错），以及语法相对简洁。

代价是运行速度通常比 C/Java 慢，但绝大多数应用（Web、数据、自动化、AI）的瓶颈在网络和 IO，不在 Python 本身，所以这个代价往往可以接受。

### 1.2 安装

- Windows / macOS：到 [python.org](https://www.python.org/downloads/) 下载安装包。Windows 安装时**务必勾选 Add Python to PATH**，否则终端找不到 `python` 命令。
- Ubuntu / Debian：`sudo apt install python3 python3-pip`

验证：

```bash
python3 --version    # Windows 上一般用 python --version
# Python 3.11.0
```

> 本教程基于 Python 3.10+。3.10 引入了 `match` 语句和更友好的类型注解，很多新特性都依赖这个版本。

### 1.3 两种运行方式

**交互式（REPL）**——终端输入 `python3` 进入，出现 `>>>` 提示符。适合试一小段代码、验证某个语法的行为。输入 `exit()` 或按 Ctrl+D 退出。

```python
>>> 1 + 2
3
>>> "a" * 3        # 字符串乘以整数 = 重复
'aaa'
>>> exit()
```

**脚本文件**——把代码写进 `hello.py`，运行 `python3 hello.py`。真正的项目都用这种方式。

```python
# hello.py
print("Hello, Python!")
```

### 1.4 你的第一个程序

```python
name = input("你的名字：")          # input 返回的永远是字符串
print(f"你好，{name}！欢迎学习 Python。")
```

这里出现了两个关键点：

- `input()` 的返回值**永远是字符串**，即使用户输入的是数字。想当数字用必须转换：`int(input(...))`。
- `f"..."` 是 f-string，Python 3.6 引入的格式化语法，把 `{name}` 替换成变量的值。这是目前最推荐的写法。

---

## 2. 变量与数据类型

### 2.1 变量：名字指向值

Python 是**动态类型**语言——变量不需要声明类型，赋值时自动确定：

```python
name = "小明"        # str
age = 25             # int
height = 1.75        # float
is_student = True    # bool
nothing = None       # NoneType
```

理解变量的一个重要心智模型：**变量是贴在对象上的标签**，不是装值的盒子。

```python
a = [1, 2]
b = a          # b 和 a 指向同一个列表，不是复制
b.append(3)
print(a)       # [1, 2, 3]  —— a 也变了！
```

这是 Python Init 最常见的困惑来源。想真正复制一份，后面会讲 `copy()`。

### 2.2 命名规则与约定

- 只能包含字母、数字、下划线，不能以数字开头
- 区分大小写（`Name` 和 `name` 是两个变量）
- 不能用关键字（`if`、`for`、`class` 等）

约定俗成的风格（PEP 8）：

```python
user_name = "小明"       # 变量名：蛇形命名法（小写+下划线）
MAX_SIZE = 100           # 常量：全大写+下划线
class MyClass: ...       # 类名：驼峰命名法
```

### 2.3 基本数据类型

| 类型      | 说明             | 例子                | 可变性 |
| --------- | ---------------- | ------------------- | ------ |
| `int`   | 整数（精度无限） | `42`、`-7`      | 不可变 |
| `float` | 浮点数（双精度） | `3.14`、`0.5`   | 不可变 |
| `str`   | 字符串           | `"hello"`         | 不可变 |
| `bool`  | 布尔值           | `True`、`False` | 不可变 |
| `None`  | 空值             | `None`            | 不可变 |

**可变性**是个重要概念：列表、字典、集合是**可变**的（能改内容），上面这些是**不可变**的。这个区别会反复影响你的代码写法。

用 `type()` 查看类型：

```python
print(type(42))      # <class 'int'>
print(type("abc"))   # <class 'str'>
print(type(None))    # <class 'NoneType'>
```

### 2.4 运算符详解

**算术运算**：

```python
print(7 + 3)    # 10
print(7 - 3)    # 4
print(7 * 3)    # 21
print(7 / 3)    # 2.3333...  普通除法，永远返回 float
print(7 // 3)   # 2          整除（向下取整，注意负数：7 // -3 = -3）
print(7 % 3)    # 1          取余
print(2 ** 3)   # 8          幂运算
print(-7 // 3)  # -3         向下取整，不是向零取整
```

> 易错点：`//` 是**向下取整**（floor），不是截断。`-7 // 3` 得到 `-3` 而不是 `-2`。

**赋值运算**：

```python
x = 10
x += 3      # 等价于 x = x + 3，结果是 13
x *= 2      # 26
x -= 1      # 25
```

Python 没有 `++` 和 `--` 运算符，只能用 `+= 1`。

**比较运算**：

```python
print(3 > 2)      # True
print(3 == 3)     # True  比较"值"是否相等
print(3 != 2)     # True
print(3 >= 3)     # True
print("a" < "b")  # True  字符串按字典序比较
```

**逻辑运算**：

```python
print(True and False)   # False
print(True or False)    # True
print(not True)         # False

# and / or 会"短路"，并且返回的是操作数本身，不是 True/False
print(0 or "默认值")     # "默认值"  —— 0 是假值，所以取后者
print(1 and "hello")    # "hello"   —— 1 是真值，所以取后者
```

这个"返回操作数"的特性很实用，常用来设置默认值：`value = user_input or "默认值"`。

`is` **与** `==` **的区别**：

```python
a = [1, 2]
b = [1, 2]
print(a == b)   # True  值相等
print(a is b)   # False 不是同一个对象

c = a
print(a is c)   # True  指向同一个对象
```

`==` 比较值，`is` 比较内存地址（是不是同一个对象）。判断 `None` 时约定用 `is None`。

### 2.5 类型转换

```python
int("42")       # 42
int("3.14")     # ValueError！int() 不能直接转带小数点的字符串
int(3.9)        # 3  直接截断小数，不是四舍五入
float("3.14")   # 3.14
str(42)         # "42"
bool(0)         # False
```

**哪些值是假值（falsy）**：`0`、`0.0`、`""`、`[]`、`{}`、`()`、`None`、`False`。其余基本都是真值。这个在 `if` 判断里非常重要。

### 2.6 注释

```python
# 单行注释：解释这一行在做什么

"""
多行字符串，常被当作多行注释用。
但注意：它本质是一个字符串表达式，
如果不在函数/类开头，会被创建后丢弃（浪费一点点内存）。
"""

def func():
    """函数文档字符串（docstring），放在函数开头是有意义的，
    可以用 func.__doc__ 访问，也是很多工具生成文档的依据。"""
    pass
```

---

## 3. 字符串

### 3.1 创建与索引

```python
s = "Hello, Python!"    # 单引号 'hello' 也可以，完全等价

print(len(s))           # 14  长度
print(s[0])             # 'H'  索引从 0 开始
print(s[-1])            # '!'  负数从末尾数
print(s[-2])            # 'n'
```

### 3.2 切片：完整语法 `s[start:stop:step]`

切片是 Python 的高频操作，之前只讲了基础，这里讲完整：

```python
s = "Hello, Python!"

print(s[0:5])       # 'Hello'   从 0 到 5（不含 5）
print(s[:5])        # 'Hello'   省略 start，从头开始
print(s[7:])        # 'Python!' 省略 stop，到结尾
print(s[:])         # 整个字符串（副本）
print(s[::2])       # 'Hlo yhn!' 步长为 2，隔一个取一个
print(s[::-1])      # '!nohtyP ,olleH' 步长为 -1，反转字符串！
print(s[7:13:2])    # 'Pto'   从 7 到 13，每 2 个取一个
```

> **反转字符串**的惯用写法就是 `s[::-1]`。记下来，面试常考。

切片超出范围不会报错，会静默截断：

```python
print(s[:100])      # 整个字符串，不报错
print(s[100:])      # 空字符串，不报错
```

### 3.3 字符串不可变

```python
s = "hello"
s[0] = "H"      # TypeError！字符串不支持修改
```

想"修改"，只能创建新字符串：

```python
s = "hello"
s = "H" + s[1:]      # "Hello"  —— 其实是创建了一个新字符串
```

### 3.4 常用方法（分类整理）

**查找与判断**：

```python
s = "hello world"
print(s.find("world"))       # 6   找到返回下标
print(s.find("xyz"))         # -1  找不到返回 -1
print(s.index("world"))      # 6   和 find 类似，但找不到会抛 ValueError
print(s.count("l"))          # 3   统计出现次数
print(s.startswith("he"))    # True
print(s.endswith("world"))   # True
print("world" in s)          # True  最常用
```

**改造**（都返回新字符串，不改原字符串）：

```python
s = "  hello world  "
print(s.strip())                      # "hello world"  去两端空白
print(s.lstrip())                     # 只去左边
print(s.rstrip())                     # 只去右边
print(s.upper())                      # 全大写
print(s.lower())                      # 全小写
print(s.title())                      # 每个单词首字母大写 → "  Hello World  "
print(s.replace("world", "Python"))   # 替换所有匹配
print(s.replace("world", "Python", 1))# 只替换 1 次
```

**分割与拼接**：

```python
s = "a,b,c"
print(s.split(","))          # ['a', 'b', 'c']
print(s.split(",", 1))       # ['a', 'b,c']  最多分割 1 次
print(s.split())             # 按任意空白分割（多个空格合并）

print(",".join(["a", "b"]))  # "a,b"  join 是 split 的逆操作
print("".join(["a", "b"]))   # "ab"
```

> `join` 的语法容易记反：是**分隔符**.join(列表)，不是列表.join(分隔符)。

**类型判断**：

```python
"123".isdigit()      # True  全是数字
"abc".isalpha()      # True  全是字母
"abc123".isalnum()   # True  字母或数字
"  ".isspace()       # True  全是空白
```

### 3.5 字符串格式化：三种方式

**f-string（首选，Python 3.6+）**：

```python
name, age = "小明", 25
print(f"我叫{name}，今年{age}岁")
print(f"明年{age + 1}岁")              # 可以放表达式
print(f"价格：{3.14159:.2f}")          # 保留 2 位小数 → 3.14
print(f"总数：{1000000:,}")            # 千分位 → 1,000,000
print(f"占比：{0.256:.1%}")            # 百分比 → 25.6%
print(f"{name:>10}")                  # 右对齐，宽度 10
print(f"{name:*^10}")                 # 居中，用 * 填充
print(f"{3.14 = }")                   # 调试用 → 3.14 = 3.14（Python 3.8+）
```

**format() 方法**（老代码常见）：

```python
print("我叫{}，今年{}岁".format("小明", 25))
print("我叫{0}，{0}今年{1}岁".format("小明", 25))   # 带编号
print("我叫{name}".format(name="小明"))            # 带名字
```

**% 格式化**（最古老，新代码不推荐，但老代码里到处都是）：

```python
print("我叫%s，今年%d岁" % ("小明", 25))
```

### 3.6 转义字符与原始字符串

```python
print("第一行\n第二行")      # \n 换行
print("a\tb")                # \t 制表符
print("他说\"你好\"")        # \" 转义双引号
print("路径：C:\\Users")     # \\ 表示一个反斜杠
```

如果字符串里有很多反斜杠（比如正则、Windows 路径），用**原始字符串** `r"..."`：

```python
print(r"C:\Users\name")      # 反斜杠不转义，原样输出
```

---

## 4. 列表 list

### 4.1 是什么

列表是**有序、可变**的元素集合，用 `[]` 表示。它可以装任何类型的元素，甚至混合：

```python
mixed = [1, "hello", True, [1, 2]]
```

### 4.2 创建与访问

```python
fruits = ["苹果", "香蕉", "橘子"]

print(fruits[0])      # 苹果
print(fruits[-1])     # 橘子
print(fruits[1:3])    # ['香蕉', '橘子']  切片同样适用
print(fruits[::-1])   # 反转

# 创建方式
a = []                # 空列表
b = list()            # 空列表，等价
c = list("abc")       # ['a', 'b', 'c']  从可迭代对象创建
d = [0] * 5           # [0, 0, 0, 0, 0]  重复
```

> 坑：`[[]] * 3` 会得到 `[ [], [], [] ]`，但三个空列表是**同一个对象**！改一个全变。正确写法是 `[[] for _ in range(3)]`。

### 4.3 增删改查（完整方法）

```python
fruits = ["苹果", "香蕉", "橘子"]

# 改
fruits[1] = "葡萄"

# 增（三种方式的区别）
fruits.append("西瓜")            # 末尾追加**一个元素**
fruits.insert(0, "草莓")         # 指定位置插入
fruits.extend(["梨", "桃"])      # 追加**多个元素**（把列表展开）

# 删（四种方式）
fruits.remove("葡萄")   # 按值删第一个匹配的，找不到报错
fruits.pop()            # 删末尾并返回该元素
fruits.pop(0)           # 删指定位置并返回
del fruits[0]           # 按下标删（语句，不是方法）
fruits.clear()          # 清空

# 查
print(len(fruits))          # 长度
print("梨" in fruits)       # 是否存在
print(fruits.index("梨"))   # 找下标，找不到报错
print(fruits.count("梨"))   # 计数
```

**性能提示**：`append()` 是 O(1)，很快；`insert(0, x)` 和 `pop(0)` 是 O(n)，因为要移动后面所有元素。大量数据在头部操作时，考虑用 `collections.deque`。

### 4.4 排序的三种方式

```python
nums = [3, 1, 4, 1, 5]

nums.sort()                    # 原地排序，改原列表，返回 None
print(nums)                    # [1, 1, 3, 4, 5]

nums.sort(reverse=True)        # 降序
print(nums)                    # [5, 4, 3, 1, 1]

new = sorted(nums)             # 浅拷贝排序，返回新列表
print(new)

# 按自定义规则排序
words = ["apple", "bb", "ccc"]
words.sort(key=len)            # 按长度排 → ['bb', 'ccc', 'apple']
words.sort(key=lambda s: -len(s))  # 按长度降序
```

> 坑：`nums.sort()` 返回 `None`，不要写 `nums = nums.sort()`，那样 nums 会变成 None。

### 4.5 遍历与拷贝

```python
fruits = ["苹果", "香蕉"]

# 基本遍历
for fruit in fruits:
    print(fruit)

# 需要下标
for i, fruit in enumerate(fruits):
    print(i, fruit)

# 同时遍历两个列表
names = ["小明", "小红"]
ages = [25, 30]
for name, age in zip(names, ages):
    print(name, age)

# 遍历时修改的坑
for fruit in fruits:
    if fruit == "苹果":
        fruits.remove(fruit)   # 危险！会跳过元素
```

> 遍历时删除元素会出错。正确做法：遍历副本 `for fruit in fruits[:]`，或者用列表推导式过滤。

**拷贝**：

```python
a = [1, 2, 3]
b = a          # 引用，同一个对象
c = a.copy()   # 浅拷贝，新列表
d = a[:]       # 浅拷贝，另一种写法
e = list(a)    # 浅拷贝

b.append(4)
print(a)       # [1, 2, 3, 4]  b 和 a 是同一个
c.append(5)
print(a)       # [1, 2, 3, 4]  c 是独立的
```

**浅拷贝 vs 深拷贝**：

```python
import copy
a = [[1, 2], [3, 4]]
b = a.copy()           # 浅拷贝：外层是新的，内层还是共享的
b[0].append(99)
print(a)               # [[1, 2, 99], [3, 4]]  内层被改了！

c = copy.deepcopy(a)   # 深拷贝：完全独立
```

---

## 5. 元组、集合、字典

### 5.1 元组 tuple（有序、不可变）

```python
point = (1, 2)
x, y = point        # 解包，很常用
print(x, y)         # 1 2

single = (42,)      # 单元素必须加逗号，否则 (42) 就是整数 42
empty = ()          # 空元组

# 元组不可变
point[0] = 3        # TypeError
```

**为什么需要元组**：

1. 保护数据不被意外修改
2. 作为字典的键（后面讲，可变对象不能当键）
3. 函数返回多个值时，实际返回的就是元组

```python
# 交换两个变量（利用元组解包）
a, b = 1, 2
a, b = b, a         # a=2, b=1
```

### 5.2 集合 set（无序、不重复）

```python
s = {1, 2, 3}
s = set()            # 空集合（注意：{} 是空字典，不是空集合！）
s = set([1, 2, 2, 3])  # 从列表去重 → {1, 2, 3}

# 增删
s.add(4)
s.remove(4)          # 不存在会报错
s.discard(100)       # 不存在也不报错（更安全）
```

**集合运算**：

```python
a = {1, 2, 3}
b = {3, 4, 5}

print(a | b)   # 并集 {1,2,3,4,5}
print(a & b)   # 交集 {3}
print(a - b)   # 差集 {1,2}（在 a 不在 b）
print(a ^ b)   # 对称差集 {1,2,4,5}（只在一边）

# 方法写法
print(a.union(b))
print(a.intersection(b))
print(a.issubset(b))   # 是不是子集
```

**主要用途**：去重、快速判断成员关系（比列表快得多）。

```python
# 去重
nums = [1, 2, 2, 3, 3, 3]
unique = list(set(nums))   # 注意：会打乱原有顺序

# 保持顺序的去重（Python 3.7+ 字典保序）
unique = list(dict.fromkeys(nums))

# 快速判断
if user_id in large_set:   # O(1)
    ...
```

> 坑：集合元素必须是**可哈希**的（不可变的）。列表、字典不能放进集合。

### 5.3 字典 dict（键值对，重点）

```python
person = {"name": "小明", "age": 25, "city": "北京"}
```

**访问**：

```python
print(person["name"])                  # 小明，键不存在会报 KeyError
print(person.get("gender"))            # None，不存在返回 None（不报错）
print(person.get("gender", "未知"))    # "未知"，指定默认值

# setdefault：键不存在时设置默认值并返回
print(person.setdefault("gender", "男"))  # "男"，同时写入字典
```

**增改**：

```python
person["gender"] = "男"     # 新键 → 添加
person["age"] = 26          # 已有键 → 修改

# 批量更新
person.update({"age": 27, "job": "工程师"})
```

**删**：

```python
del person["city"]          # 删除，不存在报错
person.pop("gender")        # 删除并返回值，不存在报错
person.pop("xxx", None)     # 不存在返回默认值，不报错
person.popitem()            # 删除最后插入的键值对并返回
person.clear()              # 清空
```

**遍历**：

```python
for key in person:              # 遍历键
    print(key)

for value in person.values():   # 遍历值
    print(value)

for key, value in person.items():  # 遍历键值对（最常用）
    print(f"{key}: {value}")
```

**判断与长度**：

```python
print("name" in person)     # True，判断键是否存在
print(len(person))          # 3
```

**字典的键必须可哈希**（不可变）：字符串、数字、元组可以；列表、字典不行。

**嵌套字典**：

```python
data = {
    "小明": {"age": 25, "city": "北京"},
    "小红": {"age": 30, "city": "上海"}
}
print(data["小明"]["age"])   # 25
```

**按值排序**：

```python
scores = {"小明": 88, "小红": 95, "小刚": 70}
sorted_items = sorted(scores.items(), key=lambda x: x[1], reverse=True)
# [('小红', 95), ('小明', 88), ('小刚', 70)]
```

---

## 6. 条件判断

### 6.1 基本结构

```python
score = 85

if score >= 90:
    print("优秀")
elif score >= 60:
    print("及格")
else:
    print("不及格")
```

**语法要点**：

- 每个条件后面加**冒号** `:`
- 代码块用**缩进**（通常 4 个空格）表示，同一层级缩进必须一致
- `elif` 可以有多个，`else` 最多一个且放最后

### 6.2 真值测试

`if` 后面的表达式会被转换成布尔值：

```python
if 0:        # False，不执行
if 1:        # True，执行
if "":       # False
if "a":      # True
if []:       # False
if [1]:      # True
if None:     # False
```

所以可以直接写 `if name:` 来判断字符串是否为空，不用写 `if name != ""`。

### 6.3 链式比较

```python
x = 5
print(0 < x < 10)        # True，等价于 0 < x and x < 10（语法糖）
print(1 < 2 < 3 < 4)     # True
```

这是 Python 特有的写法，很直观。

### 6.4 三元表达式

```python
age = 20
status = "成年" if age >= 18 else "未成年"
```

可以嵌套，但别嵌套太深（可读性差）：

```python
level = "A" if score >= 90 else "B" if score >= 60 else "C"
```

### 6.5 逻辑运算与短路

```python
# and：从左到右，遇到假值就停
if age > 0 and age < 120:
    print("合法年龄")

# or：遇到真值就停
name = user_input or "匿名用户"    # user_input 为空字符串时用默认值

# 保护性判断（利用短路避免错误）
if s and s[0] == "a":   # s 为空时不会执行 s[0]，避免 IndexError
    print("以 a 开头")
```

### 6.6 `match` 语句（Python 3.10+）

类似其他语言的 switch：

```python
status = 404

match status:
    case 200:
        print("成功")
    case 404:
        print("未找到")
    case 500 | 502:        # 匹配多个值
        print("服务器错误")
    case _:                # 默认分支
        print("未知状态")
```

---

## 7. 循环

### 7.1 for 循环

Python 的 `for` 是**迭代循环**（foreach），不是 C 那种计数循环：

```python
fruits = ["苹果", "香蕉"]

for fruit in fruits:
    print(fruit)
```

**遍历各种可迭代对象**：

```python
for ch in "abc":           # 字符串
    print(ch)

for key in {"a": 1}:       # 字典（遍历键）
    print(key)

for i in range(5):         # 0,1,2,3,4
    print(i)
```

**range() 的三种用法**：

```python
range(5)          # 0,1,2,3,4
range(1, 6)       # 1,2,3,4,5
range(0, 10, 2)   # 0,2,4,6,8  第三个参数是步长
range(10, 0, -1)  # 10,9,8,...,1  倒着数
```

### 7.2 实用遍历技巧

```python
# enumerate：同时拿下标和值
for i, fruit in enumerate(fruits):
    print(i, fruit)

for i, fruit in enumerate(fruits, 1):  # 索引下标从 1 开始
    print(i, fruit)

# zip：并行遍历多个列表
names = ["小明", "小红"]
ages = [25, 30]
for name, age in zip(names, ages):
    print(name, age)

# reversed：反向遍历
for fruit in reversed(fruits):
    print(fruit)

# sorted：排序后遍历（不改原列表）
for fruit in sorted(fruits):
    print(fruit)
```

> `zip` 以**最短的**列表为进行遍历，长的列表会被截断。

### 7.3 while 循环

```python
count = 0
while count < 5:
    print(count)
    count += 1
```

`while` 适合**次数不确定**的场景，`for` 适合遍历已知集合。

```python
# 经典例子：猜数字
import random
target = random.randint(1, 100)
while True:                    # 无限循环
    guess = int(input("猜："))
    if guess == target:
        print("猜对了！")
        break
    elif guess < target:
        print("大了")
    else:
        print("小了")
```

### 7.4 break、continue、pass

- `break`：跳出整个循环
- `continue`：跳过本次循环，进入下一次
- `pass`：什么都不做，占位用（保持语法结构完整）

```python
for i in range(10):
    if i == 3:
        break        # 到 3 就停
    if i == 1:
        continue     # 跳过 1
    print(i)         # 0, 2
```

### 7.5 循环的 else 子句（Python 特色）

`else` 可以跟在循环后面，**循环正常结束（没被 break 打断）时执行**：

```python
for i in range(5):
    if i == 10:
        break
else:
    print("循环正常结束")   # 会执行，因为没 break

for i in range(5):
    if i == 3:
        break
else:
    print("这句不会执行")   # 被 break 打断了
```

这个特性常用于**搜索**场景：

```python
for item in items:
    if item == target:
        print("找到了")
        break
else:
    print("没找到")   # 没 break 说明没找到
```

### 7.6 嵌套循环

```python
for i in range(1, 4):
    for j in range(1, 4):
        print(f"{i}x{j}={i*j}", end="\t")
    print()   # 内层结束后换行
```

`end="\t"` 让 print 不换行、用制表符结尾。

### 7.7 遍历时修改的坑

```python
# 错误：遍历时删除会跳过元素（改动了原数据，索引也会变，但是指针还是按照顺序的）
nums = [1, 2, 3, 4]
for n in nums:
    if n % 2 == 0:
        nums.remove(n)
print(nums)      # [1, 3]？实际是 [1, 3, 4] 或类似，取决于情况

# 正确做法 1：遍历副本
for n in nums[:]:
    if n % 2 == 0:
        nums.remove(n)

# 正确做法 2：列表推导式（推荐）
nums = [n for n in nums if n % 2 != 0]
```

## 8. 函数

### 8.1 为什么需要函数

函数把一段逻辑封装起来，可以**复用**、**命名**（让代码自解释）、**隔离**（内部变量不影响外部）。

```python
def greet(name):
    """打招呼的函数"""
    print(f"你好，{name}！")

greet("小明")       # 调用函数
```

`def` 定义函数，后面跟函数名、参数、冒号，函数体缩进。三引号字符串是**文档字符串**（docstring），描述函数作用。

### 8.2 参数详解

**位置参数**（最常见）：

```python
def add(a, b):
    return a + b

print(add(3, 5))   # 8
```

**默认参数**：

```python
def power(base, exponent=2):
    return base ** exponent

print(power(3))       # 9，用默认值
print(power(3, 3))    # 27，覆盖默认值
```

> **重要坑**：默认参数不要用可变对象（列表、字典）。
>
> ```python
> def add_item(item, lst=[]):   # 错误！
>     lst.append(item)
>     return lst
>
> print(add_item(1))  # [1]
> print(add_item(2))  # [1, 2]  不是 [2]！默认值被共享了
> ```
>
> 正确写法：`def add_item(item, lst=None):` 然后在函数内 `if lst is None: lst = []`。

**关键字参数**：

```python
def introduce(name, age):
    print(f"我叫{name}，今年{age}岁")

introduce(age=25, name="小明")   # 顺序可以打乱
```

**可变位置参数** `*args`：

```python
def sum_all(*nums):
    print(nums)         # 是一个元组
    return sum(nums)

print(sum_all(1, 2, 3, 4))   # 10
```

**可变关键字参数** `**kwargs`：

```python
def print_info(**info):
    print(info)         # 是一个字典
    for k, v in info.items():
        print(f"{k}: {v}")

print_info(name="小明", age=25)
```

**参数顺序**：`def f(a, b, *args, c, **kwargs)` 先填`a,b`，再装`*args`，指名要`c`，最后`**kwargs`来兜底。

### 8.3 返回值

```python
def divide(a, b):
    return a / b

result = divide(10, 2)
print(result)   # 5.0
```

- 没有 `return` 时，函数返回 `None`
- `return` 会立即结束函数
- 返回多个值实际是返回元组：

```python
def get_info():
    return "小明", 25        # 等价于 return ("小明", 25)

name, age = get_info()      # 解包
info = get_info()           # 不拆的话是个元组
```

### 8.4 变量作用域

```python
x = 10   # 全局变量

def func():
    x = 20   # 局部变量，只在这个函数内有效
    print(x)

func()      # 20
print(x)    # 10，全局的 x 没被改
```

想在函数内修改全局变量，用 `global`（因为隐藏了依赖，所以官方也不太推荐，建议使用【参数返回值】方式）：

```python
count = 0
def increment():
    global count
    count += 1
```

> 一般不建议滥用全局变量，会让代码难以追踪。

### 8.5 lambda 匿名函数

```python
square = lambda x: x ** 2
print(square(5))   # 25
```

lambda 适合**简单的、一次性**的小函数，常和 `sorted`、`map`、`filter` 配合：

```python
nums = [3, 1, 4, 1, 5]
nums.sort(key=lambda x: -x)   # 按降序排

pairs = [(1, "a"), (2, "b"), (0, "c")]
pairs.sort(key=lambda p: p[0])   # 按元组第一个元素排序
```

### 8.6 高阶函数：map / filter / reduce

```python
# map：对每个元素做转换
nums = [1, 2, 3]
print(list(map(lambda x: x * 2, nums)))   # [2, 4, 6]
# 通常用列表推导式更清晰：[x * 2 for x in nums]

# filter：过滤
print(list(filter(lambda x: x % 2 == 0, nums)))   # [2]
# 等价：[x for x in nums if x % 2 == 0]

# reduce：累积（需要导入）
from functools import reduce
print(reduce(lambda a, b: a + b, nums))   # 6
```

> 在 Python 里，列表推导式通常比 `map`/`filter` 更受推荐，因为可读性更好。但了解它们有助于读别人的代码。

### 8.7 递归

函数调用自己：

```python
def factorial(n):
    if n <= 1:          # 基线条件（终止条件）
        return 1
    return n * factorial(n - 1)   # 递归条件

print(factorial(5))   # 120
```

递归必须有**终止条件**，否则会无限递归导致 `RecursionError`。Python 默认递归深度约 1000 层。

---

## 9. 推导式

### 9.1 是什么

推导式（comprehension）是从一个序列生成另一个序列的紧凑语法。本质是把"循环 + 追加"压缩成一行。

### 9.2 列表推导式

```python
# 传统写法
squares = []
for x in range(1, 6):
    squares.append(x * x)

# 列表推导式
squares = [x * x for x in range(1, 6)]
print(squares)   # [1, 4, 9, 16, 25]
```

**结构**：`[表达式 for 变量 in 可迭代对象 if 条件]`

**加条件过滤**：

```python
even = [x for x in range(10) if x % 2 == 0]
print(even)   # [0, 2, 4, 6, 8]
```

**条件表达式（if-else）**：

```python
# 注意：if-else 要写在 for 前面
result = ["偶" if x % 2 == 0 else "奇" for x in range(5)]
print(result)   # ['偶', '奇', '偶', '奇', '偶']
```

**双重循环**：

```python
pairs = [(x, y) for x in range(3) for y in range(2)]
# [(0,0), (0,1), (1,0), (1,1), (2,0), (2,1)]
```

**遍历字典**：

```python
d = {"a": 1, "b": 2}
print([f"{k}={v}" for k, v in d.items()])   # ['a=1', 'b=2']
```

### 9.3 字典推导式

```python
d = {x: x * x for x in range(1, 4)}
print(d)   # {1: 1, 2: 4, 3: 9}

# 反转字典（键值互换）
original = {"a": 1, "b": 2}
reversed_d = {v: k for k, v in original.items()}
# {1: 'a', 2: 'b'}
```

### 9.4 集合推导式

```python
s = {x % 3 for x in range(10)}   # {0, 1, 2}
```

### 9.5 生成器表达式（顺带了解）

把方括号换成圆括号，得到生成器——**惰性计算**，不一次性生成全部，省内存：

```python
gen = (x * x for x in range(1000000))   # 几乎不占内存
print(sum(gen))                          # 用时才逐个生成
```

对比列表推导式会立刻在内存里创建 100 万个元素。数据量大时生成器更合适。

> 推导式虽好，但别写太复杂。嵌套超过两层、条件太多时，拆成普通循环可读性更好。

---

## 10. 文件读写

### 10.1 打开文件

```python
f = open("test.txt", "r")   # 打开
content = f.read()          # 读
f.close()                   # 必须关闭
```

手动 `close()` 容易忘，而且中途出错时关不掉。所以**强烈推荐用** `with`：

```python
with open("test.txt", "r", encoding="utf-8") as f:
    content = f.read()
# 离开 with 代码块，文件自动关闭，即使中间出错
```

### 10.2 打开模式

| 模式    | 含义                                                                                                                        |
| ------- | --------------------------------------------------------------------------------------------------------------------------- |
| `"r"` | 读取（默认）                                                                                                                |
| `"w"` | 写入（**覆盖**原文件，不存在则创建）                                                                                  |
| `"a"` | 追加（写到末尾，不存在则创建）                                                                                              |
| `"x"` | 独占创建（文件已存在会报错）                                                                                                |
| `"+"` | 读写模式，如 `"r+"`、`"w+"`（该模式下共用了一个光标，容易导致数据被覆盖，所以在不清楚`seek()`位置的情况下不建议使用） |
| `"b"` | 二进制模式，如 `"rb"`、`"wb"`（读图片、视频）                                                                           |

### 10.3 写入

```python
with open("test.txt", "w", encoding="utf-8") as f:
    f.write("第一行\n")
    f.write("第二行\n")     # \n 需要自己加
    f.writelines(["第三行\n", "第四行\n"])

# a 模式追加
with open("test.txt", "a", encoding="utf-8") as f:
    f.write("追加的一行\n")
```

> **坑**：`"w"` 模式会清空原文件。想保留内容用 `"a"`。

### 10.4 读取的三种方式

```python
# 读全部
with open("test.txt", "r", encoding="utf-8") as f:
    content = f.read()        # 返回整个文件的字符串

# 逐行读（推荐处理大文件，省内存）
with open("test.txt", "r", encoding="utf-8") as f:
    for line in f:
        print(line.strip())   # strip 去掉行尾的 \n

# 读成列表
with open("test.txt", "r", encoding="utf-8") as f:
    lines = f.readlines()     # ['第一行\n', '第二行\n', ...]
    lines = f.readline()      # 只读一行
```

### 10.5 编码问题

处理中文时**务必指定编码**：

```python
with open("test.txt", "r", encoding="utf-8") as f:   # 推荐
    ...
```

不指定的话，Windows 默认用 GBK，读 UTF-8 文件会 `UnicodeDecodeError`，如果文件中有中文则会乱码。

### 10.6 文件路径

```python
# 相对路径（相对当前工作目录）
open("data.txt")

# 绝对路径
open("/home/user/data.txt")

# 推荐用 pathlib 处理路径（跨平台）
from pathlib import Path
p = Path("data") / "test.txt"   # 自动处理路径分隔符
print(p.exists())               # 是否存在
print(p.read_text(encoding="utf-8"))   # 直接读
```

### 10.7 CSV 文件

```python
import csv

# 写
with open("data.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["姓名", "年龄"])
    writer.writerow(["小明", 25])

# 读（按字典方式）
with open("data.csv", "r", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        print(row["姓名"], row["年龄"])
```

> 写 CSV 时加 `newline=""`，否则 Windows 上会出现多余空行。

---

## 11. 异常处理

### 11.1 为什么需要异常

程序运行时会出错（文件不存在、除零、类型转换失败）。不处理的话程序直接崩溃。异常机制让你**捕获错误并优雅应对**。

### 11.2 try / except 基础

```python
try:
    num = int(input("请输入数字："))
    print(100 / num)
except ValueError:
    print("输入的不是有效数字")
except ZeroDivisionError:
    print("不能除以 0")
```

- `try` 里放可能出错的代码
- `except` 捕获指定类型的异常
- 可以多个 `except` 处理不同异常

**捕获所有异常**（谨慎使用）：

```python
try:
    ...
except Exception as e:
    print(f"出错了：{e}")
```

> 不建议一上来就 `except Exception`，会掩盖真正的 bug。尽量捕获具体异常。

### 11.3 完整的 try / except / else / finally

```python
try:
    result = 10 / 2
except ZeroDivisionError:
    print("除数为 0")
else:
    print("成功：", result)      # 没有异常时执行
finally:
    print("无论如何都会执行")     # 常用于释放资源
```

执行顺序：

- 无异常：try → else → finally
- 有异常：try（出错）→ except → finally

### 11.4 主动抛出异常

```python
def check_age(age):
    if age < 0:
        raise ValueError("年龄不能为负数")
    return age

try:
    check_age(-1)
except ValueError as e:
    print("出错：", e)   # 出错：年龄不能为负数
```

`raise` 用来主动抛异常，`as e` 拿到异常对象。

### 11.5 断言 assert

```python
def divide(a, b):
    assert b != 0, "除数不能为 0"
    return a / b
```

`assert` 用于调试时检查假设，条件为假会抛 `AssertionError`。注意：Python 用 `-O` 优化运行时会跳过 assert，所以**不要用它做运行时的数据校验**。

### 11.6 常见异常类型

| 异常                  | 触发场景                    |
| --------------------- | --------------------------- |
| `ValueError`        | 值不合法，如 `int("abc")` |
| `TypeError`         | 类型错误，如 `"1" + 2`    |
| `KeyError`          | 字典键不存在                |
| `IndexError`        | 列表下标越界                |
| `FileNotFoundError` | 文件不存在                  |
| `ZeroDivisionError` | 除数为 0                    |
| `AttributeError`    | 对象没有该属性              |

### 11.7 实际用法示例

```python
def load_config(path):
    try:
        with open(path, "r", encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError:
        print(f"配置文件 {path} 不存在，使用默认配置")
        return "{}"
```

---

## 12. 模块与包

### 12.1 模块是什么

一个 `.py` 文件就是一个模块。模块让你把代码组织成多个文件，便于管理和复用。

### 12.2 导入的几种方式

```python
import math                    # 导入整个模块，用 math.sqrt()
import math as m               # 起别名
from math import sqrt          # 只导入某个函数，直接用 sqrt()
from math import sqrt as s     # 导入并起别名
from math import *             # 导入全部（不推荐，污染命名空间）

print(math.sqrt(16))   # 4.0
```

### 12.3 常用标准库速览

```python
import math        # 数学：sqrt, floor, ceil, pi
import random      # 随机：randint, choice, shuffle
import datetime    # 日期时间
import os          # 操作系统：路径、环境变量
import sys         # 系统：命令行参数
import json        # JSON 编解码
import re          # 正则表达式
import collections # 集合工具：Counter, defaultdict, deque
import itertools   # 迭代工具：chain, product
```

几个例子：

```python
import random
print(random.randint(1, 10))       # 1-10 随机整数
print(random.choice(["a", "b"]))   # 随机选一个
items = [1, 2, 3]
random.shuffle(items)              # 原地打乱

import datetime
now = datetime.datetime.now()
print(now.strftime("%Y-%m-%d %H:%M:%S"))   # 格式化

import json
data = {"name": "小明", "age": 25}
s = json.dumps(data, ensure_ascii=False)   # 编码成 JSON 字符串
print(json.loads(s))                       # 解码回字典

from collections import Counter
print(Counter("hello").most_common(2))     # [('l', 2), ('h', 1)]
```

### 12.4 自定义模块

创建 `mymodule.py`：

```python
# mymodule.py
PI = 3.14159

def add(a, b):
    return a + b
```

在另一个文件使用：

```python
import mymodule
print(mymodule.add(1, 2))
print(mymodule.PI)

from mymodule import add
print(add(1, 2))
```

### 12.5 包

包是包含多个模块的文件夹，带一个 `__init__.py` 文件（Python 3.3+ 可以不加，但建议保留）：

```
mypackage/
    __init__.py
    module1.py
    module2.py
```

导入：

```python
from mypackage import module1
from mypackage.module1 import some_function
```

### 12.6 `__name__ == "__main__"`

一个很常见的模式：

```python
# mymodule.py
def main():
    print("主逻辑")

if __name__ == "__main__":
    main()
```

**原理**：模块被直接运行时，`__name__` 是 `"__main__"`；被其他文件 import 时，`__name__` 是模块名。所以这段代码只在"直接运行此文件"时执行，被导入时不执行。

这让一个文件既能当脚本直接跑，又能当模块被别人导入。

### 12.7 模块搜索路径

Python 导入模块时，会按以下顺序找：

1. 当前目录
2. 环境变量 `PYTHONPATH` 指定的目录
3. Python 标准库目录
4. 第三方库目录（site-packages）

可以用 `sys.path` 查看：

```python
import sys
print(sys.path)
```

---

## 13. 一个综合小例子

把前面的知识串起来：读取 CSV，按城市统计平均年龄，写入结果文件。

**data.csv**：

```csv
name,age,city
小明,25,北京
小红,30,上海
小刚,28,北京
小丽,35,上海
```

**程序**：

```python
import csv
from collections import defaultdict

def read_data(path):
    """读取 CSV，返回字典列表"""
    with open(path, "r", encoding="utf-8") as f:
        return list(csv.DictReader(f))

def average_age_by_city(rows):
    """按城市统计平均年龄"""
    groups = defaultdict(list)
    for row in rows:
        groups[row["city"]].append(int(row["age"]))

    return {
        city: round(sum(ages) / len(ages), 1)
        for city, ages in groups.items()
    }

def write_result(path, result):
    """把统计结果写入文件"""
    with open(path, "w", encoding="utf-8") as f:
        for city, avg in result.items():
            f.write(f"{city}: 平均年龄 {avg} 岁\n")

if __name__ == "__main__":
    try:
        data = read_data("data.csv")
        result = average_age_by_city(data)
        write_result("result.txt", result)

        for city, avg in result.items():
            print(f"{city}：{avg} 岁")
    except FileNotFoundError:
        print("找不到 data.csv 文件")
    except Exception as e:
        print(f"程序出错：{e}")
```

**输出**：

```
北京：26.5 岁
上海：32.5 岁
```

这个例子用到了：函数、docstring、文件读写、异常处理、字典推导式、CSV 处理、模块导入、`__name__` 模式、`defaultdict`。能独立写出来，基础就扎实了。

---

## 14. 常见坑与下一步

### 14.1 新手高频坑汇总

| 坑                                        | 说明                                   |
| ----------------------------------------- | -------------------------------------- |
| `a = a.sort()`                          | `sort()` 返回 None，会清空变量       |
| `lst=[]` 默认参数                       | 默认值被所有调用共享，用 `None` 代替 |
| `[[]] * 3`                              | 三个内层列表是同一对象                 |
| `nums.sort()` 后 `print(nums.sort())` | 打印出 None                            |
| 遍历时删除列表元素                        | 会跳过元素，遍历副本或用推导式         |
| `is` 和 `==` 混用                     | 比较值用 `==`，判断 None 用 `is`   |
| 不指定 encoding                           | 中文文件读写乱码                       |
| `input()` 当数字用                      | 返回的是字符串，要 `int()` 转换      |
| `{}` 当空集合                           | `{}` 是空字典，空集合用 `set()`    |
| `s[0] = "x"`                            | 字符串不可变                           |

### 14.2 调试技巧

```python
# print 大法
print(f"变量 x = {x}")

# 用 f-string 调试（Python 3.8+，连变量名一起打印）
print(f"{x = }")   # x = 具体值

# 类型检查
print(type(x))

# 查看对象有哪些方法
print(dir(x))
```

### 14.3 下一步学什么

本教程覆盖了基础。接下来建议：

**通用进阶**（按优先级）：

1. **面向对象编程**：类、对象、继承、封装、魔术方法
2. **推导式进阶 + 生成器/迭代器**：`yield`、惰性计算
3. **装饰器**：理解 `@` 语法，是很多框架的基石
4. **类型注解**：`def f(x: int) -> str:`，提升代码可读性和工具支持
5. **正则表达式** `re`：文本处理利器
6. **并发编程**：多线程、多进程、`asyncio`

**按方向选择**：

| 方向          | 常用库                              |
| ------------- | ----------------------------------- |
| Web 开发      | FastAPI、Django、Flask              |
| 数据分析      | pandas、numpy、matplotlib           |
| 人工智能      | scikit-learn、PyTorch、Transformers |
| 自动化 / 爬虫 | requests、BeautifulSoup、Playwright |
| 桌面工具      | PyQt、Tkinter                       |

**练习建议**：

1. 把本教程所有代码敲一遍，不要只看。
2. 给自己定小目标：批量重命名文件的脚本、简单记账本、天气查询工具。
3. 查官方文档：[docs.python.org/zh-cn](https://docs.python.org/zh-cn/)，比搜博客准确。

> 学编程的关键不是"看懂"，而是"写出来"。动手写，是进步最快的方式。

---

**教程完**。祝学习顺利。
