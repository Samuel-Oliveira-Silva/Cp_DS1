import pandas as pd
import matplotlib.pyplot as plt

# 1. Carregar os dados
df = pd.read_csv('online_sales_data.csv')

# 2. Mostrar as primeiras 5 linhas (head)
print("--- Primeiras 5 linhas ---")
print(df.head())

# 3. Mostrar resumo técnico (info)
print("\n--- Resumo Técnico ---")
df.info()

# 4. Porcentagem de nulos por coluna
print("\n--- Porcentagem de Nulos ---")
print(df.isnull().mean() * 100)

# Escolhendo as variáveis Unit Price e Total Revenue
variaveis = ['Unit Price', 'Total Revenue']

for var in variaveis:
    print(f"\n--- Estatísticas para: {var} ---")
    print(f"Média: {df[var].mean():.2f}")
    print(f"Mediana: {df[var].median():.2f}")
    print(f"Variância Amostral: {df[var].var(ddof=1):.2f}")
    print(f"Desvio-Padrão Amostral: {df[var].std(ddof=1):.2f}")


# Criando um histograma para Unit Price
import matplotlib.pyplot as plt

# Histograma de Unit Price
plt.figure(figsize=(8, 5))
plt.hist(df['Unit Price'], bins='auto', color='skyblue', edgecolor='black')
plt.title('Histograma: Preço Unitário dos Produtos')
plt.xlabel('Preço (USD)')
plt.ylabel('Frequência (Quantidade de Vendas)')
plt.grid(axis='y', alpha=0.3)
plt.show()

# Calculando a correlação entre Preço e Receita
correlacao = df['Unit Price'].corr(df['Total Revenue'])
print(f"\nCorrelação entre Unit Price e Total Revenue: {correlacao:.2f}")

# Criando o Scatterplot
plt.figure(figsize=(8, 5))
plt.scatter(df['Unit Price'], df['Total Revenue'], alpha=0.5, color='green')
plt.title('Scatterplot: Unit Price vs Total Revenue')
plt.xlabel('Unit Price (USD)')
plt.ylabel('Total Revenue (USD)')
plt.grid(True, linestyle='--', alpha=0.6)
plt.show()



# Escolhendo Unit Price para análise de outliers
feature = 'Unit Price'

Q1 = df[feature].quantile(0.25)
Q3 = df[feature].quantile(0.75)
IQR = Q3 - Q1

limite_inferior = Q1 - 1.5 * IQR
limite_superior = Q3 + 1.5 * IQR

outliers = df[(df[feature] < limite_inferior) | (df[feature] > limite_superior)]

print(f"Limite Superior (Tukey): {limite_superior:.2f}")
print(f"Quantidade de outliers encontrados: {len(outliers)}")

# Criando um DataFrame sem os outliers para comparação
df_sem_outliers = df[df['Unit Price'] <= limite_superior]

plt.figure(figsize=(12, 5))

# Boxplot 1: Com Outliers
plt.subplot(1, 2, 1)
plt.boxplot(df['Unit Price'], vert=True)
plt.title('Boxplot: Unit Price (Original)')
plt.ylabel('Preço (USD)')

# Boxplot 2: Sem Outliers
plt.subplot(1, 2, 2)
plt.boxplot(df_sem_outliers['Unit Price'], vert=True)
plt.title('Boxplot: Unit Price (Sem Outliers)')
plt.ylabel('Preço (USD)')

plt.tight_layout()
plt.show()