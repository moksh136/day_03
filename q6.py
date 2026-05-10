"""
Assignment 6: Discount Calculator

Write a Python program that:

Accepts total amount.
Calculates 10% discount and final price.

Input:
Amount = 1000

Output:
Discount = 100
Final = 900
"""
amt = int(input("enter amount:"))
Disc = amt * 0.1
print(f"Discount = {Disc}")
print(f"Final = {amt - Disc}")