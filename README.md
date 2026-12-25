# 🚦 Projeto PRF 2025 — Trilha de Análise de Dados

Repositório do projeto desenvolvido na trilha de Análise de Dados da Aponti Academy, com dados abertos de acidentes nas rodovias federais brasileiras (base DATATRAN, PRF 2025).

**Autor:** José Guilherme Teixeira Nunes

---

## Sobre o projeto

O projeto investiga os fatores associados a acidentes com vítimas fatais nas rodovias federais brasileiras, usando os dados abertos da PRF de 2025.

### Pergunta central

Quais fatores estão associados à ocorrência de acidentes com vítimas fatais nas rodovias federais brasileiras?

### Objetivo

Identificar padrões e indicadores associados à gravidade dos acidentes, cruzando a variável-alvo `acidente_fatal` com UF, rodovia, município, mês, causa, tipo de acidente, fase do dia, condição meteorológica e tipo de pista — preparando o terreno para um dashboard e, depois, uma árvore de decisão explicável.

---

## Contexto do estudo

**Variável-alvo:** `acidente_fatal`, binária, criada a partir de `mortos`:
- `acidente_fatal = 1` quando `mortos >= 1`
- `acidente_fatal = 0` quando `mortos = 0`

**Indicadores gerais da base (72.529 ocorrências):**

| Indicador | Valor |
|---|---|
| Total de acidentes | 72.529 |
| Acidentes fatais | 5.210 |
| % de letalidade | 7,18% |

---

## Estrutura do repositório

```
analise-acidentes-prf-aponti/
├── unidade_01/
├── unidade_02/
├── unidade_03/
├── unidade_04/
├── unidade_05/
├── unidade_06/
├── unidade_07/
├── unidade_08/
├── unidade_09/
└── README.md
```

---

## O que foi feito em cada módulo

### 📄 Unidade 01 — Compreensão do negócio

Documento de Business Understanding (CRISP-DM): contexto e problema, objetivo analítico, público-alvo, classificação das variáveis da base, indicadores gerais, 7 perguntas orientadoras, hipóteses iniciais a confirmar na etapa de avaliação, e as limitações do projeto — como a ausência de dado de volume de tráfego e o fato de a causa do acidente ser um julgamento do agente, não uma medição objetiva.

### 📊 Unidade 02 — Exploração inicial em Excel

Primeira leitura da base, em 5 abas: dados brutos importados, dicionário resumido dos campos, 8 tabelas dinâmicas (acidentes por UF, fatais por mês, causas frequentes, mortos por BR, tipo de acidente, condição meteorológica, classificação do acidente e município), 4 gráficos exploratórios com observações de leitura, e uma aba com as principais observações registradas nessa fase. Planilha construída no Google Sheets e exportada para `.xlsx`.

### 🧾 Unidade 03 — Consultas SQL

Script comentado no SQLite (via SQLiteOnline) sobre a tabela `dados_prf`: criação da view `vw_acidentes_base` com a flag `acidente_fatal`, indicadores gerais e por UF/BR, evolução mensal, análises bivariadas (tipo de acidente, causa, fase do dia, condição meteorológica, tipo de pista) sempre com corte mínimo de registros por categoria, cruzamento de tipo de pista com fase do dia, cálculo do Lift de letalidade por tipo de acidente, e duas views (`vw_indicadores_mensais` e `vw_indicadores_uf_br`) prontas para alimentar o dashboard.

### 🐍 Unidade 04 — Preparação de dados em Python

Notebook que parte da base bruta e: lê o CSV testando encoding, padroniza colunas, diagnostica qualidade (tipos, nulos, duplicidade, cardinalidade), cria as variáveis derivadas (tempo, turno, faixa horária, BR formatada, chave de localidade), constrói e valida a variável-alvo `acidente_fatal`, e gera as duas bases finais:

