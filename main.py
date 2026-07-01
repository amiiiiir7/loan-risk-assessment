# -*- coding: utf-8 -*-
"""
Created on Sun Jun 28 22:44:41 2026

@author: Amir
"""

from customer import Customer
from loan import Loan
from evaluator import LoanEvaluator

custom1 = Customer("Alice Cooper", 705, 60000)

grade = custom1.get_grade()

loan1 = Loan(180000, 84)

evaluator = LoanEvaluator()

ratio = evaluator.loan_income_ratio(custom1, loan1)

risk = evaluator.risk_level(ratio)

decision= evaluator.final_decision(risk, grade)

print(f"Customer Name: {custom1.name}")
print(f"Customer Grade: {grade}")
print(f"Loan Amount: {loan1.amount}")
print(f"Loan-to-Income Ratio: {ratio:.2f}")
print(f"Risk Level: {risk}")
print(f"Final Decision: {decision}")
