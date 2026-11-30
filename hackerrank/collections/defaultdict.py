# HackerRank - defaultdict tutorial: https://www.hackerrank.com/challenges/defaultdict-tutorial/problem

from collections import defaultdict

A=defaultdict(list)
B=[]
n,m=map(int,input().split())
for i in range(1,n+1):
    x=input()
    A[x].append(i)
for j in range(m):
    x=input()
    B.append(x)
for word in B:
    if word in A:
        print(*A[word])
    else:
        print(-1)
    