- `dados_tratados/base_analitica_prf_2025.csv` — base completa, para EDA e Power BI.
- `dados_tratados/base_modelavel_prf_2025.csv` — base para modelagem, com verificação automática de data leakage (exclui `mortos`, `feridos`, `feridos_leves`, `feridos_graves`, `total_vitimas`, `indice_gravidade`, `acidente_grave` e `classificacao_acidente`).

Também gera o dicionário das variáveis criadas e o log de decisões de tratamento.

### 📈 Unidade 05 — Análise exploratória e bivariada

Relatório de EDA com indicadores globais, rankings, séries temporais e cruzamentos com `acidente_fatal`, além de uma apresentação com os KPIs. Principal achado: volume não indica gravidade. A colisão traseira é o tipo mais comum, com 4,31% de casos fatais; a colisão frontal e o atropelamento de pedestre chegam a cerca de 29,5%. O relatório foi feito em coautoria com Francisco Almeida Lucas De Farias Junior.

### 📊 Unidade 06 — Dashboard em Power BI

Dashboard de 9 páginas sobre um modelo estrela, com a tabela fato de acidentes e sete dimensões. A documentação traz as medidas, as páginas e a conferência dos números com a base analítica. Ao abrir o arquivo, limpe os filtros de mês, zona e rodovia para ver os totais do país.

### 🌳 Unidade 07 — Árvore de decisão explicável

Notebook que audita a base modelável, treina e avalia uma árvore de profundidade 4 e transforma as folhas em regras com cobertura, confiança e lift. Quatro situações somam 7,4% dos acidentes e 36,7% dos acidentes fatais: colisões frontais em trecho rural, com ou sem contramão, e atropelamentos fora do pleno dia, em trecho rural ou urbano.

### 📝 Unidade 08 — Storytelling

Três mensagens analíticas, o esqueleto comentado do relatório gerencial e as duas regras de maior lift reescritas em linguagem simples.

### 🏁 Unidade 09 — Projeto prático CRISP-DM

Fechamento do projeto: inventário dos artefatos, auditoria das bases, revisão das regras, relatório gerencial e apresentação final. **Para uma leitura rápida, comece pelo [`relatorio_gerencial.pdf`](unidade_09/relatorio_gerencial.pdf).**

---

## Decisões sobre as variáveis do modelo

| Decisão | Registro |
|---|---|
| Removidas por vazamento de informação | `mortos`, `feridos`, `feridos_leves`, `feridos_graves`, `ilesos`, `ignorados`, `pessoas`, `total_vitimas`, `indice_gravidade`, `acidente_grave` e `classificacao_acidente` |
| `causa_acidente` mantida com cautela | É um julgamento do agente, registrado após a apuração |
| `municipio` e `br_formatada` fora do modelo | Categorias demais para uma árvore legível |
| `tracado_via` simplificada | De 605 combinações de texto para curva, reta e outro |
| Vírgula decimal em `km` | Convertida para ponto antes da leitura numérica, para não gerar nulos |

A justificativa de cada variável está na Parte 1 do notebook da Unidade 07.

## Como reproduzir a árvore

1. Clonar o repositório, mantendo as pastas `unidade_04/` e `unidade_07/` lado a lado.
2. Instalar as bibliotecas: `pip install pandas scikit-learn matplotlib jinja2 notebook`.
3. Abrir `unidade_07/arvore_decisao_unidade07.ipynb` e executar todas as células em ordem.

O resultado esperado no início é 72.529 acidentes, 5.210 fatais e taxa global de 7,18%.

## Limitações

As análises mostram associação, não causa. A base cobre só 2025 e só rodovias federais, sem informação de fluxo, velocidade ou iluminação.

---

## Repositório em evolução

Este repositório acompanha o andamento da trilha da Aponti Academy: a cada módulo concluído, os arquivos e a documentação correspondente são adicionados aqui, mantendo um histórico do desenvolvimento do projeto.

---

## Licença

Projeto de uso educacional, desenvolvido no contexto da trilha de formação da Aponti Academy.
