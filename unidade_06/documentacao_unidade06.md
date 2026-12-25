# 📊 Unidade 6 — Dashboard em Power BI

**Trilha:** Análise de Dados — Data Analytics com Dados Abertos da PRF
**Base:** CSV original DATATRAN 2025, agrupado por ocorrência (72.529 acidentes)

**Autor:** José Guilherme Teixeira Nunes

## Modelo de dados

Modelo estrela, com a tabela `fato_acidente` (uma linha por acidente) ligada a sete dimensões: `dim_calendario`, `dim_localidade`, `dim_rodovia`, `dim_unidadeprf`, `dim_causa`, `dim_tipoacidente` e `dim_condicao`.

## Medidas

| Medida | Cálculo | Total |
|---|---|---|
| Total Acidentes | Contagem de linhas da fato | 72.529 |
| Acidentes Fatais | Soma de `acidente_fatal` | 5.210 |
| % Acidentes Fatais | Acidentes Fatais ÷ Total Acidentes | 7,18% |
| Total Mortos | Soma de `mortos` | 6.043 |
| Total Feridos | Soma de `feridos` | 83.550 |
| Taxa de Letalidade | Mortos ÷ (Mortos + Feridos) | 6,75% |
| Risco Relativo | % fatal do grupo ÷ % fatal da seleção | 1,00 |

`Taxa de Letalidade` e `% Acidentes Fatais` são medidas diferentes: a primeira conta vítimas; a segunda, acidentes. A referência do projeto é a segunda.

## Páginas

1. Visão Geral
2. Acidentes Fatais
3. Geografia
4. Temporal
5. Causas e Tipos (volume × proporção)
6. Fatores de Gravidade (associação)
7. Cruzamentos com `acidente_fatal`
8. Segmentos Críticos
9. Hipóteses

## Conferência com a base analítica

| Filtro | Acidentes | Fatais | % fatal |
|---|---|---|---|
| Sem filtro | 72.529 | 5.210 | 7,18% |
| UF = MG | 9.570 | 647 | 6,76% |
| UF = MA | 1.262 | 236 | 18,70% |
| Tipo = Colisão frontal | 4.739 | 1.396 | 29,46% |
| Fase do dia = Plena noite | 24.781 | 2.522 | 10,18% |

Os dados do modelo coincidem com a base analítica da Unidade 4.

## Como abrir

Abrir `PRF_Acidentes2025_ModeloEstrela.pbix` no Power BI Desktop. Os dados já estão no arquivo.

> **Importante:** o arquivo abre com três filtros selecionados: mês = Janeiro, zona = Rural e rodovia = BR-101. Nessa seleção aparecem 489 acidentes. Para ver os totais do país (72.529 acidentes e 7,18% fatais), limpe os três segmentadores.

## Como atualizar

Ao abrir em outro computador, ajustar o parâmetro `CaminhoArquivo` para o local do CSV da PRF.
