# 循环：把重复劳动交给电脑

上一篇，奶茶计算器已经能看情况走不同的分支了。但它一次只能算一轮：想算十个人的零花钱，就得手动跑十次。

**能不能让它自己重复干活？** 比如打印 1 到 100，或者一直问一直问，直到你答对为止。

人干重复的事，靠的是"再来一遍"；程序干重复的事，靠的是**循环**。生活里到处都是循环：操场上跑十圈，只要没跑完就接着跑；洗衣机转到衣服干净为止；游戏里"还有怪物就继续打"。这一篇，就是把"再来一遍"教给 Python。

## 先看一眼痛点

想打印 1 到 5，不靠循环是这么写的：

```python
print(1)
print(2)
print(3)
print(4)
print(5)
```

五行还行。那 1 到 100 呢？一万呢？复制粘贴一百行代码，不叫编程，叫苦力。

循环的写法，核心就一句：**把要做的事写一遍，让 Python 重复执行它。**

## `while`：只要条件成立，就一直转

`while` 和上一篇的 `if` 长得很像，都有一个条件、一个冒号、一块缩进。区别在于：**`if` 只做一次，`while` 会做完再回来问一遍。**

```python
count = 1
while count <= 5:
    print(f"第 {count} 圈")
    count += 1

print("跑完了")
```

输出：

```text
第 1 圈
第 2 圈
第 3 圈
第 4 圈
第 5 圈
跑完了
```

它的走法是这样的：

1. 先看条件 `count <= 5` 成立不成立；
2. 成立，就执行缩进里的循环体；
3. 循环体里 `count += 1` 把 `count` 变大，然后**回到第 1 步，再问一遍条件**；
4. 直到 `count` 变成 6，条件不成立，跳出循环，执行下面不缩进的 `print("跑完了")`。

和 `if` 一样，冒号和 4 个空格缩进一个都不能少，它们决定"哪些句子归循环管"。

!!! warning "写 while 之前先回答三个问题"
    1. **初始值在哪？**（这里 `count = 1`）
    2. **条件是什么？**（`count <= 5`）
    3. **谁让条件最后变假？**（`count += 1`）

    第三个问题答不上来，八成就要死循环了。

## 死循环和 `Ctrl + C` 止损

如果把让 `count` 变大的那行删掉：

```python
count = 1
while count <= 5:
    print(f"第 {count} 圈")
```

`count` 永远是 1，条件永远成立，于是屏幕开始疯狂刷"第 1 圈"——这就是**死循环**。

死循环不是电脑坏了，是它太听话了。让它停下来的办法：

- **在终端里跑**：按 `Ctrl + C`，程序会被强行中断，屏幕上会出现一个 `KeyboardInterrupt`。
- **在 PyCharm 里跑**：点 Run 面板左侧的红色方块（Stop 按钮），或者按 `Ctrl + F2`。
- 实在不行，关掉运行窗口/重启解释器，下次记得先检查"谁让条件变假"。

`KeyboardInterrupt` 不是 bug，是你亲手的"紧急刹车"，看到它别慌。

## `for` 加 `range`：按次数转

`while` 适合"**不知道要转几次，只知道什么时候停**"的场景。如果一开始就知道"跑 5 圈"，Python 有个更顺手的写法：

```python
for i in range(5):
    print(i)
```

```text
0
1
2
3
4
```

`for ... in ...` 读作："让 `i` 依次去取后面那一串数里的每一个，取一个执行一次循环体。"

这里最反直觉的一点：**`range(5)` 产生的是 0 到 4，不是 1 到 5。** 它遵循"**含头不含尾**"（左闭右开）：

- 从 0 开始；
- 到 5 之前停下。

`range` 有三种常见写法，排排坐认一下：

| 写法 | 依次产生的数字 | 说明 |
| ------------- | --------------------- | ---------------------- |
| `range(5)` | `0, 1, 2, 3, 4` | 只写一个数：从 0 开始，到它之前停 |
| `range(1, 6)` | `1, 2, 3, 4, 5` | 两个数：从第一个开始，到第二个之前停 |
| `range(1, 10, 2)` | `1, 3, 5, 7, 9` | 三个数：第三个是**步长**，每次加多少 |
| `range(10, 0, -2)` | `10, 8, 6, 4, 2` | 步长可以是负数，用来倒着数 |
| `range(0)` | 什么都没有 | 一次都不执行 |

想打印 1 到 100？右边要写 `101`：

```python
for i in range(1, 101):
    print(i)
```

**记住"含头不含尾"这五个字，能少写一半的 off-by-one bug（差一错误）。**

几个注意点：

