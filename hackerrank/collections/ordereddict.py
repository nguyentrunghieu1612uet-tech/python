# HackerRank - collections.OrderedDict: https://www.hackerrank.com/challenges/py-collections-ordereddict/problem

from collections import OrderedDict
n=int(input())
dict=OrderedDict()
for _ in range (n):
    name_item,price= input().rsplit(" ",1)
    if name_item in dict:
        dict[name_item]+=int(price)
    else:
        dict[name_item]=int(price)
for name_item,price in dict.items():
    print(f"{name_item} {price}")