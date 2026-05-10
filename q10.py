"""
Assignment 10: Percentage Calculator

Write a Python program that:

Accepts total marks and obtained marks.
Calculates percentage.

Input:
Total = 500
Obtained = 400

Output:
Percentage = 80%
"""
totmarks = int(input("Total Marks:"))
obtmarks = int(input("Obtained Marks:"))
perc = (obtmarks/totmarks)*100
print(f"Percentage = {perc}%")