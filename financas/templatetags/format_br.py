from django import template

register = template.Library()

@register.filter
def brl(valor):
    try:
        v = float(valor)
        # Formata 4920.65 -> 4,920.65 e depois troca pra 4.920,65
        texto = f"{v:,.2f}"
        texto = texto.replace(",", "X").replace(".", ",").replace("X", ".")
        return texto
    except:
        return valor