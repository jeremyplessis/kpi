# 🛠️ Documentation technique

Ce volet s'adresse aux personnes qui développent ou maintiennent l'application.
Retour à l'[index général](../README.md).

## 📑 Table des matières

| Document | Contenu |
|---|---|
| [`analyse-classeur-excel.md`](analyse-classeur-excel.md) | 📊 Analyse du classeur `KPI.xlsx` d'origine : onglets, règles de calcul observées, valeurs témoins pour les tests |
| [`architecture.md`](architecture.md) | 🏗️ Architecture de l'application : décisions actées, stack technique, modèle de données SQLite, indicateurs, feuille de route |
| [`import-initial.md`](import-initial.md) | 📥 Guide de l'import initial du classeur vers SQLite et tests associés |

## 🔗 Lectures croisées

- Les règles de calcul détaillées dans l'[analyse du classeur](analyse-classeur-excel.md)
  sont implémentées par le moteur décrit dans l'[architecture](architecture.md).
- La procédure d'[import initial](import-initial.md) s'appuie sur le modèle de données
  défini dans l'[architecture](architecture.md).
