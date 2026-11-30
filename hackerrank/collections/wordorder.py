# HackerRank - WordOrder: https://www.hackerrank.com/challenges/word-order/problem

import collections
n=int(input())
od=collections.OrderedDict()
for _ in range (n):
    word=input()
    if word in od:
        od[word]+=1
    else:
        od[word]=1
print(len(od))
for word in od:
    print(od[word], end=" ")