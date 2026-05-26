from openpyxl import load_workbook
import estatistica as est


def carregar(caminho, aba=None):
    """Lê a planilha e devolve (cabecalhos, linhas)."""
    wb = load_workbook(caminho, data_only=True)
    ws = wb[aba] if aba else wb.active
    linhas = list(ws.iter_rows(values_only=True))
    cabecalhos = list(linhas[0])
    dados = linhas[1:]
    return cabecalhos, dados


def coluna(cabecalhos, dados, nome):
    """Devolve os valores de uma coluna como lista de floats (ignorando vazios)."""
    idx = cabecalhos.index(nome)
    valores = []
    for linha in dados:
        v = linha[idx]
        if v is None or v == "":
            continue
        try:
            valores.append(float(v))
        except (TypeError, ValueError):
            pass
    return valores


cabecalhos, dados = carregar("planilhao.xlsx")

print("Colunas disponíveis:")
for c in cabecalhos:
    print(" -", c)
print(f"\nTotal de linhas: {len(dados)}\n")

precos = coluna(cabecalhos, dados, "preco")
roe = coluna(cabecalhos, dados, "roe")
dy = coluna(cabecalhos, dados, "dividend_yield")

print(f"Preço     -> média: {est.media(precos):.2f}   desvio: {est.desvio_padrao(precos):.2f}")
print(f"ROE       -> média: {est.media(roe):.4f}    desvio: {est.desvio_padrao(roe):.4f}")
print(f"Div.Yield -> média: {est.media(dy):.4f}    desvio: {est.desvio_padrao(dy):.4f}")

print(f"\nCorrelação entre Preço e Dividend Yield: {est.correlacao(precos, dy):.4f}")
