"""
Assignment 13: Compound Interest Calculator

Write a Python program that:

Accepts principal, rate, and time.
Calculates compound interest.

Input:
Principal = 1000
Rate = 10
Time = 2

Output:
Amount = 1210.0
Compound Interest = 210.0
"""
P = int(input("Principle = "))
R = int(input("Rate = "))
T = int(input("Time = "))
A = P*(1+R/100)**T
print(f"Amount = {A}")
print(f"Compound Interest = {A-P}")
