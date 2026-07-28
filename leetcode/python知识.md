1 在python中，append函数和pop函数就相当于其它语言中的push函数和pop函数，python中没有push函数。  

2 可以通过pop(0)实现队列头元素的删除，配合append函数实现队列

3 设计26位字符的id card，记录每个字母出现的次数：ord(p[i]) - 97(这个仅用于小写字母，26位的数组),这个card要求全部一致，如果要求包含这么多字母，多的没关系呢？

4 关于堆（最小树）的使用，可以用于记录目前位置的最小值，在成员发生变动时，不用大规模地重新计算。

5 性能上，list 的 in 是O(n)，而set和dict的in是O(1)

6 
```python

    from collections import Counter, defaultdict
    s = "anfandfakjfdi"
    need = Counter(s)
    window = defaultdict(int)
```
Counter 是dict的子类，专门用于计数，可用于字符串，列表。
```python
from collections import Counter

c = Counter("abracadabra")

# 获取计数（不存在返回0，不会报错）
print(c['a'])      # 5
print(c['z'])      # 0  ← 这是Counter特有的，普通dict会报KeyError

# 获取出现最多的n个元素
print(c.most_common(2))  # [('a', 5), ('b', 2)]

# 获取所有元素（返回迭代器）
print(list(c.elements()))  # ['a','a','a','a','a','b','b','r','r','c','d']

# 更新计数
c.update("abc")  # 再添加几个字符
print(c['a'])    # 6

# 减法操作
c.subtract("a")  # 减1
print(c['a'])    # 5

# 数学运算
c1 = Counter(a=3, b=1)
c2 = Counter(a=1, b=2)
print(c1 + c2)   # Counter({'a': 4, 'b': 3})  加法
print(c1 - c2)   # Counter({'a': 2})          减法（只保留正数）
print(c1 & c2)   # Counter({'a': 1, 'b': 1})  交集（取最小值）
print(c1 | c2)   # Counter({'a': 3, 'b': 2})  并集（取最大值）
```
7 defaultdict 是 dict 的子类，当访问不存在的键时，会自动创建一个默认值，而不是抛出 KeyError
```python
from collections import defaultdict

# 创建时指定默认值工厂函数
# 方式1：默认值为0（int工厂）
d1 = defaultdict(int)
d1["count"] += 1  # 即使"count"不存在，自动初始化为0再+1
print(d1)  # defaultdict(<class 'int'>, {'count': 1})

# 方式2：默认值为空列表（list工厂）
d2 = defaultdict(list)
d2["fruits"].append("apple")  # 自动创建空列表
print(d2)  # defaultdict(<class 'list'>, {'fruits': ['apple']})

# 方式3：默认值为空集合（set工厂）
d3 = defaultdict(set)
d3["numbers"].add(1)
print(d3)  # defaultdict(<class 'set'>, {'numbers': {1}})

# 方式4：自定义默认值
def default_value():
    return "N/A"

d4 = defaultdict(default_value)
print(d4["missing"])  # N/A
```

8 元组中的元素不允许修改或删除，但是元组可以进行拼接组合，`tup1 = tup2 + ('anv','faif')`
9 在 Python 中，很容易构造一个列表的反向副本，也很容易比较两个列表
