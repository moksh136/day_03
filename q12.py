"""
Assignment 12: Change Return System

Write a Python program that:

Accepts amount.
Calculates ₹100, ₹50, ₹10 notes.

Input:
Amount = 380

Output:
₹100 x 3
₹50 x 1
₹10 x 3
"""
Amt = int(input("Amount = "))
note1 = Amt//100
note2 = (Amt-note1*100)//50
note3 = (Amt-note1*100-note2*50)//10
print(f"100 x{note1}")
print(f"50 x {note2}")
print(f"10 x {note3}")
