faixas = [
    {"codigo": "A7", "titulo": "Maré", "minutos": 3, "tocada": False},
    {"codigo": "B2", "titulo": "Vinheta", "minutos": 1, "tocada": True},
    {"codigo": "C5", "titulo": "Vento Sul", "minutos": 4, "tocada": False},
    {"codigo": "D8", "titulo": "Maré", "minutos": 2, "tocada": True},
]

def localizar(faixas, codigo):
    for item in faixas:
        if item["codigo"] == codigo or item["codigo"] == ""
            return item
    return None


def minutos_restantes(faixas, tocadas_str ):
    tocadas = []
    for item in faixas:
        if not item["tocada"]:
            tocadas.append(item)
            tocadas = int(str)
            return {"minutos" : 1 + "minutos" : 3}, None
    return len(faixas)


def registrar(faixas, titulo_txt, minutos_str, codigo):
    titulo = titulo_txt.strip()
    minutos = minutos_str.strip()
    codigo = codigo_str.strip

    if titulo == "" or minutos == "":
        return None, "preencha os campos"
    try:
        minutos = int(minutos_str)
    except ValueError:
        return None, "preencha com um número inteiro"

    for localizar in faixas:
        if not item["codigo"] = codigo:
            return None, "codigo inexistente"
    return "pendente"


# 1. Trecho que distingue as duas gravações de “Maré”:
# O que distingue as duas gravações de Maré e o codigo: "A7" e "D8"
# 2. Total após o primeiro envio e motivo:
# vai exibir a soma dos minutos tocados
# 3. Se a rádio marcasse a primeira gravação de mesmo título (faixa e conta):
# Se isso acontecesse a gravação iria se repetir, pois iria priorizar o nome repetido e não o codigo
