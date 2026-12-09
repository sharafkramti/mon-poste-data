# ventes.py : calculer le chiffre d'affaires par produit des ventes de Café Data
import pandas as pd

# 1. Extraire les données du fichier CSV
ventes = pd.read_csv("donnees/ventes_cafe.csv")
print("Aperçu des données :")
print(ventes.head())
print(f"\nNombre de lignes et de colonnes : {ventes.shape}")

# 2. Calculer le chiffre d'affaires de chaque vente
ventes["ca"] = ventes["quantite"] * ventes["prix_unitaire"]

# 3. Regrouper par produit et trier du plus grand au plus petit
ca_par_produit = ventes.groupby("produit")["ca"].sum().sort_values(ascending=False)

print("\nChiffre d'affaires par produit (en euros) :")
print(ca_par_produit)
print(f"\nChiffre d'affaires total : {ca_par_produit.sum()} euros")