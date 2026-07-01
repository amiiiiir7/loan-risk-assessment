# -*- coding: utf-8 -*-
"""
Created on Sun Jun 28 22:42:37 2026

@author: Amir
"""


class Customer:
    def __init__(self, name, credit_score, annual_income):
        self.name = name
        self.credit_score = credit_score
        self.annual_income = annual_income

    def get_grade(self):
        if self.credit_score >= 800:
            return "A"
        elif self.credit_score >= 700:
            return "B"
        elif self.credit_score >= 600:
            return "C"
        else:
            return "D"


