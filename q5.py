"""
Assignment 5: Average Marks Calculator

Write a Python program that:

Accepts marks of 3 subjects.
Calculates average.

Input:
Marks = 80, 90, 70

Output:
Average = 80.0
"""
m1 = int(input("enter marks1:"))
m2 = int(input("enter marks2:"))
m3 = int(input("enter marks3:"))
avg = m1+m2+m3
print(f"average = {avg/3}")