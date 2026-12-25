"""Auditoria das bases do projeto PRF 2025 (Módulo 9, Atividade 2).

Autor: José Guilherme Teixeira Nunes

Confere a base analítica e a base modelável, grava o quadro de verificação e
mostra o que acontece com a árvore quando uma variável com vazamento fica nela.
Executar de qualquer pasta: python unidade_09/auditoria_bases.py
"""
from pathlib import Path

import pandas as pd
from sklearn.metrics import precision_score, recall_score, roc_auc_score
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier

RAIZ = Path(__file__).resolve().parent.parent
DADOS = RAIZ / "unidade_04" / "dados_tratados"
SAIDA = Path(__file__).resolve().parent / "resultados"
SAIDA.mkdir(exist_ok=True)

PROIBIDAS = {"mortos", "feridos", "feridos_leves", "feridos_graves", "ilesos", "ignorados", "pessoas",
             "total_vitimas", "indice_gravidade", "acidente_grave", "classificacao_acidente"}
EXPLICATIVAS = ["uf", "dia_semana", "faixa_horaria", "fase_dia", "tipo_acidente", "causa_acidente",
                "condicao_metereologica", "tipo_pista", "uso_solo", "tracado_simplificado"]


def ler(nome):
    with open(DADOS / nome, encoding="utf-8-sig") as arquivo:
        cabecalho = arquivo.readline()
    separador = ";" if cabecalho.count(";") > cabecalho.count(",") else ","
    return pd.read_csv(DADOS / nome, sep=separador, encoding="utf-8-sig", low_memory=False)


analitica = ler("base_analitica_prf_2025.csv")
modelavel = ler("base_modelavel_prf_2025.csv")

# 1. Quadro de verificação: cada linha é um teste com resultado esperado
fatal = (analitica["mortos"] >= 1).astype(int)
comuns = [c for c in modelavel.columns if c in analitica.columns]
testes = [
    ("Linhas da base analítica", len(analitica), 72529),
    ("Linhas da base modelável", len(modelavel), 72529),
    ("Ids repetidos na base analítica", int(analitica["id"].duplicated().sum()), 0),
    ("Acidentes fatais na base analítica", int(analitica["acidente_fatal"].sum()), 5210),
    ("Acidentes fatais na base modelável", int(modelavel["acidente_fatal"].sum()), 5210),
    ("Violações da regra do alvo", int((analitica["acidente_fatal"] != fatal).sum()), 0),
    ("Diferenças entre as bases nas colunas em comum",
     int((analitica[comuns].astype(str) != modelavel[comuns].astype(str)).sum().sum()), 0),
    ("Variáveis com vazamento na base modelável", len(PROIBIDAS & set(modelavel.columns)), 0),
    ("Nulos na base modelável", int(modelavel.isna().sum().sum()), 0),
    ("Nulos em km na base analítica", int(analitica["km"].isna().sum()), 0),
]
quadro = pd.DataFrame(testes, columns=["verificacao", "encontrado", "esperado"])
quadro["situacao"] = (quadro["encontrado"] == quadro["esperado"]).map({True: "Aprovado", False: "Reprovado"})
quadro.to_csv(SAIDA / "quadro_verificacao.csv", sep=";", index=False, encoding="utf-8-sig")
print(quadro.to_string(index=False))

# 2. Teste de vazamento: a mesma árvore, com e sem variáveis proibidas
dados = analitica.copy()
dados["tracado_simplificado"] = dados["tracado_via"].map(
    lambda t: "CURVA" if "CURVA" in t else "RETA" if "RETA" in t else "OUTRO")
y = dados["acidente_fatal"]
cenarios = [
    ("Base correta (10 explicativas)", []),
    ("+ ilesos, ignorados e pessoas", ["ilesos", "ignorados", "pessoas"]),
    ("+ classificacao_acidente", ["classificacao_acidente"]),
]
linhas = []
for nome, extras in cenarios:
    X = pd.get_dummies(dados[EXPLICATIVAS + extras], dtype=int)
    X_treino, X_teste, y_treino, y_teste = train_test_split(X, y, test_size=0.30, random_state=42, stratify=y)
    arvore = DecisionTreeClassifier(max_depth=4, min_samples_leaf=0.01, class_weight="balanced", random_state=42)
    arvore.fit(X_treino, y_treino)
    previsao = arvore.predict(X_teste)
    linhas.append({"variaveis": nome, "auc": roc_auc_score(y_teste, arvore.predict_proba(X_teste)[:, 1]),
                   "recall_fatais": recall_score(y_teste, previsao),
                   "precisao_fatais": precision_score(y_teste, previsao)})
vazamento = pd.DataFrame(linhas).round(3)
vazamento.to_csv(SAIDA / "teste_vazamento.csv", sep=";", decimal=",", index=False, encoding="utf-8-sig")
print("\n" + vazamento.to_string(index=False))

assert (quadro["situacao"] == "Aprovado").all(), "Há verificações reprovadas."
print("\nBases aprovadas")
