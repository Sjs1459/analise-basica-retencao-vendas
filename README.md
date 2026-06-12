# Análise de Retenção de Clientes e Média de Vendas por Categoria

## 📌 Sobre o Projeto
Este é um estudo prático de Análise de Dados focado em compreender o comportamento de compra dos clientes e a saúde financeira das vendas. O objetivo principal foi extrair dados brutos, transformá-los em informações úteis e criar visualizações que facilitem a tomada de decisão.

## 🛠️ Tecnologias Utilizadas
* **Linguagem:** Python
* **Banco de Dados:** SQL (via `sqlite3`)
* **Manipulação de Dados:** Pandas
* **Visualização:** Matplotlib

## 📂 Estrutura dos Arquivos
O projeto foi dividido em scripts modulares para separar as regras de negócio:
* `Ativos_e_inativos.py`: Script responsável por classificar a base de clientes, identificando quem são os compradores ativos e quais estão inativos, utilizando cruzamento de dados.
* `margem_de_lucro.py`: Código focado em calcular o retorno financeiro das operações, abatendo custos e encontrando a margem real de cada venda.

## 📊 Resultados e Visualizações
Abaixo está o dashboard gerado pelas análises, consolidando as métricas de retenção e lucratividade:

![Dashboard de Análise](dashbord.png)

## 💡 Principais Aprendizados (Insights)
* **Consultas SQL Relacionais:** Utilização prática de `INNER JOIN` para cruzar tabelas relacionais no banco de dados, garantindo a integridade e a precisão na extração do histórico de dados para a análise de clientes.
* **Limpeza e Agrupamento:** Uso avançado da biblioteca Pandas para tratar valores e agrupar categorias de clientes de forma eficiente.
* **Storytelling com Dados:** Tradução de tabelas numéricas para gráficos visuais com Matplotlib, facilitando a leitura dos resultados.
