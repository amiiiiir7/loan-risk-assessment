# -*- coding: utf-8 -*-
"""
Created on Sun Jun 28 22:44:14 2026

@author: Amir
"""


class LoanEvaluator:

    def loan_income_ratio(self, customer, loan):
        return loan.amount / customer.annual_income

    def risk_level(self, loan_income_ratio):
        if loan_income_ratio <= 2:
            return "Very Low"
        elif loan_income_ratio <= 4:
            return "Low"
        elif loan_income_ratio <= 6:
            return "Medium"
        else:
            return "High"

    def final_decision(self, risk_level, customer_grade):
        if risk_level == "High":
            return "REJECTED"
        elif customer_grade == "D":
            return "REJECTED"
        elif customer_grade == "C" and risk_level in ["Low", "Very Low"]:
            return "CONDITIONAL"
        elif customer_grade == "B" and risk_level == "Medium":
            return "CONDITIONAL"
        elif customer_grade in ["A", "B"] and risk_level in ["Low", "Very Low"]:
            return "APPROVED"
        else:
            return "REJECTED"
