# 字典与集合：按名字取值，自动去重

上一篇的待办清单，查找一项任务靠的是 `in` 和 `remove()`：从头到尾挨个翻。只有几项的时候没问题，可要是存了全班 50 个同学的电话，想查"小明"的号码，就得一项一项比对过去——累，而且慢。

列表像一排**按编号上锁的柜子**：你知道东西在 3 号柜，但不知道"小明"在几号柜，只能一个一个开。

这一篇带来两个新容器：**字典**像通讯录，按"名字"直接翻到号码；**集合**像抽奖箱，只关心"有没有"，重复丢进去的纸条会自动作废。

## 字典：键值对，一查就到

字典用花括号 `{}` 写，里面是一对一对的 **键: 值**：

```python
student = {"name": "Kernel", "age": 20, "city": "长沙"}

print(student)          # {'name': 'Kernel', 'age': 20, 'city': '长沙'}
print(type(student))    # <class 'dict'>
print(len(student))     # 3，三对键值
```

- 冒号前面的叫**键（key）**，相当于通讯录里的"名字"；
- 冒号后面的叫**值（value）**，相当于"电话号码"；
- 键和值之间用冒号，每一对之间用逗号。

取值时把**键**放进方括号：

```python
print(student["name"])    # Kernel
print(student["age"])     # 20
print(student["city"])    # 长沙
```

和列表不一样，字典的下标不是 0、1、2，而是**键本身**。记不住键的排列顺序也没关系——你本来就是冲着"名字"去的。

两个关于键的规矩：

- **键不能重复**。真写重了不会报错，后面的会覆盖前面的：

```python
d = {"a": 1, "a": 2}
print(d)          # {'a': 2}
```

- **键必须是不可变的东西**：字符串、数字、元组都行；列表不行：

```python
d = {}
d[[1, 2]] = 3     # TypeError: unhashable type: 'list'
```

（"unhashable" 人话就是"这东西能改来改去，没法给它算一个固定的身份证号当键"。记成"键不能用列表"就够用了。）

## 增、改、删：一个方括号全包了

字典最省心的地方是**增和改长得一模一样**：

```python
student = {"name": "Kernel", "age": 20}

student["age"] = 21          # 键已存在 → 改
student["city"] = "长沙"      # 键不存在 → 增
student["phone"] = "13800000000"
print(student)
# {'name': 'Kernel', 'age': 21, 'city': '长沙', 'phone': '13800000000'}
```

Python 不用你区分"这是新增还是修改"：**键在就改，键不在就加。**

删除有几种写法，和列表有点像：

```python
student = {"name": "Kernel", "age": 20, "city": "长沙"}

del student["city"]              # 按下标删，键不存在报 KeyError
print(student)                   # {'name': 'Kernel', 'age': 20}

age = student.pop("age")         # 弹出键，并且把对应的值返回给你
print(age)                       # 20
print(student)                   # {'name': 'Kernel'}

student.clear()                  # 清空，变成 {}
print(student)                   # {}
```

`pop()` 也可以给个默认值：键不存在时不报错，返回你给的默认值——

```python
student = {"name": "Kernel"}
print(student.pop("phone", "没填"))    # 没填
```

## `d[key]` 和 `d.get(key)`：新手最常翻的车

同样是按键取值，方括号和 `get()` 在"键不存在"时表现完全不同：

| 写法 | 键存在时 | 键不存在时 |
| --------------------- | ---------------- | ------------------------------ |
| `d[key]` | 返回对应的值 | 报 `KeyError`，程序当场停下 |
| `d.get(key)` | 返回对应的值 | 返回 `None`，不报错 |
| `d.get(key, 默认值)` | 返回对应的值 | 返回你给的默认值 |

```python
student = {"name": "Kernel", "age": 20}

print(student["name"])              # Kernel
print(student.get("name"))          # Kernel

print(student["phone"])             # KeyError: 'phone'，程序停了
print(student.get("phone"))         # None，程序好好的
print(student.get("phone", "没填"))   # 没填
```

那到底用哪个？记一句：

- **确定这个键一定在**（比如你自己刚放进去的），用 `d[key]`，写起来短；
- **不确定在不在**，或者键来自用户输入、可有可无，用 `d.get(key)`，防一手。

