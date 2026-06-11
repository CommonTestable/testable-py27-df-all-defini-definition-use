# -*- coding: utf-8 -*-
"""Bug: definitions and uses on disconnected paths (no tests).
Metric: Definition-Use Mapping | KPI: Data Path Correlation
"""

def compute(a, b, op):
    result = a + b               # defined
    if op == 'mul':
        result = a * b           # redefined - original use skipped
    if op == 'pow':
        result = a ** b          # redefined again - chain broken
    return result

def transform(items):
    total = 0
    avg   = 0                    # defined early, used much later - broken path
    for x in items:
        total += x
    avg = total / max(len(items), 1)   # redefinition
    return avg

def pipeline(payload):
    a = payload.get('a', 1)
    b = payload.get('b', 1)
    return compute(a, b, payload.get('op', 'add'))
