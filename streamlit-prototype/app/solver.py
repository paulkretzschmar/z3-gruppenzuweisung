from z3 import *

def find_groups(persons):
    groups = []
    for p in persons:
        if p.first_choice not in groups:
            groups.append(p.first_choice)
        if p.second_choice not in groups:
            groups.append(p.second_choice)
    return groups

def solve_groups(persons, groups, capacity):
    # solver initialisieren
    solver = Solver()
    # mappings
    groups_map = {group: i for i, group in enumerate(groups)}
    persons_map = {}
    for p in persons:
        x = Int(p.name)
        persons_map[p.name] = x
        solver.add(Or(
            x == groups_map[p.first_choice],
            x == groups_map[p.second_choice]
        ))
    # kapazität