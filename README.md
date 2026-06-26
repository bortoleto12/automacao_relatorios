# Automação de Relatórios Financeiros

Dashboard executivo desenvolvido no Power BI com dados gerados e estruturados via Python,
simulando o ambiente de uma gestora de investimentos.

## Dashboard
![Dashboard](automacao_relatorios.pbix.png)

## O que o projeto faz
- Gera dados financeiros simulados com Python (captação, resgates, performance por assessor)
- Estrutura os dados em Excel com múltiplas abas
- Visualiza os KPIs e análises no Power BI

## Visuais
- **KPI Cards** — Captação Total, Resultado Líquido, Meta Atingida e Novos Clientes
- **Evolução Mensal por Produto** — comparativo entre Fundo Renda Fixa, Multimercado, Ações e Previdência
- **Meta vs Realizado por Assessor** — performance individual da equipe comercial
- **Captação por Região** — distribuição geográfica entre SP, RJ, MG, RS e PR

## Como rodar
```bash
pip install -r requirements.txt
python gerar_dados.py
```
Abrir `automacao_relatorios.pbix` no Power BI Desktop.

## Stack
Python · Pandas · NumPy · Power BI · Excel