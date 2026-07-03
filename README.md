# Password Strength Analyzer + HIBP

Analisa a forca de uma senha por entropia real e checa se ela ja apareceu em
vazamentos publicos, sem enviar a senha para nenhum servidor.

## O problema

A maioria dos verificadores de senha faz duas coisas mal:

1. Mede forca com checklist ("tem maiuscula? tem numero?") em vez de medir a
   resistencia real a forca bruta.
2. Para checar vazamento, envia a senha (ou o hash completo) para um servidor,
   ou seja, a propria ferramenta vira um risco.

## A solucao

- Entropia real: `bits = comprimento x log2(tamanho_do_charset)`. Mede o espaco
  de busca que um atacante precisaria varrer. Uma senha longa e simples pode ser
  mais forte que uma curta e "complexa".
- k-anonymity no HIBP: so os 5 primeiros caracteres do hash SHA-1 saem da
  maquina. O servidor devolve todos os hashes com esse prefixo e a comparacao
  final e local. O servidor nunca sabe qual senha foi consultada.

### Como o k-anonymity funciona

```
senha  -- SHA-1 local -->  5BAA6 1E4C9B93F3F0682250B6CF8331B7EE68FD8
                           |___|  |___________________________________|
                          prefixo             sufixo
                        (enviado)         (comparado local)

GET https://api.pwnedpasswords.com/range/5BAA6
  -> retorna ~800 sufixos + contagem de vazamentos
  -> procura o sufixo localmente
```

## Como rodar

```bash
pip install -r requirements.txt

# interface web
streamlit run app.py

# linha de comando
python cli.py                 # pede a senha de forma oculta
python cli.py "minhasenha"    # direto (aparece no historico do shell)
```

## Stack

- Python 3.13
- Streamlit (UI web)
- requests (cliente HTTP para a API do HIBP)
- hashlib (stdlib, SHA-1 para o k-anonymity)

## Testes

```bash
python -m pytest test_analyzer.py -q
```

## Estrutura

| Arquivo | Responsabilidade |
|---|---|
| `analyzer.py` | Calculo de entropia, classificacao, tempo de quebra |
| `hibp.py` | Checagem de vazamento via k-anonymity |
| `app.py` | Interface Streamlit |
| `cli.py` | Versao linha de comando |
| `test_analyzer.py` | Testes do analisador |
