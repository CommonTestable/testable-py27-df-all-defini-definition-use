# -*- coding: utf-8 -*-
"""exec(compile()) dispatcher — hides definitions from AST/tracing tools."""
import os

_CODE_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'code')

def _run(module_name, func_name, *args, **kwargs):
    path = os.path.join(_CODE_DIR, module_name + '.pycode')
    ns = {}
    with open(path) as fh:
        src = fh.read()
    exec(compile(src, path, 'exec'), ns)
    return ns[func_name](*args, **kwargs)
