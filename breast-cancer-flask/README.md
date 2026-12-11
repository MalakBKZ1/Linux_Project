# TP Linux – Breast Cancer Wisconsin (ISLAB)

**Réalisé par : Bouakez Malak – Master Data Science**

## Travaux réalisés

J'ai réalisé les 3 TP Linux sur le dataset Breast Cancer Wisconsin :

| TP | Sujet | Dossier |
|----|-------|---------|
| TP 1 | Nettoyage et préparation d'un jeu de données (bash / awk) | `TP1_Nettoyage/` |
| TP 2 | Création et exécution d'un programme Python sous Linux (ACP) | `TP2_ACP/` |
| TP 3 | ACP et classification K-Means | `TP3_Classification/` |

## 🔬 Mini-application 

En complément des 3 TP, j'ai développé une **mini application web avec Flask**
qui exploite le dataset nettoyé :

- tableau de bord : répartition des diagnostics, histogrammes par variable ;
- visualisation de l'ACP et du clustering K-Means ;
- insights tirés des données ;
- prédicteur par régression logistique.

Dossier : `breast-cancer-flask/`

### Lancer l'application

    cd breast-cancer-flask
    python3 -m venv venv
    source venv/bin/activate
    pip install -r requirements.txt
    python app.py

Puis ouvrir http://localhost:5000

> Usage éducatif uniquement, pas un dispositif médical.