`get()` 有个非常经典的用法——**数数**。统计每个词出现了几次：

```python
counts = {}
for word in ["apple", "banana", "apple", "cherry", "apple"]:
    counts[word] = counts.get(word, 0) + 1

print(counts)    # {'apple': 3, 'banana': 1, 'cherry': 1}
```

读法：`counts.get(word, 0)` 取出这个词现在的次数，没有就当 0 次，然后加 1 再存回去。一行代码完成了"没就初始化，有就加一"。

!!! tip "字典会记住你放键的顺序"
    从 Python 3.7 开始，字典会保留键第一次插入的顺序。所以上面 `counts` 打印出来，`apple`、`banana`、`cherry` 是按它们第一次出现的先后排的。不过别把它当"可以按下标取"——`counts[0]` 依然会报错。

## `in` 判断的是键，不是值

列表的 `in` 问的是"这个元素在不在里面"。字典的 `in` 只检查**键**：

```python
student = {"name": "Kernel", "age": 20}

print("name" in student)          # True，键里有 name
print("age" in student)           # True
print("phone" in student)         # False

print("Kernel" in student)        # False ← 注意！值是值，不归 in 管
print(20 in student)              # False
```

"Kernel" 明明就在字典里啊，为什么是 `False`？因为 **`in` 看的是键那一列**，`"Kernel"` 在值那一列，它不查。

真要查值，得明说去 `values()` 里找：

```python
print("Kernel" in student.values())    # True
```

这个规则和"按名字查号"的直觉一致：你报一个名字，通讯录去翻的不是电话本那一列。实际写代码时，它正好拿来判断"这个人有没有登记"：

```python
if "phone" in student:
    print(student["phone"])
else:
    print("没填电话")
```

顺便说一句：字典和集合的 `in` 比列表的 `in` 快得多。列表是挨个比对，字典和集合能直接定位——数据一多，差距会非常明显。

## `keys()` / `values()` / `items()`：把字典摊开看

有时候你不想只取一个键，而是想看整个字典长什么样。三个方法帮你把三列分别摊开：

```python
student = {"name": "Kernel", "age": 20, "city": "长沙"}

print(student.keys())      # dict_keys(['name', 'age', 'city'])
print(student.values())    # dict_values(['Kernel', 20, '长沙'])
print(student.items())     # dict_items([('name', 'Kernel'), ('age', 20), ('city', '长沙')])
```

- `keys()`：所有的**键**；
- `values()`：所有的**值**；
- `items()`：所有的**键值对**，每一对是一个元组 `('name', 'Kernel')`——上一篇刚学的元组，这儿见面了。

它们直接打印出来带着 `dict_keys(...)` 这种外壳，想要干净的列表，用 `list()` 套一下：

```python
print(list(student.keys()))      # ['name', 'age', 'city']
print(list(student.values()))    # ['Kernel', 20, '长沙']
print(list(student.items()))     # [('name', 'Kernel'), ('age', 20), ('city', '长沙')]
```

## 遍历字典：三种姿势

有了上面三个方法，遍历字典就有对应的三种姿势：

```python
student = {"name": "Kernel", "age": 20, "city": "长沙"}

# 一、只拿键（直接 for 循环拿到的就是键，不是值！）
for key in student:
    print(key)

# 二、只拿值
for value in student.values():
    print(value)

# 三、键和值一起拿（最常用）
for key, value in student.items():
    print(f"{key}: {value}")
```

最后一段输出：

```text
name: Kernel
age: 20
city: 长沙
```

`for key, value in student.items()` 里，每一轮 `items()` 交给你一个二元组 `('name', 'Kernel')`，左边的 `key, value` 顺手把它解包——上一篇的解包功夫没白练。

!!! warning "直接 for 字典拿到的是键，别指望是值"
    `for x in student:` 里的 `x` 是键。想同时处理键和值，就用 `items()`，别写 `for name in student: print(student[name])` 然后纳闷为什么还要多查一次。

还有一条：**遍历字典的时候，不要往里面加键或删键**，Python 会直接报错：

```python
d = {"a": 1, "b": 2}
for k in d:
    if k == "a":
        d["c"] = 3
# RuntimeError: dictionary changed size during iteration
```

