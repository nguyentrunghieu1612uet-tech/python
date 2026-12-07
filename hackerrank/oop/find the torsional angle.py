# HackerRank - find the torisional angle: https://www.hackerrank.com/challenges/class-2-find-the-torsional-angle/problem

import math

class Points(object):
    def __init__(self, x, y, z):
        self.x=x
        self.y=y
        self.z=z

    def __sub__(self, no):
        a1,b1,c1=(self.x,self.y,self.z)
        a2,b2,c2=(no.x,no.y,no.z)
        return Points(a2-a1,b2-b1,c2-c1)

    def dot(self, no):
        a1,b1,c1=(self.x,self.y,self.z)
        a2,b2,c2=(no.x,no.y,no.z)
        return a1*a2+b1*b2+c1*c2
    def cross(self, no):
        a1,b1,c1=(self.x,self.y,self.z)
        a2,b2,c2=(no.x,no.y,no.z)
        return Points(b1*c2-b2*c1,c1*a2-c2*a1,a1*b2-a2*b1)
        
    def absolute(self):
        return pow((self.x ** 2 + self.y ** 2 + self.z ** 2), 0.5)

if __name__ == '__main__':
    points = list()
    for i in range(4):
        a = list(map(float, input().split()))
        points.append(a)

    a, b, c, d = Points(*points[0]), Points(*points[1]), Points(*points[2]), Points(*points[3])
    x = (b - a).cross(c - b)
    y = (c - b).cross(d - c)
    angle = math.acos(x.dot(y) / (x.absolute() * y.absolute()))

    print("%.2f" % math.degrees(angle))