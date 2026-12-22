# 字符串：把文本玩明白

上一篇的猜数字游戏里，你输入的是 `42`，拿到手却是一串字符，还得靠 `int()` 才能变成数字。你看，字符串就是这么"黏人"——`print` 打的是它，`input` 收的是它，名片上的名字、提示语全是它。

**字符串是程序里最常见的数据，没有之一。** 这一篇，我们把这位老朋友从头到尾摸一遍：怎么按位置取字、怎么剪一段、怎么查找替换，以及为什么你改不动它。

先打个比方：**字符串就像一列火车，每个字符是一节车厢，编号从 0 开始。** 你可以直接指"第 3 节车厢"（索引），也可以说"把第 2 到第 5 节剪下来给我"（切片），但你不能把中间某一节车厢原地拆了换成别的——想改？只能重新拼一列新车（不可变）。

## 索引：按位置取一个字

```python
word = "Python"

print(word[0])    # P
print(word[1])    # y
print(word[5])    # n
```

字符串的位置编号叫**索引**，注意两条规矩：

- **从 0 开始数**，不是从 1 开始。`"Python"` 的 6 个字母，编号是 0 到 5。
- **越界直接报错**。`word[6]` 不存在，甩你一个 `IndexError: string index out of range`。

嫌从左边数太麻烦？Python 还支持**负数索引**，从右往左数：

```text
 P   y   t   h   o   n
 0   1   2   3   4   5
-6  -5  -4  -3  -2  -1
```

```python
print(word[-1])    # n，最后一个
print(word[-2])    # o，倒数第二个
print(word[-6])    # P，倒数第六个，也就是第一个
```

**`-1` 永远代表最后一个字符**，这个以后会天天用。`word[-7]` 同样越界，报 `IndexError`。

想知道一串字符有多长？用 `len()`：

```python
print(len("Python"))    # 6
print(len(""))          # 0，空字符串长度是 0
```
尝试复制运行一下这行代码吧
```python
word = "你去把那个长得像是大号扫帚一样的东西拿过来给我"

word2 = "给你了，记住是我拿的"

print(word2[-3],end=" ")
print(word2[-4],end=" ")
print(word2[0])

print(word[-1],end=" ")
print(word[8],end=" ")
print(word[9],end=" ")
print(word[11],end=" ")
print(word[-2],end=" ")

```

运行后的读者：

![读者红温.webp](../assets/meme/start/%E8%AF%BB%E8%80%85%E7%BA%A2%E6%B8%A9.webp)

坏事了：

![不好.webp](../assets/meme/basics/6/%E4%B8%8D%E5%A5%BD.webp){width="400"}

## 切片：剪下一段

索引一次只能拿一个字，想拿一段就得用**切片**。写法是 `[start:stop:step]`，三个位置都可以省略：

```python
word = "Python"

print(word[0:2])    # Py，从 0 开始，到 2 之前停
print(word[2:5])    # tho
print(word[:3])     # Pyt，开头不写，默认从 0 开始
print(word[3:])     # hon，结尾不写，默认直到最后
print(word[:])      # Python，两头都不写，整串复制一份
```

和上一章的 `range` 一样，切片也是**含头不含尾**：`word[0:2]` 拿的是 0 和 1，不含 2。**记住"含头不含尾"，索引和切片就通了。**

负数索引在切片里也能用：

```python
print(word[-3:])    # hon，最后三个
print(word[:-3])    # Pyt，除了最后三个
```

第三个位置 `step` 是**步长**，和 `range` 一个意思：

```python
print(word[::2])      # Pto，隔一个取一个
print(word[1:5:2])    # yh，从 1 到 5（不含 5），每次走 2
print(word[::-1])     # nohtyP，步长为负，整串倒过来
```

最后一行 `word[::-1]` 是 Python 的招牌小技巧：**字符串倒序**。以后判断回文、做倒计时提示，一行搞定。

切片还有一个比索引"宽容"的地方：**越界不报错，能拿多少拿多少。**

```python
print(word[:100])    # Python
print(word[10:])     # 空字符串，什么也没有
```

记忆方法：索引是"指哪一节车厢，没有就翻车"；切片是"从哪剪到哪，剪过头了就给你到结尾为止"。

## 字符串不可变：打印好的纸条，改不了

