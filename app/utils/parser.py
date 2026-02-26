import re

def parse_transaction(text: str):
    pattern = r"^([+-])\s?(\d+(?:[.,]\d+)?)\s?(.*)$"
    match = re.match(pattern, text)

    if not match:
        return None

    tipo = "receita" if match.group(1) == "+" else "despesa"
    valor = float(match.group(2).replace(",", "."))
    descricao = match.group(3) or "Sem descrição"

    return {
        "tipo": tipo,
        "valor": valor,
        "descricao": descricao
    }