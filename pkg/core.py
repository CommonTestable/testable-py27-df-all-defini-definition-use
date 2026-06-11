# -*- coding: utf-8 -*-
"""Clean: clear def-use chains, tests trace every path.
Metric: Definition-Use Mapping | KPI: Data Path Correlation
"""

def compute(a, b, op):
    """Single definition per result; clear path."""
    ops = {{'add': a + b, 'mul': a * b, 'pow': a ** b}
    return ops.get(op, a + b)

def average(items):
    """Defined once, used once."""
    if not items:
        return 0.0
    return sum(items) / float(len(items))

def pipeline(payload):
    a = payload.get('a', 1)
    b = payload.get('b', 1)
    return compute(a, b, payload.get('op', 'add'))
