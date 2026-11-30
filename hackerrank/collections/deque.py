# HackerRank - collections.deque: https://www.hackerrank.com/challenges/py-collections-deque/problem

from collections import deque
d=deque()
n=int(input())
for _ in range(n):
    command=input().split()
    if command[0]== 'append':
        d.append(int(command[1]))
    if command[0]== 'appendleft':
        d.appendleft(int(command[1]))
    if command[0]== 'pop':
        d.pop()
    if command[0]== 'popleft':
        d.popleft()
for x in d:
    print(x,end=" ")
