import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

conexao = sqlite3.connect('olist.db') 

tabela_pedidos = pd.read_csv("olist_orders_dataset.csv") 
tabela_clientes = pd.read_csv('olist_customers_dataset.csv')

tabela_pedidos.to_sql("pedidos", con=conexao,if_exists='replace', index=False)
tabela_clientes.to_sql("clientes", con=conexao, if_exists='replace', index=False)


query = '''
SELECT
    c.customer_unique_id,
    MAX(p.order_purchase_timestamp) AS ultima_compra
FROM
    pedidos AS p 
INNER JOIN
    clientes AS c ON p.customer_id = c.customer_id
GROUP BY c.customer_unique_id 
'''

resultado_df = pd.read_sql_query(query, conexao)
resultado_df['ultima_compra'] = pd.to_datetime(resultado_df['ultima_compra'])
data_atual_ficticia = resultado_df['ultima_compra'].max()
resultado_df['dias_inativos'] = (data_atual_ficticia - resultado_df['ultima_compra']).dt.days
clientes_churn_df = resultado_df[resultado_df['dias_inativos'] > 90]
clientes_ativos_df = resultado_df[resultado_df['dias_inativos'] < 90]
clientes_churn_df.to_csv("clientes_churn.csv", index = False)
clientes_ativos_df.to_csv("clientes_ativos.csv", index = False)

tabela_clientes_churn = pd.read_csv("clientes_churn.csv")
tabela_clientes_churn.to_sql("clientesChurn", con=conexao, if_exists='replace', index=False)
tabela_clientes_ativos = pd.read_csv("clientes_ativos.csv")
tabela_clientes_ativos.to_sql("clientesAtivos", con=conexao, if_exists='replace', index=False)


produto_db = sqlite3.connect('produtos.db')

tabela_produtos = pd.read_csv('olist_products_dataset.csv')
tabela_produtos.to_sql('produtos', con=produto_db, if_exists='replace', index=False)
tabela_ordem = pd.read_csv('olist_order_items_dataset.csv')
tabela_ordem.to_sql('ordem_produtos', con=produto_db, if_exists='replace', index=False)

query_consulta = '''
SELECT  p.product_category_name as 'Categoria',   
        AVG(o.price) as Media_de_Vendas 
FROM produtos as p
INNER JOIN ordem_produtos as o ON p.product_id = o.product_id 
GROUP BY Categoria
ORDER BY Media_de_Vendas DESC LIMIT 10
'''

resultado_df = pd.read_sql_query(query_consulta, produto_db)
# 1. Cria as regras de tradução (De : Para)
dicionario_traducao = {
    'cama_mesa_banho': 'Cama/Banho',
    'construcao_ferramentas_seguranca' : 'Materiais/Ferramentas',
    'telefonia_fixa' :'Telefone',
    'portateis_cozinha_e_preparadores_de_alimentos': 'Portateis p/ cozinha',
    'agro_industria_e_comercio' : 'Agro',
    'eletrodomesticos_2' : 'Eletrodomesticos',
    'portateis_casa_forno_e_cafe' :'Portateis p/ casa',
    'informatica_acessorios': 'T.I.',
    'relogios_presentes': 'Relógios',
    'utilidades_domesticas': 'Util. Domésticas'
}


resultado_df['Categoria'] = resultado_df['Categoria'].replace(dicionario_traducao)

fig, ax = plt.subplots(nrows=1, ncols=2,figsize=(15,6))
ax[0].barh(resultado_df['Categoria'], resultado_df["Media_de_Vendas"], color="#4A90E2")
ax[0].set_title("As 10 Categorias mais vendidas", fontsize=14, fontweight='bold')
ax[0].set_ylabel('Valor Médio de Venda (R$)')
ax[0].set_xlabel('Categorias')


qtd_ativos = len(clientes_ativos_df)
qtd_churn = len(clientes_churn_df)
valores = [qtd_ativos, qtd_churn]
categorias = ['Clientes Ativos', 'Clientes Perdidos (Churn)']

ax[1].pie(valores, labels=categorias, autopct='%1.1f%%', colors=["#27AE60", "#E74C3C"])
ax[1].set_title('Status de Retenção da Loja')

plt.tight_layout()
plt.savefig('dashbord.png', bbox_inches='tight')
plt.show()

# Print final da tabela de categorias
print(resultado_df)