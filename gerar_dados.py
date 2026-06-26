import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import os

np.random.seed(42)

# Configurações
meses = pd.date_range(start='2024-01-01', end='2024-12-01', freq='MS')
produtos = ['Fundo Renda Fixa', 'Fundo Multimercado', 'Fundo Ações', 'Previdência']
regioes = ['SP', 'RJ', 'MG', 'RS', 'PR']
assessores = ['Ana Lima', 'Carlos Souza', 'Fernanda Costa', 'Rafael Mendes', 'Julia Rocha']

# ---- 1. Captação mensal por produto ----
rows = []
for mes in meses:
    for produto in produtos:
        base = {'Fundo Renda Fixa': 800, 'Fundo Multimercado': 600,
                'Fundo Ações': 400, 'Previdência': 500}[produto]
        crescimento = 1 + (meses.get_loc(mes) * 0.015)
        captacao = round(base * crescimento * np.random.uniform(0.85, 1.15) * 1000, 2)
        resgate   = round(captacao * np.random.uniform(0.3, 0.6), 2)
        rows.append({
            'mes': mes.strftime('%b/%Y'),
            'mes_label': mes.strftime('%b/%Y'),
            'produto': produto,
            'captacao': captacao,
            'resgate': resgate,
            'resultado_liquido': round(captacao - resgate, 2),
            'novos_clientes': np.random.randint(10, 80)
        })
df_mensal = pd.DataFrame(rows)

# ---- 2. Performance por assessor ----
rows2 = []
for assessor in assessores:
    meta = np.random.randint(800, 1500) * 1000
    realizado = round(meta * np.random.uniform(0.75, 1.25), 2)
    rows2.append({
        'assessor': assessor,
        'meta': meta,
        'realizado': realizado,
        'atingimento_pct': round((realizado / meta) * 100, 1),
        'novos_clientes': np.random.randint(20, 120),
        'ticket_medio': round(realizado / np.random.randint(30, 100), 2)
    })
df_assessores = pd.DataFrame(rows2)

# ---- 3. Distribuição por região ----
rows3 = []
for regiao in regioes:
    for produto in produtos:
        rows3.append({
            'regiao': regiao,
            'produto': produto,
            'captacao': round(np.random.lognormal(12, 0.5), 2),
            'clientes': np.random.randint(50, 300)
        })
df_regioes = pd.DataFrame(rows3)

# ---- 4. KPIs gerais ----
df_kpis = pd.DataFrame([{
    'total_captacao': df_mensal['captacao'].sum(),
    'total_resgate': df_mensal['resgate'].sum(),
    'resultado_liquido_total': df_mensal['resultado_liquido'].sum(),
    'total_novos_clientes': df_mensal['novos_clientes'].sum(),
    'ticket_medio_geral': round(df_assessores['ticket_medio'].mean(), 2),
    'meta_atingida_pct': round(df_assessores['atingimento_pct'].mean(), 1)
}])

# ---- Salvar ----
os.makedirs('data', exist_ok=True)
with pd.ExcelWriter('data/relatorio_financeiro.xlsx', engine='openpyxl') as writer:
    df_mensal.to_excel(writer, sheet_name='Captacao_Mensal', index=False)
    df_assessores.to_excel(writer, sheet_name='Assessores', index=False)
    df_regioes.to_excel(writer, sheet_name='Regioes', index=False)
    df_kpis.to_excel(writer, sheet_name='KPIs', index=False)

print("✓ Arquivo gerado: data/relatorio_financeiro.xlsx")
print(f"\nKPIs gerais:")
print(f"  Captação total:     R$ {df_kpis['total_captacao'][0]:,.2f}")
print(f"  Resultado líquido:  R$ {df_kpis['resultado_liquido_total'][0]:,.2f}")
print(f"  Novos clientes:     {df_kpis['total_novos_clientes'][0]}")
print(f"  Meta atingida:      {df_kpis['meta_atingida_pct'][0]}%")