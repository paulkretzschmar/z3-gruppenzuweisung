import pandas as pd
import streamlit as st

class Person:
    def __init__(self, name, first_choice, second_choice):
        self.name = name
        self.first_choice = first_choice
        self.second_choice = second_choice

def parse_csv(file):
    df = pd.read_csv(file)
    print(df.columns)
    persons = []
    for index, row in df.iterrows():
        name = row["Vollständiger Name"]
        first = row["Erstwunsch"]
        second = row["Zweitwunsch"]
        persons.append(Person(name, first, second))
    return persons