这是新手最容易愣住的一条。看：

```python
word = "Python"
word[0] = "J"      # TypeError: 'str' object does not support item assignment
```

报错翻译成人话：**"字符串不支持按位置改。"** 字符串一旦造出来，里面的字符就定死了，你不能原地改任何一个字。

那想改怎么办？**重新做一张新纸。** 比如把开头的 `P` 换成 `J`：

```python
word = "Python"
new_word = "J" + word[1:]
print(new_word)    # Jython
print(word)        # Python，原来的那张还在，一点没变
```

所有字符串方法也是这个脾气：**它们不修改原字符串，而是返回一个改好的新字符串。**

```python
msg = "hello"
result = msg.replace("h", "H")
print(msg)         # hello，原封不动
print(result)      # Hello，新字符串
```

这就解释了为什么有时候你写了 `msg.replace("h", "H")` 却什么变化都没看到——**方法吐出来的新字符串没人接，被扔掉了**。想让它生效，得用变量接住：

```python
msg = "hello"
msg = msg.replace("h", "H")    # 把新字符串重新贴到 msg 这张标签上
print(msg)                      # Hello
```

（还记得第 01 篇说的"变量是标签"吗？这里不是改字符串，是给新字符串换了张标签。）

## 方法是什么：字符串自带的工具箱

上面见到 `.replace()` 这种带点的写法了吧？点号后面跟的是**方法**——说白了，就是字符串自己带的工具。用法统一是：

```text
字符串.方法名(参数)
```

下面六个是现在最常用的，一个一个过。

### `strip()`：脱掉两头的空白

`input()` 有个小毛病：用户手滑多敲个空格，或者复制粘贴带上换行，你拿到的字符串就不干净了。

```python
raw = "  Kernel \n"
print(raw.strip())      # Kernel
print(raw.lstrip())     # "Kernel \n"，只脱左边
print(raw.rstrip())     # "  Kernel"，只脱右边
```

`strip()` 会去掉两头的空格、换行、制表符这些空白字符，**中间的不动**。以后收输入，养成顺手 `.strip()` 的习惯：

```python
name = input("你叫什么？").strip()
```

不然用户输入 `"Kernel "`（多了个空格），和 `"Kernel"` 一比就是 `False`，找半天 bug 找不到。

### `split()`：按分隔符切开

一根长字符串，想按某个符号切成几段：

```python
line = "小明,18,学生"
parts = line.split(",")
print(parts)            # ['小明', '18', '学生']

print("I love Python".split())    # ['I', 'love', 'Python']
```

- `split(",")` 按逗号切，逗号本身被切掉。
- 括号里什么都不写，就按空白（空格、换行）切。
- 切出来的是一个**列表**（中括号包着、逗号隔开的一组东西），第 07 篇会专门讲，现在先当它是"一串有序的数据"。

### `join()`：把一串字符串粘起来

`split()` 是切，`join()` 是粘，它俩正好相反：

```python
parts = ["小明", "18", "学生"]
print(",".join(parts))     # 小明,18,学生
print("-".join(["a", "b", "c"]))    # a-b-c
```

注意写法有点反直觉：**分隔符写在前面，要粘的列表写在括号里。** `",".join(parts)` 读作"用逗号把 parts 里的东西粘起来"。

坑也在这：`join()` 只认字符串，列表里混进数字就报错：

```python
print(",".join([1, 2, 3]))   # TypeError: sequence item 0: expected str instance, int found
```

人话翻译："第 0 项我期待字符串，结果来了个整数。"

### `replace()`：查找并替换

```python
text = "我喜欢 Python，Python 真好玩"

print(text.replace("Python", "Pyisland"))
# 我喜欢 Pyisland，Pyisland 真好玩

print(text.replace("Python", "Pyisland", 1))
# 我喜欢 Pyisland，Python 真好玩，只换第一个

print(text)
# 我喜欢 Python，Python 真好玩，原字符串还是原样
```

第三个参数是可选的"最多换几次"。再提醒一次：**它返回新字符串，不改原字符串。**

### `find()` 和 `in`：找一找在不在

```python
text = "hello world"

print(text.find("world"))     # 6，找到了，返回起始索引
print(text.find("python"))    # -1，没找到
print(text.find("o"))         # 4，有多个时返回第一个的下标

print("world" in text)        # True
print("python" in text)       # False
```

