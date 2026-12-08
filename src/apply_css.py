#!/usr/bin/env python3
"""Regenerates the generated tail of styles.css (v8 market layer + v10 presence layer) from markets.CSS.
Run: python3 src/apply_css.py   (styles.css above the v8 marker is hand-maintained and untouched)"""
import os, sys
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(D, 'src'))
import markets
p = os.path.join(D, 'styles.css'); s = open(p).read()
mk = '/* ===== v8 market-first layer'
i = s.index(mk)
open(p, 'w').write(s[:i] + markets.CSS.lstrip('\n'))
print('styles.css tail regenerated')
