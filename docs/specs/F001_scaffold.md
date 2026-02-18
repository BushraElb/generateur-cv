# Spécification Technique : F001 - Scaffold & Home Page

## Objectif
Mettre en place la structure de base de l'application Streamlit et la page d'accueil.

## Architecture
- `src/main.py` : Point d'entrée unique de l'application.
- `requirements.txt` : Liste des dépendances.

## Bibliothèques
- `streamlit` : Framework UI.

## Structure du Code
1. Configuration de la page (`st.set_page_config`).
2. Style CSS personnalisé pour une esthétique premium.
3. Sidebar pour la navigation future.
4. Contenu principal : Titre, Sous-titre et Instructions.

## Pseudo-code / Structure
```python
import streamlit as st

# Configuration
st.set_page_config(page_title="Générateur de CV AI", layout="wide")

# UI Logic
st.title("Générateur de CV AI 🚀")
st.markdown("Bienvenue dans votre outil de création de CV moderne...")
```
