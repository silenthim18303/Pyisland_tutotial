# 列表与元组：一次管理一组数据

上一篇的 `word_tool.py` 里，`text.split()` 吐出来一个 `['I', 'love', 'Python']`。你当时只是把它打印出来看了一眼，没深究。

现在轮到它当主角了。一个变量只能装一个值：想存一个班 50 个同学的名字，难道起 50 个变量名 `name1`、`name2`……`name50`？光起名就累死了。

**列表就是来解决这件事的：一个名字，装下一整排数据。** 先打个比方：列表像学校操场上按编号站好的同学，每个人有固定位置（索引），可以加人、换人、让人出列；元组则像一张拍好洗出来的合照——**人还是那些人，但站位从此不能改了**。

## 列表：一排有编号的格子

```python
fruits = ["苹果", "香蕉", "橘子"]

print(fruits)          # ['苹果', '香蕉', '橘子']
print(type(fruits))    # <class 'list'>
print(len(fruits))     # 3
```

列表用中括号 `[]` 写，元素之间用逗号隔开。它和上一篇的字符串很像：

- **有顺序**，每个元素都有索引，从 0 开始；
- **能切片**；
- **长度用 `len()` 查**。

```python
print(fruits[0])       # 苹果
print(fruits[-1])      # 橘子
print(fruits[0:2])     # ['苹果', '香蕉']
```

和字符串最大的不同有两点。第一，**列表里的元素不要求是同一种类型**：

```python
mixed = ["Kernel", 18, 95.5, True]
print(mixed)           # ['Kernel', 18, 95.5, True]
```

第二，也是最关键的一点：**列表可以改。** 字符串改一个字会报错，列表直接改就行：

```python
fruits[0] = "草莓"
print(fruits)          # ['草莓', '香蕉', '橘子']
```

空列表写成 `[]`，`len([])` 是 0。它以后会经常作为"一开始什么都没有，后面往里塞"的起点。

## 增：`append` 和 `insert`

往列表里加东西，最常用的是 `append()`——在末尾追加一个：

```python
fruits = ["苹果", "香蕉"]
fruits.append("橘子")
print(fruits)          # ['苹果', '香蕉', '橘子']
```

想插到中间某个位置，用 `insert(下标, 元素)`——原位置及后面的元素整体往后挪：

```python
fruits.insert(1, "草莓")
print(fruits)          # ['苹果', '草莓', '香蕉', '橘子']
```

!!! warning "append 没有返回值，别接！"
    ```python
    fruits = ["苹果"]
    fruits = fruits.append("香蕉")
    print(fruits)      # None
    ```

    `append()` 是**原地修改**列表，它干完活什么都不返回（也就是 `None`）。你再把它赋回给 `fruits`，等于把原来的列表换成了 `None`。
    **`append`、`insert`、`remove`、`sort` 这类原地修改的方法，都直接调用，别用等号去接。**

## 删：`remove`、`pop` 和 `del`

删除有三种常用姿势，按"你手里有什么线索"来选。

**一、知道元素是什么，用 `remove(值)`**

```python
fruits = ["苹果", "香蕉", "橘子", "香蕉"]
fruits.remove("香蕉")      # 只删第一个匹配到的
print(fruits)              # ['苹果', '橘子', '香蕉']
```

列表里有重复元素时，`remove` 只删最前面那个；列表里根本没有这个值，会报错 `ValueError: list.remove(x): x not in list`。

**二、想拿走某个元素还要用它，用 `pop()`**

`pop()` 会把元素从列表里**拿出来，并且返回给你**：

```python
fruits = ["苹果", "香蕉", "橘子"]

last = fruits.pop()        # 不写下标，默认弹出最后一个
print(last)                # 橘子
print(fruits)              # ['苹果', '香蕉']

first = fruits.pop(0)      # 指定下标，弹出第一个
print(first)               # 苹果
print(fruits)              # ['香蕉']
```

**三、知道下标但不想接返回值，用 `del`**

```python
nums = [10, 20, 30, 40]

del nums[1]          # 删掉下标 1
print(nums)          # [10, 30, 40]

del nums[1:3]        # 还能删一段
print(nums)          # [10]
```

三兄弟放一张表里对比：

| 写法 | 按什么删 | 有返回值吗 | 找不到/越界时 |
| ---------------- | ---------------- | ---------- | ---------------------------------- |
| `lst.remove(值)` | 元素的值 | 无 | `ValueError: list.remove(x): x not in list` |
| `lst.pop()` / `lst.pop(i)` | 下标（默认最后一个） | 返回被删的元素 | `IndexError: pop from empty list` / `pop index out of range` |
| `del lst[i]` / `del lst[a:b]` | 下标或切片 | 无 | `IndexError: list assignment index out of range` |

