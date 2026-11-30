# HackerRank - collections.namedtuple: https://www.hackerrank.com/challenges/py-collections-namedtuple/problem

from collections import namedtuple
n= int(input())
point=namedtuple('point',input().split())
print("{:.2f}".format(sum(int(point(*input().split()).MARKS) for _ in range(n))/n))
