# HackerRank - Map and Lambda Function: https://www.hackerrank.com/challenges/map-and-lambda-expression/problem

cube = lambda x: x**3 # complete the lambda function 

def fibonacci(n):
    # return a list of fibonacci numbers
    a=0
    b=1
    d=[0,1]
    if n==0: return []
    if n==1: return [0]
    if n==2: return [0,1]
    for _ in range(n-2):
        a,b=b,a+b
        d.append(b)
    return d
    
if __name__ == '__main__':
    n = int(input())
    print(list(map(cube, fibonacci(n))))