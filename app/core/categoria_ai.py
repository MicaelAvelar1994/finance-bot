# ===============================
# IA SIMPLES DE CATEGORIZAÇÃO
# estilo Nubank
# ===============================

def classificar_categoria(descricao: str) -> str:

    texto = descricao.lower()

    categorias = {
        "Alimentação": [
            "ifood", "lanche", "pizza", "hamburguer",
            "mercado", "supermercado", "padaria",
            "restaurante", "almoço", "janta"
        ],

        "Transporte": [
            "uber", "99", "taxi", "gasolina",
            "combustivel", "posto", "onibus"
        ],

        "Moradia": [
            "aluguel", "energia", "luz",
            "agua", "internet", "condominio"
        ],

        "Lazer": [
            "cinema", "netflix", "spotify",
            "show", "bar", "balada", "jogo"
        ],

        "Saúde": [
            "farmacia", "remedio", "consulta",
            "medico", "exame"
        ],

        "Salário": [
            "salario", "pagamento", "freela",
            "cliente", "recebido"
        ]
    }

    for categoria, palavras in categorias.items():
        for palavra in palavras:
            if palavra in texto:
                return categoria

    return "Outros"