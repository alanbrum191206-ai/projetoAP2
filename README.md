# Dashboard da Construcao Civil

Dashboard em Streamlit para analisar empresas do setor de construcao civil a partir do arquivo `planilhao.xlsx`.

## Como rodar localmente

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
streamlit run main.py
```

## Como publicar no Streamlit Cloud

1. Acesse https://share.streamlit.io/
2. Clique em **New app**.
3. Escolha o repositorio `nathanjahiel-byte/Projeto_AP2`.
4. Em **Branch**, selecione `main`.
5. Em **Main file path**, coloque `main.py`.
6. Clique em **Deploy**.

O arquivo `runtime.txt` fixa o Python em `3.11`, e o `requirements.txt` lista as bibliotecas que o Streamlit Cloud deve instalar.
