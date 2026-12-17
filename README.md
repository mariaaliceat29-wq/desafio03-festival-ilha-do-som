# Desafio 03: O Mistério do Festival Ilha do Som

## 1. Squad
| Integrante | Trilha |
|---|---|
| Maria Alice | Ciência de Dados |
| Emilly | Ciência de Dados |
| Karoliny | Ciência de Dados |
| Radhyja | Ciência de Dados |
| Rebeca | Ciência de Dados |
| Raislan | Automação |

## 2. Ferramenta usada
Google Sheets

## 3. Planilha do squad
https://docs.google.com/spreadsheets/d/1Z6Y6Zw8AvaMAGlkSePmda1-EEALNNWzUpTl88oZDdrg/edit (compartilhada como "Qualquer pessoa com o link: Leitor")

## 4. Como fizemos
- **Tratamento das vendas:** remoção de duplicatas, padronização de setores e faixas horárias, conversão de "R$ 710,78" para número, conferência com a aba LEIA-ME.
- **Preparação dos relatos:** coluna `faixa_horaria` a partir de `data_hora`; filtro de Fila, Estoque e Pagamento nos 4 pontos de venda.
- **Cruzamento:** SOMASES (vendas) e CONT.SES (relatos) por local e faixa horária.
- **Mapas de calor:** formatação condicional em escala de cores.
- **Variação de vendas:** comparação de cada faixa com a anterior do mesmo local.

## 5. Mapas de calor
![Mapa de vendas](imagens/mapa_vendas.png)
![Mapa de relatos](imagens/mapa_relatos.png)

## 6. Respostas às 3 perguntas
**1. Em qual horário e setor houve mais reclamação?**
Praça de Alimentação, das 20h às 22h: **10 dos 39 relatos de problema** (Fila, Estoque e Pagamento). Em seguida vêm Bar Central 22h–00h (5) e Bar Palco Principal 20h–22h (5).

**2. Qual foi o principal motivo das reclamações em cada local?** (relatos de problema, os dois dias somados)

| Local | Principal motivo | Relatos (Fila / Estoque / Pagamento) |
|---|---|---|
| Bar Central | Fila | 5 / 4 / 3 |
| Bar Lagoa | Fila e Pagamento (empate) | 3 / 1 / 3 |
| Bar Palco Principal | Pagamento | 3 / 2 / 4 |
| Praça de Alimentação | Estoque | 3 / 5 / 3 |

No festival inteiro, Fila é a tag mais frequente (14), seguida de Pagamento (13) e Estoque (12). Mas ela não é a que mais custou dinheiro (pergunta 3).

**3. Onde e quando as reclamações coincidem com a queda nas vendas?**
**Praça de Alimentação, 20h–22h.** As vendas caíram **18,5%** em relação às 18h–20h (R$ 33.803,26 para R$ 27.538,66) e a faixa concentra 10 relatos de problema. Nela:
- as transações recusadas foram **58**, contra 9 na faixa anterior;
- às 21h00, nos dois dias, as vendas despencaram (19 e 31 vendas, contra 88 a 121 nas meias horas vizinhas) e as transações recusadas foram 26 e 25, o que bate com os relatos de "sistema caiu";
- o estoque zerou em todos os registros da faixa (8 de 8), o que bate com os relatos de falta de arroz de cuxá, camarão e peixe.

Atenção: as quedas das 22h–00h (Bar Central -33,9%, Palco Principal -20,0%, Praça -21,0%, Lagoa -13,7%) acontecem em todos os setores, o que sugere queda natural de público no fim do festival. Por isso o critério do tutorial (mais relatos entre as faixas com queda) aponta a Praça às 20h–22h, e não o Bar Central às 22h–00h.

Ranking de candidatos (faixas em que as vendas caíram): Praça 20h–22h (10 relatos), Bar Central 22h–00h (5), Bar Palco Principal 22h–00h (3), Praça 22h–00h (1), Bar Lagoa 22h–00h (1).

