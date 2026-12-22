# 条件判断：让程序自己拿主意

上一篇结尾，奶茶计算器打印了最后一行 `刚好花完吗？False`。它已经会替你判断了——但只会把结果摆在那儿，接下来干什么，还得你自己看着办。

如果钱不够，它照样把"能买：0 杯"算得明明白白，不会拦你一句。**能不能让程序自己看情况，走不同的路？** 能，这一篇就是干这个的。

生活里你每天都在写 `if`：出门前看一眼天气，"如果下雨，就带伞；否则，戴帽子"；走到路口，"如果绿灯，就过马路；如果是红灯，就等一等"。程序也是一样，**条件成立走这边，不成立走那边**，这就是条件判断。

## `if`：如果……就……

先看最简单的：

```python
age = 20
if age >= 18:
    print("我已滿18歲，進入！")
```

读作：**如果 `age >= 18` 成立，就执行下面缩进的那句话。** 括号里的条件就是上一篇学的比较表达式，算出来是 `True` 或 `False`。

把年龄改成 `15` 再跑一次：

```python
age = 15
if age >= 18:
    print("你已滿18歲，歡迎光臨pyisland站點")
print("未成年禁止進入此站點")
```

输出只有：

```text
未成年禁止進入此站點
```

条件不成立时，`if` 下面缩进的那一块会被**整块跳过**，程序直接跳到和 `if` 对齐的下一行继续跑。注意最后那句 `print` 没有缩进，它不归 `if` 管，所以永远会执行。

`if` 的模板长这样：

```text
if 条件:
    条件成立时做的事
```

这里有两个硬性规定，新手十有八九会在这里翻车：

1. **条件后面必须有英文冒号 `:`**。
2. **下一行必须缩进**，一般用 4 个空格。

## 冒号和缩进是语法，不是排版

在 C、Java 里，代码块用一对大括号 `{ }` 包起来；Python 不玩那套，它**用缩进认范围**。

```python
if True:
    print("第一句在 if 里面")
    print("第二句也在 if 里面")
print("这句缩进没了，跟 if 平起平坐，不归它管")
```

`if True:` 下面两行都缩进了 4 个空格，所以都归 `if` 管；最后一行缩进没了，`if` 的管辖范围到此结束。

这就是为什么 Python 的代码看着像排版过——**那些空格不是给人看的，是给解释器看的。** 缩进错了，程序认错了范围，轻则结果不对，重则直接罢工：

```python
if True:
print("我忘了缩进")        # IndentationError: expected an indented block after 'if' statement on line 1
```

```python
if True
    print("我忘了冒号")    # SyntaxError: expected ':'
```

```python
if True：
    print("我用了中文冒号") # SyntaxError: invalid character '：' (U+FF1A)
```

三个保命习惯：

- **写完 `if 条件` 先敲冒号，再回车**，PyCharm 会自动帮你缩进。
- **一个文件里统一用 4 个空格**，别一会儿 2 个一会儿 4 个。
- **Tab 和空格不要混用**，它们长得一样，混着混着就蹦 `TabError`，盯着屏幕看半天也找不出哪不一样。

!!! warning "同一条路上的缩进必须对齐"
    同一个 `if` 下面的几句要缩进一样的格数；不同层的代码差 4 个空格。如果缩进对不齐，Python 会甩你一个 `IndentationError: unindent does not match any outer indentation level`，翻译过来就是"你这队站得歪七扭八"。

## `else`：否则

只有"如果"，没有"否则"，很多事说不完整。`else` 就是那个"否则"：

```python
age = int(input("你几岁？"))
if age >= 18:
    print("成年了，可以自己刷身份证进网吧了")
else:
    print("未成年，回家写作业")
```

`else` 后面**不写条件**，只写冒号。它和 `if` 是一对：条件成立走上面那块，不成立走下面那块，**二选一，必走一条**。

输入 `20`，输出"成年了"；输入 `15`，输出"未成年"。改一个数字跑两次，你就能看见程序第一次"分岔"。

## `elif`：不然……如果……

两个分支不够用的时候，就该 `elif` 出场了。它是 `else if` 的缩写，意思是"否则的话，再看看这个条件"：

```python
score = int(input("考了多少分？"))

if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
elif score >= 60:
    grade = "C"
else:
    grade = "D"

print(f"等级：{grade}")
```

