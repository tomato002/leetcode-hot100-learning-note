# Python 刷题常用数据结构速查

> 只记录 Hot 100 里真正会用到的操作：怎么创建、增删改查、什么时候用、容易踩什么坑。
> Python 刷题里的「数组」基本都用 `list`，不需要 `array` 模块。

## 0. 先解释 `seen: dict[int, int] = {}`

```python
seen: dict[int, int] = {}
```

| 部分 | 含义 |
| --- | --- |
| `seen` | 变量名 |
| `: dict[int, int]` | 类型注解：key 是 `int`，value 也是 `int` |
| `= {}` | 真正创建的空字典 |

要点：

- 类型注解**不影响运行**，只给读代码的人、IDE、mypy/pyright 看。写成 `seen = {}` 运行结果一样。
- 对空容器加注解，好处是让 IDE 知道里面准备放什么类型，补全和类型提示更准。
- `{}` 永远是空 **dict**；空集合必须写 `set()`。
- 你的报错大概率不是「没写类型」，而是容器用错了：
  - `a = []` 然后 `a[key]`：list 下标必须是整数。
  - `a = {}` 然后 `a.add(x)`：dict 没有 `add`，应该用 `set()`。
  - `a = set()` 然后 `a[key]`：set 不能用下标。
  - `a[key] += 1` 但 key 不存在：`KeyError`，用 `a.get(key, 0) + 1` 或 `defaultdict(int)`。

其他常见注解：

```python
nums: list[int] = []
grid: list[list[int]] = []
seen: set[int] = set()
cache: dict[tuple[int, int], int] = {}
node: ListNode | None = None
```

## 1. list —— 数组 / 栈 / 结果集

```python
a = []
a = [0] * n
a = [[0] * m for _ in range(n)]   # 二维：不要写 [[0] * m] * n

a.append(x)
a.pop()                           # 弹出末尾，O(1)
a.pop(i)
a.insert(i, x)
a.remove(x)                       # 删除第一个值为 x 的元素，O(n)

a[i]
a[i:j]
a[::-1]
len(a)
x in a                            # O(n)

a.sort()
a.sort(reverse=True)
a.sort(key=lambda x: x[0])
a.reverse()
```

- **用**：顺序存储、栈、收集结果、二维网格、排序。
- **坑**：
  - `[[0] * m] * n` 的 n 行是同一个 list，改一行会影响所有行。
  - `pop(0)`、`insert(0, x)` 是 O(n)；频繁操作两端用 `deque`。
  - list 不能做 dict 的 key 或 set 的元素（unhashable）。

## 2. tuple —— 不可变、可哈希

```python
t = (1, 2)
x, y = t
t[0]
```

- **用**：多返回值、堆里的优先级 `(dist, node)`、dict/set 的 key（例如坐标 `(r, c)`）。
- **坑**：不可修改；单元素元组要写 `(1,)`；作为 key 时元素必须都可哈希。

## 3. dict —— 哈希表

```python
d = {}
d[key] = value
d[key]                            # key 不存在 -> KeyError
d.get(key, default)
key in d
del d[key]
d.pop(key, default)
d.keys()
d.values()
d.items()

for k, v in d.items():
    ...
```

计数两种写法：

```python
freq[x] = freq.get(x, 0) + 1

from collections import defaultdict
freq = defaultdict(int)
freq[x] += 1
```

```python
from collections import Counter
cnt = Counter(nums)
cnt[x] += 1
cnt.most_common(k)
```

- **用**：两数之和、前缀和计数、分组、缓存、频率统计。
- **坑**：
  - key 必须可哈希；`list`、`dict`、`set` 不能做 key，可换成 `tuple` 或排序后的字符串。
  - 直接 `d[key] += 1` 前要确认 key 存在，否则用 `get` / `defaultdict`。

## 4. set —— 去重、O(1) 查找

```python
s = set()                         # 空集合，不能写 {}
s.add(x)
s.remove(x)                       # 不存在 -> KeyError
s.discard(x)                      # 不存在也不报错
x in s                            # 平均 O(1)
len(s)

s1 | s2                           # 并集
s1 & s2                           # 交集
s1 - s2                           # 差集
```

- **用**：去重、visited、字符集合、判断是否出现过。
- **坑**：`{}` 是空字典；元素必须可哈希。

## 5. str —— 字符串

```python
s[i]
s[i:j]
len(s)
s.split(sep)
sep.join(parts)
s.find(sub)
s.count(sub)
s.replace(a, b)
ord(ch)
chr(n)
```

