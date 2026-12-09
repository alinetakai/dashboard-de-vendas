import pandas as pd
import matplotlib.pyplot as plt


# ==========================================
# 1. LER O ARQUIVO CSV
# ==========================================

df = pd.read_csv("vendas.csv")

print("Dados da loja:")
print(df)


# ==========================================
# 2. CRIAR A COLUNA FATURAMENTO
# ==========================================

df["Faturamento"] = df["Preço"] * df["Quantidade"]


# ==========================================
# 3. ANÁLISE DOS DADOS
# ==========================================

# Média dos preços
media_precos = df["Preço"].mean()

# Produto mais caro
produto_mais_caro = df.loc[df["Preço"].idxmax()]

# Produto mais vendido
produto_mais_vendido = df.loc[df["Quantidade"].idxmax()]

# Faturamento total
faturamento_total = df["Faturamento"].sum()


# ==========================================
# 4. MOSTRAR OS RESULTADOS
# ==========================================

print("\n===== RELATÓRIO DA LOJA =====")

print(f"\nMédia dos preços: R$ {media_precos:.2f}")

print(
    f"\nProduto mais caro: {produto_mais_caro['Produto']} "
    f"(R$ {produto_mais_caro['Preço']:.2f})"
)

print(
    f"\nProduto mais vendido: {produto_mais_vendido['Produto']} "
    f"({produto_mais_vendido['Quantidade']} unidades)"
)

print(f"\nFaturamento total: R$ {faturamento_total:.2f}")


# ==========================================
# 5. GRÁFICO - QUANTIDADE VENDIDA
# ==========================================

plt.figure(figsize=(8, 5))

plt.bar(df["Produto"], df["Quantidade"])

plt.title("Quantidade Vendida por Produto")
plt.xlabel("Produto")
plt.ylabel("Quantidade Vendida")

plt.xticks(rotation=45)

plt.tight_layout()
plt.show()


# ==========================================
# 6. GRÁFICO - FATURAMENTO
# ==========================================

plt.figure(figsize=(8, 5))

plt.bar(df["Produto"], df["Faturamento"])

plt.title("Faturamento por Produto")
plt.xlabel("Produto")
plt.ylabel("Faturamento (R$)")

plt.xticks(rotation=45)

plt.tight_layout()
plt.show()


# ==========================================
# 7. RELATÓRIO INTERPRETATIVO
# ==========================================

print("\n===== INTERPRETAÇÃO DOS RESULTADOS =====")

print(
    f"A loja possui um preço médio de R$ {media_precos:.2f} "
    f"entre os produtos analisados."
)

print(
    f"O produto mais caro é {produto_mais_caro['Produto']}, "
    f"com preço de R$ {produto_mais_caro['Preço']:.2f}."
)

print(
    f"O produto mais vendido é {produto_mais_vendido['Produto']}, "
    f"com {produto_mais_vendido['Quantidade']} unidades vendidas."
)

print(
    f"Considerando todos os produtos, o faturamento total da loja "
    f"é de R$ {faturamento_total:.2f}."
)