规则只有一条：**从上往下挨个检查，谁先成立就执行谁，后面的全都不看了。**

所以第二个 `elif score >= 80` 背后其实藏着一个前提：能走到这一步，说明 `score >= 90` 已经不成立了，也就是分数肯定在 90 以下。它管的是 `80 <= score < 90` 这个区间。

这就带出一个新手最常踩的坑：**`elif` 的顺序不能乱。**

```python
score = 95

if score >= 80:
    grade = "B"
elif score >= 90:
    grade = "A"
else:
    grade = "C"

print(grade)    # B，95 分也被分到了 B
```

95 分第一关就被 `score >= 80` 拦下了，压根走不到 `score >= 90`。**写多个 `elif` 时，问问自己：从宽到严，还是从严到宽？** 上面这种分级，一定要从严到宽。

Python 里没有 `else if` 这种两截的写法，中间不能有空格，也不能换行拆开，老老实实写 `elif`：

```python
if score >= 90:
    pass
else if score >= 80:    # SyntaxError: expected ':'，Python 看到 else 就等着冒号了
    pass
```

（示例里的 `pass` 是"什么都不做"的占位语句，现在不用管它，知道 `else if` 这么写会报错就行。）

## 嵌套 `if`：判断里面再套判断

条件里还能再放条件，就像进门先过大门，再过安检门：

```python
age = int(input("年龄："))
has_ticket = input("有票吗？（y/n）")

if age >= 18:
    if has_ticket == "y":
        print("欢迎入场")
    else:
        print("请先去买票")
else:
    print("未满 18 岁，不能入场")
```

每往里缩进一层，就多 4 个空格；每退出一层，管辖范围也就退出一层。上面这段的走法是：

- 先看年龄，不满 18 直接拒绝；
- 满了 18，再进去看有没有票，有票放行，没票去买。

能跑，但**嵌套别超过三层**。缩进越深，代码越往右跑，读到后面你都忘了自己在哪个条件里。很多嵌套可以用上一篇的 `and` / `or` 拍平：

```python
if age >= 18 and has_ticket == "y":
    print("欢迎入场")
else:
    print("年龄不够或者没票，不能入场")
```

功能差不多，但一眼就能看懂。**能用 `and` 串起来，就别往里套。**

## 条件不一定非得是比较

`if` 后面不一定非要写 `>=`、`==` 这些比较。上一篇讲过，**任何值都能判真假：零、空、`None`、`False` 算假，其余都算真。**

```python
name = input("名字：")

if name:
    print(f"欢迎，{name}")
else:
    print("你还没填名字")
```

用户直接回车，`name` 是空字符串 `""`，算假，走 `else`；只要输了字，哪怕输的是 `"0"`，也是非空字符串，算真，走 `if`。

把常见的假值拎出来认个脸：

```python
print(bool(0))        # False
print(bool(0.0))      # False
print(bool(""))       # False
print(bool([]))       # False，空列表（第 07 篇讲）
print(bool({}))       # False，空字典（第 08 篇讲）
print(bool(None))     # False
print(bool("0"))      # True，非空字符串
print(bool("False"))  # True，非空字符串
```

可以理解成"空手算假"：钱包里没钱、杯子是空的、一句话没说、`None` 是"啥也没有"——这些都算假；只要手里有东西，哪怕是一张写着"0"的纸，也算真。

!!! tip "什么时候直接写 `if name:`，什么时候写 `if age >= 18:`"
    - 想判断"**有没有**"：直接 `if name:`、`if items:`，简洁又地道。
    - 想判断"**是不是某个具体值**"：老老实实写 `if age == 0:`、`if left == 0:`，别偷懒写成 `if not age:`，不然 `0` 和 `None` 就分不清了。

## `==` 和 `is`：现在点到为止

上一篇学比较的时候，你是不是在报错信息里瞄见过 `is`？它也是问一句，但问的东西不一样：

- `==` 问的是：**值一样吗？**
- `is` 问的是：**是不是同一个东西？**

打个比方：你和室友各拿一张 100 元钞票。问"你俩的钱面额一样吗？"——`==`，答案是"一样"；问"你俩拿的是不是同一张钞票？"——`is`，答案是"不是"。