- **用**：滑动窗口、字符计数、回文、拼接结果。
- **坑**：
  - 字符串不可变；循环里 `s += ch` 可能退化成 O(n²)，改成 `parts.append(ch)` 最后 `"".join(parts)`。
  - `s[i]` 返回的是长度为 1 的字符串。

## 6. deque —— 双端队列

```python
from collections import deque

q = deque()
q.append(x)
q.appendleft(x)
q.pop()
q.popleft()
q[0]
q[-1]
len(q)
```

- **用**：BFS、滑动窗口最大值（单调队列）、需要频繁操作两端。
- **坑**：随机下标访问是 O(n)；不要用 `list.pop(0)` 模拟队列。

## 7. heapq —— 堆（默认小顶堆）

```python
import heapq

h = []
heapq.heappush(h, x)
heapq.heappop(h)
heapq.heapify(a)
h[0]                              # 最小值

heapq.nlargest(k, a)
heapq.nsmallest(k, a)
```

大顶堆存相反数：

```python
heapq.heappush(h, -x)
top = -heapq.heappop(h)
```

元组优先级：

```python
heapq.heappush(h, (dist, i, node))   # 值相同就比较 i，避免比较 node
```

- **用**：第 K 大/高频、合并 K 个链表、Dijkstra、数据流中位数。
- **坑**：只有小顶堆；`heappush` / `heappop` 是 O(log n)；不要随意索引 `h[1]`。

## 8. 栈 —— 直接用 list

```python
st = []
st.append(x)
st.pop()
st[-1]
if st:                            # pop 前判空
    ...
```

- **用**：括号匹配、单调栈、迭代 DFS、表达式求值。
- **坑**：空栈 `pop()` 会报错。

## 9. 链表 ListNode

```python
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
```

遍历：

```python
cur = head
while cur:
    ...
    cur = cur.next
```

哑结点（头节点可能变化时必用）：

```python
dummy = ListNode()
tail = dummy
...
return dummy.next
```

插入 / 删除：

```python
node.next = ListNode(x)           # 插入
prev.next = prev.next.next        # 删除
```

- **用**：反转、合并、删除倒数第 N 个、快慢指针、LRU。
- **坑**：改 `next` 前先保存 `nxt = cur.next`；删除/插入头节点时用 dummy。

## 10. 二叉树 TreeNode

```python
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
```

DFS：

```python
def dfs(node):
    if node is None:
        return ...
    left = dfs(node.left)
    right = dfs(node.right)
    ...
```

BFS / 层序：

```python
from collections import deque

q = deque([root] if root else [])
while q:
    for _ in range(len(q)):       # 一次处理一层
        node = q.popleft()
        if node.left:
            q.append(node.left)
        if node.right:
            q.append(node.right)
```

- **用**：遍历、深度/直径、路径和、BST、层序、最近公共祖先。
- **坑**：先处理空节点；递归想清楚「返回值、终止条件、单层逻辑」；层序要用 `len(q)` 分层。

## 11. 常用小工具

```python
enumerate(a)
zip(a, b)
sorted(a, key=lambda x: x[0])
sum(a)
min(a)
max(a)
any(cond)
all(cond)
float("inf")
```

有序数组二分：

```python
from bisect import bisect_left, bisect_right

bisect_left(a, x)     # 第一个 >= x 的下标
bisect_right(a, x)    # 第一个 > x 的下标
```

- **用**：`bisect_left` 适合插入位置、LIS 的 tails 数组。

## 12. 复杂度速查

| 容器 / 操作 | 复杂度 |
| --- | --- |
| `list.append` / `list.pop()` | O(1) |
| `list.insert(0, x)` / `list.pop(0)` | O(n) |
| `x in list` | O(n) |
| `dict` / `set` 的查找、插入、删除 | 平均 O(1) |
| `deque.append` / `deque.popleft` | O(1) |
| `deque` 随机下标 | O(n) |
| `heapq.heappush` / `heappop` | O(log n) |
| `heapq` 取堆顶 `h[0]` | O(1) |
| `bisect_left` / `bisect_right` | O(log n) |

## 13. 刷题最常踩的坑

1. 二维初始化写成 `[[0] * m] * n`，所有行共享同一个 list。
2. 空集合写成 `{}`，实际得到的是空字典。
3. 用 `list` 当 dict 的 key，报 unhashable。
4. `d[key] += 1` 时 key 不存在，报 `KeyError`。
5. 用 `list.pop(0)` 当队列，复杂度 O(n)。
6. 循环里拼接字符串，复杂度退化。
7. 以为 `heapq` 是大顶堆，实际是小顶堆。
8. `b = a` 只是别名，改 `b` 会影响 `a`；要复制用 `a[:]` 或 `a.copy()`。
9. 一边遍历 list 一边删除元素，导致漏项。
