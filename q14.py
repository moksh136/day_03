"""
Assignment 14: Simple Profit or Loss Calculator

Write a Python program that:

Accepts cost price and selling price.
Calculates profit/loss and percentage.

Input:
Cost Price = 1000
Selling Price = 1200

Output:
Profit = 200
Profit % = 20.0
"""
cp = int(input("enter cost price:"))
sp = int(input("enter selling price:"))
profit = sp-cp
print(f"profit = {profit}")
print("profit % = ", (profit/cp)*100)