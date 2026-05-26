def media(valores):
    return sum(valores) / len(valores)


def media_ponderada(valores, frequencias):
    soma = 0
    for v, f in zip(valores, frequencias):
        soma += v * f
    return soma / sum(frequencias)


def mediana(valores):
    ordenados = sorted(valores)
    n = len(ordenados)
    meio = n // 2
    if n % 2 == 1:
        return ordenados[meio]
    return (ordenados[meio - 1] + ordenados[meio]) / 2


def moda(valores):
    contagem = {}
    for v in valores:
        contagem[v] = contagem.get(v, 0) + 1
    maior = max(contagem.values())
    return [v for v, c in contagem.items() if c == maior]


def variancia(valores):
    m = media(valores)
    return sum((v - m) ** 2 for v in valores) / len(valores)


def desvio_padrao(valores):
    return variancia(valores) ** 0.5


def covariancia(x, y):
    mx = media(x)
    my = media(y)
    soma = 0
    for xi, yi in zip(x, y):
        soma += (xi - mx) * (yi - my)
    return soma / len(x)


def correlacao(x, y):
    return covariancia(x, y) / (desvio_padrao(x) * desvio_padrao(y))
