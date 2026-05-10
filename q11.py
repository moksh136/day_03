"""
Assignment 11: Time Duration Adder

Write a Python program that:

Accepts hours, minutes, seconds.
Converts into total seconds.

Input:
Hours = 1
Minutes = 2
Seconds = 30

Output:
Total Seconds = 3750
"""
hrs = int(input("enter hours:"))
min = int(input("enter minutes:"))
sec = int(input("enter seconds:"))
print(f"Total Seconds : {hrs*3600 + min*60 + sec}")
