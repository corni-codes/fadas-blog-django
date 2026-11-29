import markdown as md
from django import template
from django.utils.safestring import mark_safe

register = template.Library()


@register.filter(name="markdown")
def markdown_format(text):
    html = md.markdown(text or "", extensions=["fenced_code", "sane_lists", "nl2br"])
    return mark_safe(html)