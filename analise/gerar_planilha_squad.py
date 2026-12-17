"""Gera analise/planilha_squad.xlsx (abas Vendas, Relatos, Cruzamento, Resumo) a partir dos CSVs."""
import pandas as pd
from openpyxl import Workbook
from openpyxl.formatting.rule import ColorScaleRule
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.drawing.image import Image

F = ["16h - 18h", "18h - 20h", "20h - 22h", "22h - 00h"]
S = ["Bar Central", "Bar Lagoa", "Bar Palco Principal", "Praça de Alimentação"]
v = pd.read_csv("dados/vendas_tratada.csv")
r = pd.read_csv("dados/relatos.csv", dtype={"id_relato": str})
cz = pd.read_csv("analise/cruzamento.csv")
bold = Font(bold=True); head = PatternFill("solid", fgColor="D9E1F2")
wb = Workbook()

ws = wb.active; ws.title = "Vendas"
ws.append(list(v.columns) + ["valor_numero"])
for row in v.itertuples(index=False):
    q = None if pd.isna(row.qtd_vendas) else int(row.qtd_vendas)
    ws.append([row.data, row.setor, row.horario, row.faixa_horaria, row.caixas_abertos, q,
               row.valor_vendido, row.transacoes_recusadas, row.estoque_zerado, row.valor_vendido])
    ws.cell(ws.max_row, 7).number_format = 'R$ #,##0.00'; ws.cell(ws.max_row, 10).number_format = '#,##0.00'

ws = wb.create_sheet("Relatos")
ws.append(list(r.columns))
for row in r.itertuples(index=False): ws.append(list(row))

ws = wb.create_sheet("Cruzamento")
cols = ["setor", "faixa_horaria", "valor_vendido", "transacoes_recusadas", "relatos_problema", "relatos_estoque", "venda_faixa_anterior", "variacao"]
ws.append(cols)
for row in cz.itertuples(index=False):
    var = None if pd.isna(row.variacao_pct) else round(row.variacao_pct / 100, 4)
    ws.append([row.setor, row.faixa_horaria, row.valor_vendido, row.transacoes_recusadas, row.relatos_problema,
               row.relatos_estoque, None if pd.isna(row.venda_faixa_anterior) else row.venda_faixa_anterior, var])
    ws.cell(ws.max_row, 3).number_format = 'R$ #,##0.00'; ws.cell(ws.max_row, 7).number_format = 'R$ #,##0.00'
    ws.cell(ws.max_row, 8).number_format = '0.0%'
def mapa(top, titulo, col, cor):
    ws.cell(top, 11, titulo).font = bold
    for j, f in enumerate(F): ws.cell(top + 1, 12 + j, f).font = bold
    for i, s in enumerate(S):
        ws.cell(top + 2 + i, 11, s).font = bold
        for j, f in enumerate(F):
            x = cz[(cz.setor == s) & (cz.faixa_horaria == f)][col].iloc[0]
            c = ws.cell(top + 2 + i, 12 + j, float(x)); c.number_format = '#,##0' if col == "valor_vendido" else '0'
    ws.conditional_formatting.add(f"L{top+2}:O{top+5}", ColorScaleRule(start_type="min", start_color="FFFFFF", end_type="max", end_color=cor))
mapa(1, "Mapa de calor: vendas (R$)", "valor_vendido", "2E8B57")
mapa(9, "Mapa de calor: relatos de problema (Fila, Estoque, Pagamento)", "relatos_problema", "C0392B")
ws.add_image(Image("imagens/mapa_vendas.png"), "K17"); ws.add_image(Image("imagens/mapa_relatos.png"), "K40")

ws = wb.create_sheet("Resumo")
ws.append(["ponto_critico", "principal_motivo", "qtd_relatos_ponto_critico", "variacao_vendas", "recomendacoes"])
rec = ("1) Reforçar o estoque da Praça de Alimentação antes das 20h, principalmente dos pratos mais procurados, com reposição programada no pico das 20h às 22h.\n"
       "2) Criar plano de contingência para o sistema de pagamento e de fichas (falhou às 21h nos dois dias), com testes de carga e equipamentos de reserva.\n"
       "3) Manter todos os caixas abertos nos horários de pico e reforçar o Bar Central das 18h às 20h, onde a fila foi o principal motivo das desistências.")
ws.append(["Praça de Alimentação, 20h - 22h", "Estoque", 10, "-18,5%", rec])
ws["E2"].alignment = Alignment(wrap_text=True, vertical="top"); ws.column_dimensions["E"].width = 90
for a in ws["A1:E1"][0]: a.font = bold; a.fill = head
for w in wb.worksheets:
    for c in w[1]:
        if c.value and w.title != "Cruzamento" or (w.title == "Cruzamento" and c.column <= 8): c.font = bold; c.fill = head
    for col in w.columns:
        L = col[0].column_letter
        if not (w.title == "Resumo" and L == "E") and not (w.title == "Relatos" and L == "G"):
            w.column_dimensions[L].width = max(12, min(30, max(len(str(c.value or "")) for c in col[:60]) + 2))
wb.save("analise/planilha_squad.xlsx")
