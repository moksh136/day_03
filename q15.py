"""
Assignment 15: Average Speed for Multiple Trips

Write a Python program that:

Accepts distance1, time1, distance2, time2.
Calculates average speed.

Input:
Distance1 = 60
Time1 = 1
Distance2 = 40
Time2 = 1

Output:
Average Speed = 50 km/h
"""
D1, D2 = map(int,input("enter values:").split())
T1, T2 = map(int,input("enter values:").split())
s1 = D1/T1
s2 = D2/T2
print("Average Speed = ", (s1+s2)//2)