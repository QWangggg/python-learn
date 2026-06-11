# 实现函数 `flatten`，接收一个可能包含嵌套列表的列表（如 `[1, [2, 3], [[4], 5]]`），返回一个将所有元素展开后的一维列表（如 `[1, 2, 3, 4, 5]`）。


# nested1 = [1, [2, 3], [[4], 5]]
# print(flatten(nested1))  # [1, 2, 3, 4, 5]

# nested2 = [[[1]], 2, [3, [4, [5]]]]
# print(flatten(nested2))  # [1, 2, 3, 4, 5]


# print(flatten([]))       # []
# print(flatten([1, 2, 3]))  # [1, 2, 3]
# def flatten(input, result=None):
#     if result is None:
#         result = []
#     for a in input:
#         if type(a) == list:
#             flatten(a, result)
#         else:
#             result.append(a)
#     return result


# nested1 = [1, [2, 3], [[4], 5]]
# print(flatten(nested1))  # [1, 2, 3, 4, 5]

# nested2 = [[[1]], 2, [3, [4, [5]]]]
# print(flatten(nested2))  # [1, 2, 3, 4, 5]


# print(flatten([]))  # []
# print(flatten([1, 2, 3]))  # [1, 2, 3]


# # 修正版：避免覆盖内置 list，递归时处理当前元素，并且不要使用可变默认参数
# def flatten_fixed(items, result=None):
#     if result is None:
#         result = []

#     for a in items:
#         print(type(a), isinstance(a, list))
#         if isinstance(a, list):
#             flatten_fixed(a, result)
#         else:
#             result.append(a)
#     return result


# print(flatten_fixed(nested1))  # [1, 2, 3, 4, 5]
# print(flatten_fixed(nested2))  # [1, 2, 3, 4, 5]
# print(flatten_fixed([]))  # []
# print(flatten_fixed([1, 2, 3]))  # [1, 2, 3]


# **任务 2：列表/元组转链表**

# 实现函数 `to_linked_list`，接收一个列表或元组，将其转换为一个链表结构并返回。

# ```python
# linked1 = to_linked_list((1, 2, 3))
# print(linked1)
# # {'value': 1, 'next': {'value': 2, 'next': {'value': 3, 'next': None}}}

# linked2 = to_linked_list([10, 20])
# print(linked2)
# # {'value': 10, 'next': {'value': 20, 'next': None}}

# print(to_linked_list([]))  # None
# ```


# def to_linked_list(items):
#     result = {}
#     if len(items) < 1:
#         return None
#     result["value"] = items[0]
#     if len(items) == 1:
#         result["next"] = None
#         return result
#     else:
#         result["next"] = to_linked_list(items[1:])

#     return result


# linked1 = to_linked_list((1, 2, 3))
# print(linked1)
# # {'value': 1, 'next': {'value': 2, 'next': {'value': 3, 'next': None}}}

# linked2 = to_linked_list([10, 20])
# print(linked2)
# # {'value': 10, 'next': {'value': 20, 'next': None}}

# print(to_linked_list([]))  # None


# # 优化点 1：去掉不必要的中间变量和 else，写法更简洁
# def to_linked_list_simple(items):
#     if not items:
#         return None

#     return {
#         "value": items[0],
#         "next": to_linked_list_simple(items[1:]),
#     }


# print(to_linked_list_simple((1, 2, 3)))
# print(to_linked_list_simple([10, 20]))
# print(to_linked_list_simple([]))  # None


# # 优化点 2：避免 items[1:] 反复切片，减少额外开销
# def to_linked_list_better(items, index=0):
#     if index >= len(items):
#         return None

#     return {
#         "value": items[index],
#         "next": to_linked_list_better(items, index + 1),
#     }


# print(to_linked_list_better((1, 2, 3)))
# print(to_linked_list_better([10, 20]))
# print(to_linked_list_better([]))  # None

# **任务 3：字典合并**

# 实现函数 `merge_dicts`，接收不定数量的字典参数，将它们合并为一个大字典。

# 合并规则：求并集，如果有相同的键，后传入的字典中的值覆盖先传入的字典中的值（浅合并即可）

# d1 = {"a": 1, "b": [1, 2]}
# d2 = {"b": [3], "c": "hello"}
# d3 = {"a": 10, "d": True}

# merged = merge_dicts(d1, d2, d3)
# print(merged)
# # {'a': 10, 'b': [3], 'c': 'hello', 'd': True}

# print(merge_dicts(d1))
# # {'a': 1, 'b': [1, 2]}

# print(merge_dicts())
# # {}


def merge_dicts(*args):
    result = {}
    for i in args:
        result = result | i
    return result


d1 = {"a": 1, "b": [1, 2]}
d2 = {"b": [3], "c": "hello"}
d3 = {"a": 10, "d": True}

merged = merge_dicts(d1, d2, d3)
print(merged)
# {'a': 10, 'b': [3], 'c': 'hello', 'd': True}

print(merge_dicts(d1))
# {'a': 1, 'b': [1, 2]}

print(merge_dicts())
# {}


# 优化点 1：直接在原字典上更新，少创建中间字典
def merge_dicts_better(*dicts):
    result = {}
    for d in dicts:
        result.update(d)
    return result


print(merge_dicts_better(d1, d2, d3))
# {'a': 10, 'b': [3], 'c': 'hello', 'd': True}

print(merge_dicts_better(d1))
# {'a': 1, 'b': [1, 2]}

print(merge_dicts_better())
# {}


# 优化点 2：如果只是想要最简洁写法，也可以直接用 **
def merge_dicts_simple(*dicts):
    result = {}
    for d in dicts:
        result = {**result, **d}
    return result


print(merge_dicts_simple(d1, d2, d3))
print(merge_dicts_simple(d1))
print(merge_dicts_simple())
