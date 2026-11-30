# HackerRank - collections.Counter(): https://www.hackerrank.com/challenges/collections-counter/problem

from collections import Counter
x = int(input())
lst=Counter(list(map(int,input().split())))
n=int(input())
money=0
for _ in range(n):
    size,price=map(int,input().split())
    if lst[size]>0:
        money+=price
        lst[size]-=1
print(money)
    