- `range` 的参数必须是**整数**，写 `range(5.0)` 或 `range("5")` 都会报 `TypeError`。
- 步长**不能是 0**，`range(1, 10, 0)` 会报 `ValueError`——每次走 0 步，永远到不了头。

## `for` 不只数数：遍历字符串和列表

`range` 给的是一串数字，但 `for` 其实能"挨个取"任何一串东西。

**遍历字符串**，就是一个字一个字地拿出来：

```python
word = "Python"
for ch in word:
    print(ch, end="-")
```

```text
P-y-t-h-o-n-
```

**遍历列表**（中括号包起来、逗号隔开的一组东西，第 07 篇会细讲，现在先拿来用）：

```python
names = ["小明", "小红", "小刚"]
for name in names:
    print(f"你好，{name}")
```

```text
你好，小明
你好，小红
你好，小刚
```

每转一圈，`name` 就自动变成下一个名字。你不需要管有几个、下标是几，**`for` 会自己从头走到尾，走完就停。**

## 累加器：循环最常见的搭档

编程里有一个几乎天天见的组合：**循环 + 一个累加的变量**。比如算 1 加到 100：

```python
total = 0
for i in range(1, 101):
    total += i

print(total)    # 5050
```

思路很朴素：准备一个空钱包 `total = 0`，每转一圈就往里塞一个数，转完 100 圈，钱包里就是总和。

新手最容易犯的错，是把 `total = 0` 写进了循环里：

```python
for i in range(1, 101):
    total = 0          # 每圈都清零
    total += i
print(total)           # 100，不是 5050
```

每圈刚开始就把钱包清空，最后只剩下最后一圈的 100。**初始化要写在循环外面，累加要写在循环里面。**

## `break`：不想转了，直接散

跑步计划跑 10 圈，跑到第 3 圈突然下暴雨，你还会坚持跑完吗？不会，直接回家。

`break` 就是那个"直接回家"：**立刻结束整个循环，跳到循环后面的代码。**

```python
for i in range(1, 11):
    if i == 4:
        break
    print(i)

print("循环结束")
```

```text
1
2
3
循环结束
```

`i` 到 4 的时候碰到 `break`，后面 5 到 10 全都不管了，直接跳出循环。

它最常见的用法，是配合 `while True` 写"一直问，直到满足条件才停"：

```python
while True:
    answer = input("输入 exit 退出：")
    if answer == "exit":
        print("再见")
        break
    print(f"你输入了：{answer}")
```

`while True` 自己永远不会停，但循环体里的 `break` 会在你输入 `exit` 时喊停。**`while True` 不是错误写法，它是"先转着，等里面喊停"的标准姿势。**

## `continue`：这一圈不算，下一圈

还有一种情况：不是要回家，只是这一圈跳过。比如跑步跑到第 3 圈鞋带松了，系完鞋带，跳过这一圈，第 4 圈接着跑。

`continue` 就是"这一圈不算"：**跳过本次循环剩下的代码，直接开始下一次循环。**

```python
for i in range(1, 6):
    if i == 3:
        continue
    print(i)
```

```text
1
2
4
5
```

3 被跳过了，但循环没停，4 和 5 照常执行。

它常用来"过滤"：比如打印 1 到 10 里所有的奇数：

```python
for i in range(1, 11):
    if i % 2 == 0:
        continue
    print(i, end=" ")
```

```text
1 3 5 7 9 
```

`break` 和 `continue` 一句话分清：

| | `break` | `continue` |
| ---------- | ------------------------ | ------------------------ |
| 干什么 | 立刻结束整个循环 | 跳过本次，接着下一次 |
| 打个比方 | 直接回家，不跑了 | 这圈不算，下圈继续 |
| 循环还继续吗 | 不继续 | 继续 |

!!! warning "while 里用 continue 要小心"
    `while` 里的 `continue` 会跳回条件判断，**循环体里如果写在 `continue` 后面的那行恰好是计数器 `count += 1`，它就被跳过了**，条件永远不变，一眨眼就死循环。
    用 `continue` 的时候，先确认"让条件变假的那一步"没被跳过。

另外，`break` 和 `continue` 都只管**自己所在的那一层循环**。如果循环套着循环，`break` 只会跳出最里面那一层。

## `for...else`：循环正常跑完才执行的 `else`

Python 的循环还有一个别家语言没有的尾巴——`else`。第一次见的人都会以为它写错了：

```python
for i in range(3):
    print(i)
else:
    print("循环正常结束")
```

```text
0
1
2
循环正常结束
```

这个 `else` 不是 `if` 的 `else`，它归 `for` 管。规则就一句：