翻译："你一边让我数，一边往队伍里塞人，我数不过来了。"真要在遍历时删，先把键复制成一个列表 `list(d.keys())`，再遍历那份副本。

## 嵌套字典：字典里还能套字典

字典的值可以是任何东西，当然也可以是字典。多个人的信息，最常见的就是这种套娃：

```python
students = {
    "小明": {"age": 18, "city": "长沙"},
    "小红": {"age": 17, "city": "武汉"},
}

print(students["小明"])              # {'age': 18, 'city': '长沙'}
print(students["小明"]["age"])       # 18，先按名字，再按字段

students["小红"]["age"] = 18         # 改小红的年龄
students["小刚"] = {"age": 19, "city": "广州"}   # 新增一个人

print(students["小红"], students["小刚"])
# {'age': 18, 'city': '武汉'} {'age': 19, 'city': '广州'}
```

`students["小明"]["age"]` 和上一篇嵌套列表的 `matrix[1][2]` 一样，从左往右一层层剥：先拿 `students["小明"]` 得到一个小字典，再从小字典里取 `"age"`。

另一种常见组合是**列表里装字典**，每个元素是一条记录：

```python
people = [
    {"name": "小明", "age": 18},
    {"name": "小红", "age": 17},
]

for s in people:
    print(f"{s['name']} 今年 {s['age']} 岁")
```

```text
小明 今年 18 岁
小红 今年 17 岁
```

**列表 + 字典**这个组合你以后会天天见，以后对接接口拿到的数据、JSON 文件读出来，基本都是这个长相。

## 集合：只记"有没有"，还自动去重

集合（set）也用花括号 `{}`，但里面只有一个个元素，没有冒号：

```python
fruits = {"苹果", "香蕉", "苹果", "橘子"}

print(fruits)      # {'苹果', '香蕉', '橘子'}，重复的苹果只剩一个
print(len(fruits)) # 3
print(type(fruits))    # <class 'set'>
```

集合有两个和列表完全不同的脾气：

1. **不记顺序**。打印出来的顺序不保证，每次运行都可能不一样，所以别用下标取，`fruits[0]` 会报 `TypeError: 'set' object is not subscriptable`。
2. **不允许重复**。往里面塞多少个"苹果"，最后只留一个。

"自动去重"是很多人用集合的唯一理由。列表里有重复项，套一层 `set()` 立马干净：

```python
nums = [1, 2, 2, 3, 3, 3, 4]
unique = set(nums)
print(unique)        # {1, 2, 3, 4}
print(list(unique))  # [1, 2, 3, 4]，想要列表再转回来
```

`set()` 可以接收列表、字符串、元组，把里面的元素倒进去：

```python
print(set("hello"))        # 大概是 {'h', 'e', 'l', 'o'} 这种，顺序不保证，重复的 l 只剩一个
```

添加、删除、判断在不在：

```python
fruits = {"苹果", "香蕉", "橘子"}

fruits.add("西瓜")          # 加一个
fruits.remove("苹果")       # 删一个，不存在会报 KeyError
fruits.discard("榴莲")      # 删一个，不存在也不报错

print(fruits)               # {'香蕉', '橘子', '西瓜'}，顺序不保证
print("香蕉" in fruits)     # True
print("苹果" in fruits)     # False
```

!!! danger "空集合是 `set()`，不是 `{}`"
    ```python
    empty_dict = {}
    empty_set = set()

    print(type(empty_dict))    # <class 'dict'>
    print(type(empty_set))     # <class 'set'>
    ```

    **`{}` 是空字典，不是空集合。** 想造空集合，老老实实写 `set()`。等哪天你调了一下午 `.add()` 一直汇报 `AttributeError: 'dict' object has no attribute 'add'`，多半就是这儿踩的。

## 集合运算：交集、并集、差集

集合是为"比较两组东西"而生的。比如两个社团的名单：

```python
a = {"小明", "小红", "小刚"}
b = {"小红", "小刚", "小美"}

print(a & b)    # {'小红', '小刚'}，交集：两边都在
print(a | b)    # {'小明', '小红', '小刚', '小美'}，并集：合在一起去重
print(a - b)    # {'小明'}，差集：在 a 里但不在 b 里
print(b - a)    # {'小美'}，差集：在 b 里但不在 a 里
print(a ^ b)    # {'小明', '小美'}，对称差集：只在一边出现
```

