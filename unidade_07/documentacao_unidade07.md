# 🌳 Unidade 7 — Árvore de Decisão Explicável

**Trilha:** Análise de Dados — Data Analytics com Dados Abertos da PRF
**Base:** `base_modelavel_prf_2025.csv`, gerada na Unidade 4 (72.529 acidentes)

**Autor:** José Guilherme Teixeira Nunes

## O que essa etapa pediu

Auditar a base modelável, treinar uma árvore de decisão com profundidade controlada, avaliar o modelo, transformar as folhas em regras ranqueadas e comparar o resultado com a análise exploratória da Unidade 5.

## Resultado principal

Quatro situações somam **7,4% dos acidentes** e reúnem **36,7% dos acidentes fatais**:

| # | Regra | Registros | Fatais | Cobertura | Confiança | Lift |
|---|---|---|---|---|---|---|
| R1 | Colisão frontal + trecho rural + causa "transitar na contramão" | 1.117 | 520 | 1,54% | 46,6% | 6,48 |
| R2 | Atropelamento de pedestre + fora do pleno dia + trecho rural | 885 | 409 | 1,22% | 46,2% | 6,43 |
| R3 | Colisão frontal + trecho rural + outra causa registrada | 2.242 | 660 | 3,09% | 29,4% | 4,10 |
| R4 | Atropelamento de pedestre + fora do pleno dia + trecho urbano | 1.133 | 321 | 1,56% | 28,3% | 3,94 |

A taxa global usada na comparação é 7,18% (5.210 fatais em 72.529 acidentes).

## Decisões do modelo

| Decisão | Motivo |
|---|---|
| 10 variáveis em X | Saíram as redundantes, as de muitas categorias e todas as derivadas do desfecho |
| Traçado simplificado em 3 grupos | A coluna original tem 605 combinações de texto |
| Treino e teste em 70/30, estratificado | Mantém os 7,18% de fatais nos dois conjuntos |
| Classes balanceadas | Sem isso, a árvore nunca prevê "fatal" |
| Profundidade 4 | Na validação cruzada, recall maior que o da profundidade 3 (60,3% contra 44,4%) |
| Mínimo de 1% dos registros por folha | Evita regras apoiadas em poucos casos |

## Avaliação no conjunto de teste

| Métrica | Valor |
|---|---|
| Recall dos fatais | 71,7% |
| Precisão dos fatais | 13,4% |
| F1 dos fatais | 22,5% |
| Acurácia | 64,6% |
| AUC (treino / teste) | 0,749 / 0,742 |

O modelo serve para descrever grupos, não para prever acidentes individuais: gera cerca de 6,5 alarmes falsos para cada fatal encontrado.

## Conteúdo desta pasta

- `arvore_decisao_unidade07.ipynb` — notebook completo, já executado, com as cinco partes.
- `tabelas_unidade07.xlsx` — tabelas de cada atividade em abas.
- `resultados/` — figuras em PNG e tabelas em CSV geradas pelo notebook.

## Como executar

1. Manter esta pasta ao lado de `unidade_04/`, que contém `dados_tratados/`.
2. Instalar as bibliotecas: `pip install pandas scikit-learn matplotlib jinja2`.
3. Abrir o notebook e executar todas as células em ordem.

## Limitações

- As regras mostram associação, não causa.
- A base cobre só 2025 e só rodovias federais, sem fluxo, velocidade ou iluminação.
- `causa_acidente` é um julgamento do agente que atendeu a ocorrência.
