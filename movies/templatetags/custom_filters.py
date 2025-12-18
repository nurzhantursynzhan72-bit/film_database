# movies/templatetags/custom_filters.py
from django import template
import os

register = template.Library()

@register.filter
def basename(value):
    """Файл атын алу (path бөлігінен арылу)"""
    if value:
        return os.path.basename(str(value))
    return ""