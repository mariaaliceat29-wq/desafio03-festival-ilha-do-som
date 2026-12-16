"""Cruzamento vendas x relatos, mapas de calor e ponto critico (conferencia das formulas do Sheets)."""
import pandas as pd, seaborn as sns, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

F = ["16h - 18h", "18h - 20h", "20h - 22h", "22h - 00h"]
S = ["Bar Central", "Bar Lagoa", "Bar Palco Principal", "Praça de Alimentação"]
v = pd.read_csv("dados/vendas_tratada.csv")
r = pd.read_csv("dados/relatos.csv", dtype={"id_relato": str})
r = r[r.tag.isin(["Fila", "Estoque", "Pagamento"]) & r["local"].isin(S)]

vendas = v.pivot_table(index="setor", columns="faixa_horaria", values="valor_vendido", aggfunc="sum").loc[S, F]
relatos = (r.pivot_table(index="local", columns="faixa_horaria", values="id_relato", aggfunc="count", fill_value=0)
           .reindex(index=S, columns=F, fill_value=0))
variacao = vendas.pct_change(axis=1) * 100

long = vendas.stack().rename("valor_vendido").reset_index()
long.columns = ["setor", "faixa_horaria", "valor_vendido"]
long["transacoes_recusadas"] = [v[(v.setor == s) & (v.faixa_horaria == f)].transacoes_recusadas.sum() for s, f in zip(long.setor, long.faixa_horaria)]
long["relatos_problema"] = [relatos.loc[s, f] for s, f in zip(long.setor, long.faixa_horaria)]
long["relatos_estoque"] = [((r["local"] == s) & (r.faixa_horaria == f) & (r.tag == "Estoque")).sum() for s, f in zip(long.setor, long.faixa_horaria)]
long["venda_faixa_anterior"] = [vendas.loc[s].shift(1)[f] for s, f in zip(long.setor, long.faixa_horaria)]
long["variacao_pct"] = [variacao.loc[s, f] for s, f in zip(long.setor, long.faixa_horaria)]
long.round(2).to_csv("analise/cruzamento.csv", index=False, encoding="utf-8")

cand = long[long.variacao_pct < 0].sort_values("relatos_problema", ascending=False)
print(cand.round(1).to_string(index=False))

for nome, dados, fmt, cmap, titulo in [
    ("mapa_vendas", vendas, ",.0f", "YlGn", "Vendas (R$) por setor e faixa horária"),
    ("mapa_relatos", relatos, "d", "OrRd", "Relatos de problema (Fila, Estoque, Pagamento)")]:
    plt.figure(figsize=(8, 4.2))
    sns.heatmap(dados, annot=True, fmt=fmt, cmap=cmap, linewidths=.5, cbar=True)
    plt.title(titulo); plt.xlabel("Faixa horária"); plt.ylabel("")
    plt.tight_layout(); plt.savefig(f"imagens/{nome}.png", dpi=150); plt.close()
