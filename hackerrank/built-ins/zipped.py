# HackerRank - zipped: https://www.hackerrank.com/challenges/zipped/problem

N,X=map(int,input().split())
l=[]
for _ in range(X):
    l+=[list(map(float,input().split()))]
for i in zip(*l):
    print("{:.1f}".format(sum(i)/len(i)))