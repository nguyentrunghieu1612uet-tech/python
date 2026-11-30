# HackerRank - calendar module: https://www.hackerrank.com/challenges/calendar-module/problem
# Ý tưởng: hàm weekday(y,m,d) để xác định thứ và hàm day_name[] để chuyển thứ sang tên tiếng anh

import calendar
m,d,y=map(int,input().split())
day=calendar.weekday(y,m,d)
print(calendar.day_name[day].upper())