```python
a = input("第一个词：")   # 输入 pyisland
b = input("第二个词：")   # 也输入 pyisland

print(a == b)    # True，内容一模一样
print(a is b)    # False，两次输入是两个不同的字符串对象
```

所以别拿 `is` 去比较数字、字符串，它比的是"是不是同一个对象"，不是"内容像不像"。**日常判断相等，一律用 `==`。**

那 `is` 什么时候用？目前你只需要记住一个固定搭配——**判断 `None`**：

```python
result = None

if result is None:
    print("还没有结果")
```

`None` 是全局唯一的一个"空"，判断它是不是 `None` 时，Python 圈子的习惯写法就是 `is None` / `is not None`。至于"两个变量什么时候会指向同一个对象"这种底层的事，等第 07 篇讲列表和可变对象时再展开，现在点到为止。

## 这一章的报错速查

| 报错 | 人话翻译 | 怎么犯的 |
| ------------------------------------------------ | -------------------------- | ---------------------------------------- |
| `SyntaxError: expected ':'` | 条件后面少了冒号 | `if age >= 18` 忘了写 `:`；写成了 `else if` |
| `SyntaxError: invalid character '：' (U+FF1A)` | 你用的是中文冒号 | 输入法没切英文 |
| `SyntaxError: invalid syntax` | 语法不合法 | `if` 的条件里把 `==` 写成了 `=`（新版还会补一句 "Maybe you meant '=='?"） |
| `IndentationError: expected an indented block after 'if' statement on line 1` | `if` 下面该缩进没缩进 | 下一行顶格写了 |
| `IndentationError: unexpected indent` | 没人让你缩进你缩进了 | 没有 `if` 却凭空空了一截；或者缩进多了 |
| `TabError: inconsistent use of tabs and spaces in indentation` | Tab 和空格混着用了 | 从别处复制来的代码缩进不统一 |
| `TypeError: '>=' not supported between instances of 'str' and 'int'` | 字符串和数字没法比大小 | `input()` 忘了包 `int()` |

看报错的老规矩还是那句：**从最后一行往上读。** 最后一行告诉你什么病，往上两行告诉你在哪一行犯的。

## 这一章的任务

把上一篇的 `milk_tea.py` 升级成 `milk_tea_v2.py`，让它不光会算，还会**看情况说话**：

```python
money = int(input("你有多少元（整数）？"))
price = int(input("奶茶一杯多少元？"))

if price <= 0:
    print("单价必须大于 0，奶茶店没这种好事")
elif money < price:
    print("钱不够，先喝杯白开水冷静一下")
else:
    count = money // price
    left = money % price

    print("=" * 24)
    print(f"能买：{count} 杯")
    print(f"剩下：{left} 元")

    if left == 0:
        print("刚好花完，一杯不剩")
    elif left < price // 2:
        print("剩得不多，要不要加个小料？")
    else:
        print("还剩不少，明天还能再来一杯")
    print("=" * 24)
```

输入 `50` 和 `12`，跑出来是这样：

```text
========================
能买：4 杯
剩下：2 元
剩得不多，要不要加个小料？
========================
```

这段代码里，外层 `if / elif / else` 管"能不能买"，`else` 里面又套了一层 `if / elif / else` 管"剩下的钱怎么评价"——上一篇的 `//`、`%`、比较运算，和这一篇的 `if` 全串起来了。

然后做三个实验，一个都别跳过：

1. 分别输入 `50` 和 `12`、`5` 和 `12`、`50` 和 `0`，看看三种不同的分支各走了一次；输入 `36` 和 `12`，看看"刚好花完"那一句。
2. 把等级示例里的 `elif score >= 80` 和 `elif score >= 90` 调换顺序，输入 `95` 跑一次，亲眼看看 95 分是怎么变成 B 的。
3. 故意犯三次错：删掉 `if` 后面的冒号、删掉下一行的缩进、把冒号打成中文的 `：`，各跑一次，认一认这三种报错长什么样。

做完这三个，你的程序就真正有了"拿主意"的能力：**不再是按部就班从头跑到尾，而是能根据情况选路走。** 接下来只要再给它"重复干活"的本事，一个正经程序该有的骨架就齐了。

卡住了照旧，截图发给豆包，把整段报错贴进去。

<a class="md-button md-button--primary" href="/basics/loops">下一篇：循环</a>

![讨要token](../assets/meme/start/讨要token.webp){ width= "360" }