## 7. Resumo
| ponto_critico | principal_motivo | qtd_relatos_ponto_critico | variacao_vendas | recomendacoes |
|---|---|---|---|---|
| Praça de Alimentação, 20h - 22h | Estoque | 10 | -18,5% | Ver seção 8 |

Fila e Pagamento aparecem logo atrás de Estoque no ponto crítico (3 relatos cada, contra 4 de Estoque).

## 8. Recomendações para a diretoria
1. Reforçar o estoque da Praça de Alimentação antes das 20h, principalmente dos pratos mais procurados (arroz de cuxá, camarão, peixe e caranguejo), com reposição programada no pico das 20h às 22h, quando o estoque zerou em todos os registros.
2. Criar um plano de contingência para o sistema de pagamento e de fichas: o sistema falhou às 21h nos dois dias (26 e 25 transações recusadas em meia hora), então é preciso testar a carga antes do evento e ter maquininhas e caixas de reserva para o pico.
3. Manter todos os caixas abertos nos horários de pico (na Praça, os caixas caíram de 6 para 4 às 20h30 no dia 14) e reforçar o Bar Central das 18h às 20h, onde quase sempre havia só 2 caixas abertos (7 das 8 meias horas) e a fila foi o principal motivo das desistências.

## Arquivos de apoio
- `analise/cruzamento.csv`: tabela cruzada por setor e faixa horária (vendas, recusadas, relatos, variação).
- `analise/conferencia_cruzamento.py`: script que reproduz o cruzamento, os mapas e o ponto crítico a partir dos CSVs.
- `analise/planilha_squad.xlsx`: planilha com as abas Vendas, Relatos, Cruzamento (com os dois mapas de calor) e Resumo, gerada pelo script `analise/gerar_planilha_squad.py` a partir dos CSVs de `dados/`.
- `analise/gerar_planilha_squad.py`: script que monta o `.xlsx`.

## 9. Participação do squad
Registro do que consta nos arquivos do repositório e na planilha do squad em 16/12/2026.

| Integrante | Trilha | O que fez |
|---|---|---|
| Maria Alice (Pessoa 1) | Ciência de Dados | Cópia da planilha do squad e link aberto para leitura; criação do repositório público e da estrutura de pastas; README; envio dos arquivos de dados, imagens e análise ao GitHub; convites de colaborador; aba Resumo (A2:E2) e fórmulas da aba Cruzamento na planilha. |
| Emilly (Pessoa 2) | Ciência de Dados | Colaboradora do repositório. |
| Karoliny (Pessoa 3) | Ciência de Dados | Colaboradora do repositório. |
| Radhyja (Pessoa 4) | Ciência de Dados | Sem registro nos arquivos. |
| Rebeca (Pessoa 5) | Ciência de Dados | Sem registro nos arquivos. |
| Raislan (Pessoa 6) | Automação | Colaborador do repositório. |

A aba `Vendas_limpa` (128 linhas, sem duplicatas, com a coluna `valor_numero`) existe na planilha, com autor não identificado.

**Apoio de IA:** a limpeza de `vendas_tratada.csv`, o `relatos.csv` provisório (a partir da planilha oficial de relatos), o cruzamento, os mapas de calor, o ponto crítico, as respostas, as recomendações e o `planilha_squad.xlsx` foram preparados com apoio do assistente de IA Claude e conferidos com os números da aba LEIA-ME (128 linhas, R$ 225.993,47, 339 transações recusadas, 49 relatos e 39 de problema). O `relatos.csv` é provisório e deve ser trocado pelo exportado depois que a Automação rodar.

A tabela mostra apenas o que consta nos arquivos. Contribuições feitas fora deles (reuniões, conferências, testes) podem ser acrescentadas pelo grupo. Quem não participou deve ser informado junto com a entrega e fica sem a pontuação do desafio.