（集合打印顺序不保证，你跑出来的顺序可能和注释里不一样，看元素对不对就行。）

- **`&` 交集**：两个社团都参加的"老熟人"；
- **`|` 并集**：两个社团合起来一共有哪些人，重复的只算一个；
- **`-` 差集**：`a - b` 是"a 里有、b 里没有的人"；
- **`^` 对称差集**：只在一边出现的人，认识即可，用得不多。

## 这一章的报错速查

| 报错 | 人话翻译 | 怎么犯的 |
| ---------------------------------------------------- | ---------------------------------- | ---------------------------------------- |
| `KeyError: 'phone'` | 字典里没这个键 | `student["phone"]`、`del student["phone"]`、`pop("phone")` |
| `KeyError: '榴莲'` | 集合里没这个元素 | `set.remove("榴莲")` |
| `TypeError: unhashable type: 'list'` | 列表不能当键 / 不能放进集合 | `d[[1, 2]] = 3`、`s.add([1, 2])` |
| `TypeError: 'set' object is not subscriptable` | 集合不能按下标取 | `fruits[0]` |
| `AttributeError: 'dict' object has no attribute 'add'` | 字典没有 `add` 方法 | 把 `{}` 当成了空集合 |
| `RuntimeError: dictionary changed size during iteration` | 遍历字典时增删了键 | 一边 `for k in d` 一边 `d["c"] = 3` |
| `TypeError: 'dict_keys' object is not subscriptable` | `keys()` 不能按下标取 | `student.keys()[0]`，要先 `list(student.keys())[0]` |

看报错的老规矩还是那句：**从最后一行往上读。** 最后一行告诉你什么病，往上两行告诉你在哪一行犯的。

## 这一章的任务

写一个 `word_count.py`，统计一句话里每个单词出现了几次，顺便用集合看看有几个不同的单词：

```python
text = input("输入一句话：").strip()
words = text.split()

counts = {}
for word in words:
    counts[word] = counts.get(word, 0) + 1

unique_words = set(words)

print("=" * 30)
print(f"一共有 {len(words)} 个单词")
print(f"不同的单词（{len(unique_words)} 个）：{sorted(unique_words)}")
print("-" * 30)
for word, count in counts.items():
    print(f"{word} 出现了 {count} 次")
print("=" * 30)
```

输入 `apple banana apple cherry banana apple`，输出：

```text
==============================
一共有 6 个单词
不同的单词（3 个）：['apple', 'banana', 'cherry']
------------------------------
apple 出现了 3 次
banana 出现了 2 次
cherry 出现了 1 次
==============================
```

这一小段把 `split()`、`get()` 计数、`set()` 去重、`sorted()`、`items()` 遍历全串起来了——一个最迷你版的"词频统计器"。

然后做三个实验，一个都别跳过：

1. 建一个 `student = {"name": "Kernel", "age": 20}`，分别跑 `student["phone"]`、`student.get("phone")`、`student.get("phone", "没填")` 对比；再跑 `"name" in student`、`"Kernel" in student`、`"Kernel" in student.values()`，确认 `in` 查的到底是谁；最后用 `student["city"] = "长沙"` 新增，用 `student.pop("age")` 删掉。
2. 自己照抄一遍嵌套字典 `students`，取值、改值、加人；再用 `for name, info in students.items():` 把每个人的信息打印出来，试试 `info["age"]`。
3. 跑一遍集合三连：`set([1, 2, 2, 3])` 去重、`a & b` / `a | b` / `a - b` 集合运算，以及 `print(type({}), type(set()))`，亲手确认空集合要写 `set()`。

做完这三个，你已经掌握了 Python 里最常用的四种容器：**列表管一排、元组管封条、字典管配对、集合管去重。** 下一篇，我们把重复的代码打包成可以反复调用的工具——函数。

卡住了照旧，截图发给豆包，把整段报错贴进去。

<a class="md-button md-button--primary" href="/basics/functions">下一篇：函数</a>

![讨要token](../assets/meme/start/讨要token.webp){ width= "360" }