## 查：`index` 和 `in`

上一篇字符串有 `find()` 和 `in`，列表也有同款，只是名字稍微换了一下：

```python
fruits = ["苹果", "香蕉", "橘子", "香蕉"]

print(fruits.index("香蕉"))    # 1，返回第一个匹配的下标
print("橘子" in fruits)        # True
print("西瓜" in fruits)        # False
print(fruits.count("香蕉"))    # 2，数一数出现了几次
```

- `index()` 找不到会**直接报错** `ValueError: '西瓜' is not in list`，不像字符串的 `find()` 会客气地返回 `-1`。
- `in` 只回答"在不在"，返回 `True` / `False`，最适合放进 `if` 里。

```python
if "西瓜" in fruits:
    print("有西瓜")
else:
    print("没有西瓜")
```

**先判断在不在，再决定要不要删**，是以后很常见的搭配：

```python
fruits = ["苹果", "香蕉"]
if "西瓜" in fruits:
    fruits.remove("西瓜")
else:
    print("列表里本来就没有西瓜，不用删")
```

## 排序：`sort` 和 `sorted`

给一组数字排个序，Python 有两个长得很像的工具，但脾气完全不同。

**`sort()`：原地排序，直接改原列表，不返回新东西。**

```python
scores = [88, 95, 72, 100]
scores.sort()
print(scores)          # [72, 88, 95, 100]
```

**`sorted()`：复印一份再排，原列表原封不动，返回排好序的新列表。**

```python
scores = [88, 95, 72, 100]
new_scores = sorted(scores)
print(new_scores)      # [72, 88, 95, 100]
print(scores)          # [88, 95, 72, 100]，原来的没变
```

两个都支持 `reverse=True` 从大到小排：

```python
scores = [88, 95, 72, 100]
scores.sort(reverse=True)
print(scores)                    # [100, 95, 88, 72]
print(sorted(scores, reverse=True))   # [100, 95, 88, 72]
```

`sorted()` 不挑食，字符串、元组都能排，排出来统一是列表：

```python
print(sorted("cba"))             # ['a', 'b', 'c']
print(sorted((3, 1, 2)))         # [1, 2, 3]
```

!!! danger "`sort()` 也没有返回值"
    ```python
    scores = [88, 95, 72]
    scores = scores.sort()
    print(scores)      # None
    ```
    这和上面 `append` 的坑一模一样：`sort()` 原地排好就完事了，返回 `None`。**要么写 `scores.sort()`，要么写 `scores = sorted(scores)`，别把俩混着用。**

另外，列表里如果混着不同类型，比如 `[1, "a"]`，排序会报 `TypeError: '<' not supported between instances of 'str' and 'int'`——它们没法比大小。

## 切片：列表也能剪，还能整段换

切片的语法和字符串一模一样，`[start:stop:step]`，含头不含尾，结果是一个**新列表**：

```python
nums = [10, 20, 30, 40, 50]

print(nums[1:4])     # [20, 30, 40]
print(nums[:3])      # [10, 20, 30]
print(nums[-2:])     # [40, 50]
print(nums[::2])     # [10, 30, 50]
print(nums[::-1])    # [50, 40, 30, 20, 10]，倒序
```

字符串不能改，但列表的切片可以放在等号左边，**一次换掉一整段**：

```python
nums = [10, 20, 30, 40]
nums[1:3] = [200, 300, 400]
print(nums)          # [10, 200, 300, 400, 40]

nums[1:2] = []       # 换成一整段空的，等于把这段删掉
print(nums)          # [10, 300, 400, 40]
```

## 嵌套列表：列表里装列表

列表的元素可以是任何东西，当然也可以是另一个列表。这就是**嵌套列表**，最典型的用法是表示"表格"：

```python
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9],
]

print(matrix[0])       # [1, 2, 3]，第一行
print(matrix[1][2])    # 6，先取第 1 行，再取这一行里下标 2 的元素

matrix[1][2] = 600
print(matrix[1])       # [4, 5, 600]
```

`matrix[1][2]` 要从左往右读：先 `matrix[1]` 拿到 `[4, 5, 6]`，再对它取 `[2]`，得到 `6`。**几个中括号，就是几层。**

再比如一个班的同学信息，每个人是 `[名字, 年龄]`：

```python
students = [["小明", 18], ["小红", 17], ["小刚", 19]]
print(students[0][0])          # 小明
print(students[1][1])          # 17
```

## 可变对象的坑：改了全都变

好，现在把第 01 篇埋的那颗雷挖出来。

当时讲变量是"标签"而不是"盒子"，说等到列表时这个区别会很要命。来了：

```python
a = [1, 2, 3]
b = a             # 注意：这不是复制！

b.append(4)
print(a)          # [1, 2, 3, 4]
print(b)          # [1, 2, 3, 4]
print(a is b)     # True
```

