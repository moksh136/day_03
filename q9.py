"""
Assignment 9: Fuel Cost Calculator

Write a Python program that:

Accepts distance (km), mileage (km/litre), and petrol price.
Calculates total fuel cost.

Input:
Distance = 100
Mileage = 20
Petrol Price = 100

Output:
Cost = 500
"""
Dist,Mil,pp = map(int,input("enter values:").split())
print(f"Distance ={Dist}")
print(f"Mileage = {Mil}")
print(f"petrolprice = {pp}")
cost = (pp/Mil)*Dist
print(f"Cost = {cost}")