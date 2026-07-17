"""Taxes"""
import math as m
def main():
    """Main"""
    total = 0
    income = int(input())
    while income > 0:
        if income > 10000000:
            total += (income - 10000000) * 0.40
            income = income - (income - 10000000)
        if income > 3500000:
            total += (income - 3500000) * 0.35
            income = income - (income - 3500000)
        if income > 1500000:
            total += (income - 1500000) *0.3
            income = income - (income - 1500000)
        if income > 700000:
            total += (income - 700000) * 0.25
            income = income - (income - 700000)
        if income > 350000:
            total = (income - 350000) * 0.2
            income = income - (income - 350000)
    total = m.ceil(total)
    print(f"You have to pay {total} baht.")
