"""Desk-Agen: local, dependency-free issue triage baseline."""
import re

RULES = {'bug': r'\b(bug|error|crash|broken|failure)\b', 'documentation': r'\b(docs|documentation|readme|guide)\b', 'enhancement': r'\b(feature|enhancement|improve|add)\b', 'testing': r'\b(test|tests|coverage)\b', 'security': r'\b(security|vulnerability|secret|credential)\b'}

def triage(title, body=''):
    text = (title + '\n' + body).lower()
    labels = [name for name, pattern in RULES.items() if re.search(pattern, text)]
    return labels or ['question']

def response(title, body=''):
    categories = ', '.join(triage(title, body))
    return f'Desk-Agen classified this request as: {categories}. Please include expected behavior, relevant context and reproduction steps where applicable. AI execution is not yet enabled. Do not post secrets.'
