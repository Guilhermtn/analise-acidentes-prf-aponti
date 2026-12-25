"""Gera as figuras 1 a 3 do relatório gerencial (a figura 4 vem da Unidade 7).

Autor: José Guilherme Teixeira Nunes
"""
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

RAIZ = Path(__file__).resolve().parent.parent
PASTA = Path(__file__).resolve().parent / "figuras"
PASTA.mkdir(exist_ok=True)
ESCURO, VERMELHO, CINZA, CLARO = "#1E2532", "#C0392B", "#8A93A3", "#AEB6C2"

caminho = RAIZ / "unidade_04" / "dados_tratados" / "base_analitica_prf_2025.csv"
base = pd.read_csv(caminho, sep=None, engine="python", encoding="utf-8-sig")
media = base["acidente_fatal"].mean()

pct = lambda v: f"{100 * v:.1f}%".replace(".", ",")
num = lambda v: f"{v:,.0f}".replace(",", ".")


def limpar(ax):
    ax.tick_params(length=0, labelsize=10)
    for borda in ax.spines.values():
        borda.set_visible(False)


def volume_e_proporcao(tabela, nomes, arquivo, altura, destaque):
    """Duas colunas de barras: quantos acidentes e que parte deles teve morte."""
    tabela, nomes = tabela.iloc[::-1], nomes[::-1]
    fig, (esq, dir_) = plt.subplots(1, 2, figsize=(10, altura), sharey=True)
    esq.barh(nomes, tabela["size"], color=CINZA, height=0.6)
    dir_.barh(nomes, tabela["mean"], height=0.6,
              color=[VERMELHO if v >= destaque else CINZA for v in tabela["mean"]])
    dir_.axvline(media, color=ESCURO, ls="--", lw=1, zorder=1)
    dir_.text(media, len(tabela) - 0.45, " média 7,18%", fontsize=9, color=ESCURO)
    for i, (n, v) in enumerate(zip(tabela["size"], tabela["mean"])):
        esq.text(n + tabela["size"].max() * 0.015, i, num(n), va="center", fontsize=10)
        dir_.text(v + tabela["mean"].max() * 0.012, i, pct(v), va="center", fontsize=10, zorder=3,
                  bbox=dict(fc="white", ec="none", pad=1))
    esq.set_title("Número de acidentes", loc="left", fontsize=11)
    dir_.set_title("Proporção com morte", loc="left", fontsize=11)
    esq.set_xlim(0, tabela["size"].max() * 1.18)
    dir_.set_xlim(0, tabela["mean"].max() * 1.18)
    for ax in (esq, dir_):
        ax.xaxis.set_visible(False)
        ax.set_ylim(-0.6, len(tabela) - 0.1)
        limpar(ax)
    fig.tight_layout()
    fig.savefig(PASTA / arquivo, dpi=170, facecolor="white")


tipos = base.groupby("tipo_acidente")["acidente_fatal"].agg(["size", "mean"]).nlargest(9, "size")
volume_e_proporcao(tipos, [t.capitalize() for t in tipos.index], "fig1_tipo_acidente.png", 3.7, 0.14)

NOMES = {"MG": "Minas Gerais", "SC": "Santa Catarina", "PR": "Paraná", "BA": "Bahia", "PE": "Pernambuco",
         "CE": "Ceará", "MA": "Maranhão", "PA": "Pará"}
ufs = base.groupby("uf")["acidente_fatal"].agg(["size", "mean"]).loc[list(NOMES)]
volume_e_proporcao(ufs, list(NOMES.values()), "fig2_uf.png", 3.3, 0.14)

fases = ["PLENO DIA", "ANOITECER", "PLENA NOITE", "AMANHECER"]
fig, ax = plt.subplots(figsize=(10, 2.9))
ax.axhline(media, color=VERMELHO, ls="--", lw=1, zorder=1)
ax.text(3.45, media + 0.002, "média\n7,18%", fontsize=9, color=VERMELHO)
for j, (pista, cor) in enumerate((("SIMPLES", ESCURO), ("DUPLA", CLARO))):
    for i, fase in enumerate(fases):
        v = base[(base["fase_dia"] == fase) & (base["tipo_pista"] == pista)]["acidente_fatal"].mean()
        x = i + (j - 0.5) * 0.40
        ax.bar(x, v, 0.38, color=cor, zorder=2, label=f"Pista {pista.lower()}" if i == 0 else None)
        ax.text(x, v + 0.004, pct(v), ha="center", fontsize=10, zorder=3, bbox=dict(fc="white", ec="none", pad=0.6))
ax.set_xticks(range(4), [f.capitalize() for f in fases])
ax.yaxis.set_visible(False)
ax.set_xlim(-0.5, 3.8)
ax.set_ylim(0, 0.18)
ax.legend(frameon=False, ncol=2, loc="upper left", fontsize=10)
limpar(ax)
fig.tight_layout()
fig.savefig(PASTA / "fig3_pista_fase.png", dpi=170, facecolor="white")
print("Figuras salvas em", PASTA)
