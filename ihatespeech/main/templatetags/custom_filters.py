from django import template
from django.utils.safestring import mark_safe
import re

register = template.Library()

@register.filter(is_safe=True)
def add_class_to_iframe(html: str, class_name: str = "track") -> str:
    """Додає class до першого <iframe> в HTML-рядку"""
    if not html or '<iframe' not in html:
        return html
    
    # Знаходимо тег <iframe і додаємо/оновлюємо class атрибут
    # Використовуємо regex для більш надійної обробки
    pattern = r'<iframe\s*([^>]*)'
    
    def replace_iframe(match):
        iframe_start = match.group(0)
        attrs = match.group(1)
        
        # Перевіряємо чи вже є class атрибут
        if 'class=' in attrs or 'class =' in attrs:
            # Оновлюємо існуючий class
            attrs = re.sub(
                r'class\s*=\s*["\']([^"\']*)["\']',
                f'class="{class_name} \\1"',
                attrs
            )
        else:
            # Додаємо новий class атрибут
            attrs = f'class="{class_name}" ' + attrs
        
        return '<iframe ' + attrs
    
    modified = re.sub(pattern, replace_iframe, html, count=1)
    return mark_safe(modified)