你只改了 `b`，`a` 怎么也多了个 4？

因为 **`b = a` 只是把 `b` 这张标签也贴到了同一个列表上。** 列表还是那一个列表，两张标签指着同一块内存。`a is b` 为 `True`（第 04 篇点到为止的 `is`，现在派上用场了），说明它俩根本就是同一个东西。

对比一下数字：

```python
x = 10
y = x
y += 1
print(x, y)       # 10 11
```

数字、字符串是不可变的，`y += 1` 没法原地改，只能造一个新数字 `11` 贴到 `y` 上，所以 `x` 还是 10。**列表是可变对象，能原地改，两张标签就一起"变"了。**

那真想复制一份独立的列表怎么办？切片、`copy()` 都可以：

```python
a = [1, 2, 3]
b = a[:]          # 切出整个列表，得到一个新列表
b.append(4)
print(a)          # [1, 2, 3]
print(b)          # [1, 2, 3, 4]

c = a.copy()      # 效果一样，写法更直白
c.append(5)
print(a)          # [1, 2, 3]
```

!!! warning "切片和 copy() 只复制了“外层”"
    如果列表里还套着列表，切片和 `copy()` 只复制了外面这一层，**里面的子列表还是共用的**：
    ```python
    a = [[1, 2], [3, 4]]
    b = a[:]
    b[0].append(99)
    print(a)      # [[1, 2, 99], [3, 4]]，a 也跟着变了
    ```
    这种"浅复制"的坑现在先认个脸，等以后学了 `copy.deepcopy()` 再彻底拆它。

## 元组：贴了封条的列表

元组（tuple）和列表长得像，用的是**圆括号** `()`。最大的区别一句话：**元组不可变。**

```python
point = (3, 5)

print(point[0])      # 3
print(point[0:2])    # (3, 5)
print(len(point))    # 2

point[0] = 10        # TypeError: 'tuple' object does not support item assignment
```

能读、能切、能 `in`、能解包，就是不能改，也没有 `append`、`remove` 这些方法：

```python
point.append(7)      # AttributeError: 'tuple' object has no attribute 'append'
```

什么时候用元组？**数据一旦定下来就不该被改的场合**：坐标 `(3, 5)`、颜色 `(255, 255, 255)`、日期 `(2026, 12, 23)`。用元组等于给数据贴了封条——不光你自己改不了，别人拿到你的代码也改不了，省得手滑。

两个新手必踩的细节：

```python
print(type((5)))      # <class 'int'>，这不是元组！
print(type((5,)))     # <class 'tuple'>，加个逗号才是
```

**只有一个元素的元组，括号里的逗号不能省。** 不然 `(5)` 就只是"加了括号的数字 5"。

列表和元组能互相转换：

```python
print(list((1, 2, 3)))     # [1, 2, 3]
print(tuple([1, 2, 3]))    # (1, 2, 3)
```

!!! note "元组不可变，但它装的列表还能变"
    ```python
    t = ([1, 2], 3)
    t[0].append(4)
    print(t)      # ([1, 2, 4], 3)
    ```
    元组的"不可变"指的是它那两个格子不能换给别人，但格子里如果装的是列表，列表自己还是能改的。原因同上：列表是可变对象。

## 解包：把一排东西分给几个变量

第 01 篇你写过 `x, y = 1, 2`，还用它交换过两个变量。这招有个正经名字叫**解包**：把一串数据拆开，挨个分给左边的变量。

```python
point = (3, 5)
x, y = point
print(x, y)          # 3 5

a, b, c = [1, 2, 3]
print(a, b, c)       # 1 2 3
```

**左右数量必须对得上**，多了少了都会报 `ValueError`：

```python
x, y = (1, 2, 3)     # ValueError: too many values to unpack (expected 2)
x, y, z = (1, 2)     # ValueError: not enough values to unpack (expected 3, got 2)
```

数量对不上又只想拿前面几个？在最后一个名字前加个星号 `*`，让它把剩下的全收走：

```python
first, *rest = [1, 2, 3, 4]
print(first)         # 1
print(rest)          # [2, 3, 4]，收成一整个列表
```

解包在 `for` 循环里特别好用。上一篇写 `for name in names` 一次拿一个；如果每个元素本身也是个小列表，可以直接一次拆出多个变量：

```python
students = [["小明", 18], ["小红", 17], ["小刚", 19]]

for name, age in students:
    print(f"{name} 今年 {age} 岁")
```

```text
小明 今年 18 岁
小红 今年 17 岁
小刚 今年 19 岁
```

每一轮，`for` 从 `students` 里取出一个小列表，自动解包给 `name` 和 `age`。不用写 `student[0]`、`student[1]`，清爽多了。