**循环如果没有被 `break` 打断、自己正常跑完了，就执行 `else`；中途被 `break` 打断，`else` 不执行。**

```python
for i in range(5):
    if i == 3:
        break
else:
    print("这句不会打印")

print("循环外")
```

```text
循环外
```

哪怕循环一次都没执行（比如 `for i in range(0):`），只要没人 `break`，它也算法正常"跑完"，`else` 照样执行。**`else` 只关心有没有被 `break` 打断。**

它最适合用来写"找东西"：找到了就 `break`，循环跑完还没找到，就走 `else`：

```python
names = ["小明", "小红", "小刚"]
target = "小红"

for name in names:
    if name == target:
        print(f"找到了：{name}")
        break
else:
    print("查无此人")
```

把 `target` 改成 `"小美"`，输出就变成了 `查无此人`。

!!! note "别把 `for...else` 当成“否则”"
    很多人第一次看会以为 `else` 是"循环没执行才走"，或者"条件不成立才走"。都不是。
    它的准确意思是："**没被 break，就执行我。**"
    `while` 也能这么配一个 `else`，规则一模一样，只是平时很少见。

## 这一章的报错速查

| 报错 | 人话翻译 | 怎么犯的 |
| ------------------------------------------------ | -------------------------- | ---------------------------------------- |
| `SyntaxError: expected ':'` | 循环条件后面少了冒号 | `while count <= 5`、`for i in range(5)` 忘了 `:` |
| `IndentationError: expected an indented block after 'for' statement on line 1` | 循环下面该缩进没缩进 | 循环体顶格写了 |
| `SyntaxError: 'break' outside loop` | `break` 写在了循环外面 | 没包在 `for` / `while` 里 |
| `SyntaxError: 'continue' not properly in loop` | `continue` 写在了循环外面 | 同上 |
| `TypeError: 'str' object cannot be interpreted as an integer` | `range` 要整数，你给了字符串 | `range("5")`、`range(1, "10")` |
| `TypeError: 'float' object cannot be interpreted as an integer` | `range` 不认小数 | `range(3.5)` |
| `ValueError: range() arg 3 must not be zero` | 步长不能是 0 | `range(1, 10, 0)` |
| `KeyboardInterrupt` | 你按了 `Ctrl + C` 紧急刹车 | 死循环时手动止损，不是 bug |

看报错的老规矩还是那句：**从最后一行往上读。** 最后一行告诉你什么病，往上两行告诉你在哪一行犯的。

## 这一章的任务

写一个 `guess.py`，做一个猜数字游戏：心里想着一个固定的数字 `42`，让玩家一直猜，猜到为止，顺便统计猜了几次：

```python
secret = 42
tries = 0

while True:
    guess = int(input("猜一个 1~100 的整数："))
    tries += 1

    if guess > secret:
        print("大了，往小猜")
    elif guess < secret:
        print("小了，往大猜")
    else:
        print(f"猜对了！答案就是 {secret}，你一共猜了 {tries} 次")
        break

print("游戏结束")
```

跑起来大概是这样：

```text
猜一个 1~100 的整数：50
大了，往小猜
猜一个 1~100 的整数：25
小了，往大猜
猜一个 1~100 的整数：42
猜对了！答案就是 42，你一共猜了 3 次
游戏结束
```

这一小段把前几篇的东西全用上了：`input()`、`int()`、`while True`、`+=`、`if / elif / else`、`break`、f-string。

然后做三个实验，一个都别跳过：

1. 把 `while True:` 改成 `while tries < 5:`，在循环后面接一个 `else:` 打印 `5 次机会用完了，答案是 42`。先故意 5 次都猜不中，看 `else` 执行；再猜中一次触发 `break`，看 `else` 不执行。
2. 用 `for` 循环算 1 到 100 里所有偶数的和，验证结果是 `2550`；再写一个 `for` 加 `continue`，打印 1 到 30 里能被 3 整除但不能被 5 整除的数。
3. 故意写一个死循环 `while True: print("停不下来")`，分别用 `Ctrl + C` 或 PyCharm 的红色停止按钮把它停下来，认一认 `KeyboardInterrupt` 长什么样。

做完这三个，你已经能让计算机替你干重复劳动了：**会判断、会重复，程序终于像台机器了。** 下一篇，我们把程序里最常见的数据——字符串，从头到尾摸一遍。

卡住了照旧，截图发给豆包，把整段报错贴进去。

<a class="md-button md-button--primary" href="/basics/strings">下一篇：字符串</a>

![讨要token](../assets/meme/start/讨要token.webp){ width= "360" }