- `find()` 返回子串第一次出现的**索引**，找不到返回 `-1`。
- `in` 直接返回 `True` / `False`，问的是"在不在里面"。

如果只想知道"有没有"，用 `in` 更直白；如果还想知道"在哪个位置"，才用 `find()`。上一章 `for ch in word` 里的 `in` 也是它——一个是"挨个取出来"，一个是"查在不在里面"，长得很像，作用不同。

!!! tip "判断在不在，优先用 `in`"
    `if "Python" in text:` 比 `if text.find("Python") != -1:` 好读得多，也不容易写错。`find()` 留给"需要位置"的场合。

## f-string：再进一步

第 02 篇你已经见过 f-string 的基本款了：引号前加 `f`，花括号里塞变量或表达式。

```python
name = "Kernel"
score = 95.5

print(f"{name} 考了 {score} 分")       # Kernel 考了 95.5 分
print(f"两科加起来：{score + 4.5}")     # 两科加起来：100.0
```

今天再补几个常用的格式小开关，都在花括号里的冒号后面写：

| 写法 | 效果 | 例子 | 结果 |
| ------------- | ------------------ | ----------------- | -------------- |
| `:.2f` | 保留两位小数 | `f"{score:.2f}"` | `95.50` |
| `:>10` | 右对齐，总宽 10 | `f"[{name:>10}]"` | `[    Kernel]` |
| `:<10` | 左对齐，总宽 10 | `f"[{name:<10}]"` | `[Kernel    ]` |
| `:^10` | 居中，总宽 10 | `f"[{name:^10}]"` | `[  Kernel  ]` |
| `:05d` | 补零到 5 位 | `f"{5:05d}"` | `00005` |
| `:%` | 显示成百分比 | `f"{0.256:.1%}"` | `25.6%` |
| `:,` | 千位分隔符 | `f"{1234567:,}"` | `1,234,567` |

对齐那几个在做表格、打小票的时候特别有用，可以让一列数字整整齐齐。

还有个小彩蛋：在花括号里写 `变量 =`，它会把"变量名 = 值"一起打出来，调试的时候很省事：

```python
print(f"{score = }")    # score = 95.5
```

格式开关不用背，记住"冒号后面能加格式"，用到了回来查这张表就行。

## 转义字符：`\n` 和 `\t`

有些字符没法直接敲进字符串里，比如"换行"。这时候用**反斜杠 `\`** 开头的转义字符：

```python
print("第一行\n第二行")
print("姓名\t年龄")
```

```text
第一行
第二行
姓名	年龄
```

| 写法 | 意思 |
| ------ | ---------------- |
| `\n` | 换行（newline） |
| `\t` | 制表符（Tab），用来隔开一列 |
| `\\` | 一个真正的反斜杠 |
| `\"` | 一个双引号 |
| `\'` | 一个单引号 |

为什么引号也要转义？因为字符串本身就是用引号包起来的，你在双引号字符串里再直接写一个双引号，Python 会以为字符串提前结束了：

```python
print("他说："你好"")     # SyntaxError: invalid syntax
```

正确写法是用 `\"`，或者**外面用单引号、里面用双引号**：

```python
print("他说：\"你好\"")    # 他说："你好"
print('他说："你好"')      # 他说："你好"
```

反斜杠本身也是特殊字符，想打一个真正的反斜杠，得写两个 `\\`：

```python
print("路径：C:\\Users\\name")    # 路径：C:\Users\name
```

## `r"..."` 原始字符串：反斜杠原样输出

写 Windows 路径的时候，上面的双反斜杠能写到人崩溃。看一个更坑的例子：

```python
print("C:\new\test")
```

你以为会输出 `C:\new\test`，实际输出：

```text
C:
ew	est
```

因为 `\n` 变成了换行，`\t` 变成了制表符。更惨的是 `"C:\Users\name"` 会直接报错：

```text
SyntaxError: (unicode error) 'unicodeescape' codec can't decode bytes in position 2-3: truncated \UXXXXXXXX escape
```

翻译：`\U` 后面应该跟一串编码数字，你这儿怎么是 `sers`？

解决办法：在引号前面加个 `r`。`r` 代表 raw（原始），**原始字符串里的反斜杠不再是转义符，全部原样保留**：