还记得交换变量吗：

```python
x, y = 1, 2
x, y = y, x
print(x, y)          # 2 1
```

本质上就是"右边先打包成元组，再解包给左边"。**现在你终于知道它为什么能一行交换了。**

## 这一章的报错速查

| 报错 | 人话翻译 | 怎么犯的 |
| ------------------------------------------------ | ---------------------------------- | ---------------------------------------- |
| `IndexError: list index out of range` | 下标越界 | `nums[10]`、空列表取 `nums[0]` |
| `IndexError: pop from empty list` | 空列表里没东西可弹 | 对空列表调 `pop()` |
| `IndexError: pop index out of range` | 要弹的位置不存在 | `[1, 2, 3].pop(10)` |
| `IndexError: list assignment index out of range` | 删除/赋值的位置不存在 | `del nums[10]`、`nums[10] = 1` |
| `ValueError: list.remove(x): x not in list` | 要删的值根本不在列表里 | `remove` 一个不存在的元素 |
| `ValueError: '西瓜' is not in list` | 要找的值不在列表里 | `index("西瓜")` 找不到 |
| `TypeError: 'tuple' object does not support item assignment` | 元组不能改 | `point[0] = 10` |
| `AttributeError: 'tuple' object has no attribute 'append'` | 元组没有追加方法 | 对元组调 `append` |
| `ValueError: too many values to unpack (expected 2)` | 值太多，左边接不下 | `x, y = (1, 2, 3)` |
| `ValueError: not enough values to unpack (expected 3, got 2)` | 值不够，左边有人没分到 | `x, y, z = (1, 2)` |
| `TypeError: '<' not supported between instances of 'str' and 'int'` | 类型不同没法比大小 | 把数字和字符串混在一个列表里 `sort()` |

看报错的老规矩还是那句：**从最后一行往上读。** 最后一行告诉你什么病，往上两行告诉你在哪一行犯的。

## 这一章的任务

写一个 `todo.py`，做一个运行在终端里的待办清单：能添加任务、完成任务、查看剩余任务，输入 `quit` 退出：

```python
todos = []

while True:
    print("\n当前待办：", todos)
    action = input("输入 add 添加 / done 完成 / quit 退出：").strip()

    if action == "quit":
        break
    elif action == "add":
        task = input("要做什么？").strip()
        if task:
            todos.append(task)
            print(f"已添加：{task}")
    elif action == "done":
        task = input("完成了哪一项？").strip()
        if task in todos:
            todos.remove(task)
            print(f"已完成：{task}，干得漂亮")
        else:
            print("列表里没有这一项")
    else:
        print("没听懂，只能输入 add / done / quit")

print(f"再见，还剩 {len(todos)} 项待办：{todos}")
```

跑起来大概是这样：

```text
当前待办： []
输入 add 添加 / done 完成 / quit 退出：add
要做什么？写作业
已添加：写作业

当前待办： ['写作业']
输入 add 添加 / done 完成 / quit 退出：done
完成了哪一项？写作业
已完成：写作业，干得漂亮

当前待办： []
输入 add 添加 / done 完成 / quit 退出：quit
再见，还剩 0 项待办：[]
```

这段代码把 `append`、`remove`、`in`、`len()`、`strip()` 和前面的循环、条件判断全揉在一起了。空列表 `[]` 就是那个"一开始什么都没有"的起点。

然后做三个实验，一个都别跳过：

1. 跑一遍可变对象的坑：
   ```python
   a = [1, 2, 3]
   b = a
   b.append(4)
   print(a, a is b)
   ```
   然后把 `b = a` 改成 `b = a[:]` 再跑一次，对比 `a` 的结果。
2. 跑 `nums = [3, 1, 2]; nums.sort()`，看 `nums`；再跑 `nums = [3, 1, 2]; nums = nums.sort(); print(nums)`，亲眼看看 `None` 是怎么来的；最后试 `sorted(nums, reverse=True)`。
3. 写 `point = (3, 5)`，依次试 `point[0] = 10`、`x, y = point`、`x, y, z = point`，分别认一认 `TypeError` 和 `ValueError` 长什么样；再跑 `print(type((5)), type((5,)))` 确认单个元素的元组要带逗号。

做完这三个，你手里就有两种"装一组数据"的容器了：**列表能增能删能排序，适合会变化的数据；元组贴上封条不让改，适合定下来就不动的数据。** 下一篇，我们认识按"名字"取值的字典和自动去重的集合。

卡住了照旧，截图发给豆包，把整段报错贴进去。

<a class="md-button md-button--primary" href="/basics/dicts">下一篇：字典与集合</a>

![讨要token](../assets/meme/start/讨要token.webp){ width= "360" }