## 基本语法
    lambda 参数1, 参数2, ... : 表达式
    只能包含一个表达式，不能写多条语句
    表达式的计算结果自动返回
    通常不命名，即用即走

## map映射
    map(lambda x:x*2, [1,2,3,4]) #[2,4,6,8]

## filter
    返回值True留下，False去掉
    filter(lambda x: x%2 != 0, [1,2,3,4,5,6])

## sorted
    默认按第一位排序
    sorted([], key=lambda s: len(s), reverse=True)

## max()/min()
    max([], key=lambda s: len(s))

## reduce()
    