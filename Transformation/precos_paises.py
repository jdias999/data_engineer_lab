import re
import unicodedata
from decimal import Decimal
 

MOEDAS = {"US$": "USD", "R$": "BRL", "$": "USD", "€": "EUR"}  # o "$" sozinho é USD só na fonte americana; em loja mexicana ou canadense seria MXN ou CAD
SEPARADORES = {"pt_BR": (".", ","), "en_US": (",", "."), "pt_PT": (" ", ",")}  # (milhar, decimal); o milhar de pt_PT é espaço
NUMERO = re.compile(r"\d+(\.\d+)?")
 
def parse_preco(texto, locale):
    """'R$ 1.299,90', 'pt_BR' -> (Decimal('1299.90'), 'BRL'). Fora do padrão: ValueError."""

    t = unicodedata.normalize("NFKC", texto).strip()
    moeda = None

    for simbolo in MOEDAS:
        if t.startswith(simbolo):
            moeda = MOEDAS[simbolo]
            t = t[len(simbolo):].strip() # t[2:] corta os 2 primeiros caracteres ("R$") e devolve " 1.299,90".
            break
        if t.endswith(simbolo):
            moeda = MOEDAS[simbolo]
            t = t[:-len(simbolo)].strip()
            break

    if moeda is None:
        raise ValueError(f"preço sem moeda: {texto!r}")
    vezes = 1  #Ter vezes = 1 antes do if evita que a variável vezes fique sem existir quando não tem "k".

    if t.lower().endswith("k"):
        vezes = 1000
        t = t[:-1]

    milhar, decimal = SEPARADORES[locale]
    t = t.replace(milhar, "").replace(decimal, ".")

    if not NUMERO.fullmatch(t):
        raise ValueError(f"preço fora do padrão: {texto!r}")

    return Decimal(t) * vezes, moeda