```python
print(r"第一行\n第二行")          # 第一行\n第二行
print(r"C:\Users\name\Desktop")   # C:\Users\name\Desktop
```

以后写路径、写正则表达式（后面会讲），只要看到满屏反斜杠，就给它前面加个 `r`。

!!! warning "原始字符串不能以单个反斜杠结尾"
    `r"C:\Users\"` 会报错，因为最后一个反斜杠把结尾的引号"转义"了，字符串没有收尾。要么删掉末尾反斜杠，要么用普通字符串写 `"C:\\Users\\"`。

## 这一章的报错速查

| 报错 | 人话翻译 | 怎么犯的 |
| ---------------------------------------------------------------- | ------------------------------ | ------------------------------------ |
| `IndexError: string index out of range` | 下标越界，没这节车厢 | `word[6]`、`word[-7]` |
| `TypeError: 'str' object does not support item assignment` | 字符串不能原地改 | `word[0] = "J"` |
| `TypeError: sequence item 0: expected str instance, int found` | `join` 只认字符串 | `",".join([1, 2, 3])` |
| `TypeError: can only concatenate str (not "int") to str` | 字符串只能拼字符串 | `"18" + 1`，老熟人 |
| `AttributeError: 'str' object has no attribute 'stirp'. Did you mean: 'strip'?` | 字符串没这个方法 | 方法名拼错了，`strip` 写成 `stirp` |
| `SyntaxError: unterminated string literal` | 字符串没闭合 | 引号只写了一半 |
| `SyntaxError: (unicode error) 'unicodeescape' codec can't decode bytes...` | Windows 路径里的反斜杠被当成转义了 | `"C:\Users\name"`，忘了加 `r` 或写双反斜杠 |

看报错的老规矩还是那句：**从最后一行往上读。** 最后一行告诉你什么病，往上两行告诉你在哪一行犯的。

## 这一章的任务

写一个 `word_tool.py`，输入一句话，把它从头到脚分析一遍——长度、首尾字、倒序、前五个字、有没有 `Python`、拆成单词再粘回去：

```python
text = input("输入一句话：").strip()

if not text:
    print("你什么都没输入")
else:
    print("=" * 30)
    print(f"原句：{text}")
    print(f"长度：{len(text)}")
    print(f"第一个字：{text[0]}")
    print(f"最后一个字：{text[-1]}")
    print(f"倒过来：{text[::-1]}")
    print(f"前五个字：{text[:5]}")
    print(f"有 Python 吗？{'Python' in text}")
    words = text.split()
    print(f"单词列表：{words}")
    print(f"用短横线连起来：{'-'.join(words)}")
    print("=" * 30)
```

输入 `I love Python`（前后不小心多敲了两个空格也没事），跑出来是这样：

```text
==============================
原句：I love Python
长度：13
第一个字：I
最后一个字：n
倒过来：nohtyP evol I
前五个字：I lov
有 Python 吗？True
单词列表：['I', 'love', 'Python']
用短横线连起来：I-love-Python
==============================
```

这一小段把索引、切片、`len()`、`in`、`strip()`、`split()`、`join()`、f-string 全串起来了。

然后做三个实验，一个都别跳过：

1. 在 Python Console 里依次跑 `word = "Python"`、`word[0] = "J"`、`word[6]`，分别看 `TypeError` 和 `IndexError` 长什么样。
2. 在任务里故意把 `input(...)` 后面的 `.strip()` 删掉，输入时在开头加两个空格，看看"第一个字"和"原句"变成什么样；再把 `if not text:` 那层判断删掉，直接回车，看 `IndexError` 是怎么找上门的。
3. 分别跑 `print("C:\new\test")`、`print(r"C:\new\test")`、`print("C:\\new\\test")`，对比三种写法的输出，体会转义和原始字符串的差别。

做完这三个，字符串这关就算过了：**能取、能切、能查、能换，还知道它哪些能改哪些不能改。** 下一篇，我们认识字符串的亲兄弟——列表。

卡住了照旧，截图发给豆包，把整段报错贴进去。

<a class="md-button md-button--primary" href="/basics/lists">下一篇：列表与元组</a>

![讨要token](../assets/meme/start/讨要token.webp){ width= "360" }