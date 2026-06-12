import pandas as pd
import sqlite3
import matplotlib.pyplot as plt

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

"""plt.figure(figsize=(12,65))"""
plt.bar(resultado_df['Categoria'], resultado_df["Media_de_Vendas"], color='#2196F3')
plt.title("As 10 Categorias mais vendidas", fontsize=14, fontweight='bold')
plt.ylabel('Valor Médio de Venda (R$)')
plt.xlabel('Categorias')
plt.xticks(rotation=45, ha='right')
plt.savefig('grafico_barras_categorias.png', bbox_inches='tight')
plt.show()
