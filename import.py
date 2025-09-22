import matplotlib.pyplot as plt

# Dados para gráficos
# Materiais utilizados
materiais = ['PET', 'PP', 'Acrílico', 'Outros']
uso_materiais = [45, 35, 15, 5]

# Tendência de crescimento 2026 (simulada)
anos = ['2022', '2023', '2024', '2025', '2026']
crescimento = [100, 120, 135, 150, 180]

# Distribuição por capacidade
capacidades = ['150ml', '200ml', '250ml', '300ml', '350ml', '500ml', '1000ml+']
freq_capacidades = [180, 320, 280, 250, 200, 150, 80]

# Impacto sazonal
eventos = ['Carnaval', 'Páscoa', 'Festa Junina', 'Dia das Mães', 'Natal']
impacto = [15, 25, 30, 20, 40]

# Criar figura com 4 gráficos
fig, axs = plt.subplots(2, 2, figsize=(16, 12))
fig.suptitle('Análise Prafesta - Materiais, Crescimento e Mercado', fontsize=20, fontweight='bold')

# Materiais utilizados
axs[0,0].pie(uso_materiais, labels=materiais, autopct='%1.1f%%', startangle=90, 
             colors=['#FF6B6B','#4ECDC4','#45B7D1','#CDB4DB'])
axs[0,0].set_title('Materiais Utilizados', fontweight='bold')

# Tendência de crescimento até 2026
axs[0,1].plot(anos, crescimento, marker='o', linewidth=3, color='#2E86AB')
axs[0,1].fill_between(anos, crescimento, alpha=0.3, color='#2E86AB')
axs[0,1].set_title('Tendência Crescimento até 2026', fontweight='bold')
axs[0,1].set_ylabel('Índice de Vendas')
axs[0,1].grid(True, alpha=0.3)

# Distribuição por capacidade
axs[1,0].bar(capacidades, freq_capacidades, color='#9C27B0')
axs[1,0].set_title('Distribuição por Capacidade', fontweight='bold')
axs[1,0].set_xlabel('Capacidade (ml)')
axs[1,0].set_ylabel('Frequência')

# Impacto sazonal
bars = axs[1,1].bar(eventos, impacto, color='#FF9800')
axs[1,1].set_title('Impacto Sazonal nas Vendas', fontweight='bold')
axs[1,1].set_ylabel('% de Aumento')
axs[1,1].set_xlabel('Eventos')
for i, v in enumerate(impacto):
    axs[1,1].text(i, v + 1, f'{v}%', ha='center', fontweight='bold')

plt.tight_layout(rect=[0, 0, 1, 0.96])
plt.show()
