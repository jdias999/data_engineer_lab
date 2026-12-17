from datetime import datetime
 
FORMATOS = {
    "br": "%d/%m/%Y",
    "us": "%m/%d/%Y",
}
 
def ler(texto, fonte):
    return datetime.strptime(texto, FORMATOS[fonte])

ler("04/03/2026", "br")   # 4 de março de 2026
ler("04/03/2026", "us")   # 3 de abril de 2026
ler("13/04/2026", "us")   # ValueError: time data '13/04/2026' does not match format '%m/%d/%Y'