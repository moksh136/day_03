"""
Assignment 2: Salary Calculator

Write a Python program that:

Accepts daily wage and number of days.
Calculates total salary.

Input:
Daily wage = 500
Days = 26

Output:
Salary = 13000
"""
wages = int(input("enter daily wages:"))
days = int(input("enter day worked:"))
print(f"salary = {wages*days}")