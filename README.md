# Une même donnée, plusieurs interprétations — émissions de CO₂

## Problématique

Quels pays contribuent le plus aux émissions de CO₂, et comment l'interprétation change-t-elle selon l'indicateur et la représentation graphique utilisés ?

## Données

Source : [Our World in Data — CO₂ and Greenhouse Gas Emissions](https://ourworldindata.org/datasets/emissions/owid-co2)

Le script télécharge le CSV public d'Our World in Data au lancement. Il sélectionne automatiquement la dernière année disposant de données pour les deux indicateurs :
- `co2` : émissions annuelles totales de CO₂, en millions de tonnes dans le jeu de données.
- `co2_per_capita` : émissions annuelles de CO₂ par habitant, en tonnes par personne.

Les agrégats géographiques (par exemple continents et monde) sont exclus pour comparer uniquement les pays.

## Méthode et visualisations

Le script produit deux comparaisons des mêmes pays et de la même année :
1. Le classement par émissions totales.
2. Le classement par émissions par habitant.

Il produit également deux graphiques améliorés, avec des barres horizontales, des unités explicites, un ordre décroissant, des valeurs annotées et une échelle linéaire clairement indiquée.

Les résultats numériques exacts (année retenue, pays et valeurs) sont calculés automatiquement à partir de la version du CSV téléchargée. Ils sont enregistrés dans `resultats_top10.csv` et affichés dans le terminal.

## Interprétation

Les deux indicateurs ne répondent pas à la même question. Les émissions totales mettent en évidence le poids global d'un pays dans les rejets annuels. Les émissions par habitant rapportent ces rejets à la population et permettent une comparaison de l'intensité moyenne par personne.

Un pays très peuplé peut donc apparaître très haut dans le classement des émissions totales, mais plus bas dans celui des émissions par habitant. À l'inverse, un pays moins peuplé peut avoir un total limité tout en présentant des émissions par personne élevées.

Il ne faut pas confondre émissions territoriales annuelles et responsabilité historique, ni interpréter une moyenne nationale comme le comportement de chaque habitant.

## Limites

- Les émissions par habitant sont une moyenne nationale : elles ne décrivent pas les inégalités entre habitants.
- Les émissions territoriales ne comptabilisent pas nécessairement les émissions liées aux biens importés comme si elles avaient été produites dans le pays consommateur.
- Le classement dépend de l'année et de la disponibilité des données.
- Les émissions annuelles ne représentent pas les émissions cumulées depuis le début de l'industrialisation.
- Les comparaisons ne démontrent pas à elles seules les causes des écarts observés.

## Règles GoldenViz mobilisées

- **Trier les barres** : classement décroissant pour faciliter la comparaison.
- **Limiter le nombre de catégories** : affichage du Top 10 plutôt que de tous les pays.
- **Afficher les unités** : tonnes de CO₂ et tonnes par habitant clairement précisées.
- **Étiqueter directement les valeurs** : valeurs affichées au bout des barres.
- **Éviter les effets inutiles** : pas de 3D ni de décoration superflue.
- **Utiliser une échelle adaptée** : échelle linéaire et axe partant de zéro pour comparer les longueurs.

## Lancer le projet

```bash
pip install -r requirements.txt
python analyse_co2.py
```

Le script télécharge les données et crée automatiquement les quatre images PNG ainsi que le fichier `resultats_top10.csv`.

## Fichiers

- `analyse_co2.py` : téléchargement, préparation, analyse et graphiques.
- `requirements.txt` : dépendances Python.
- `resultats_top10.csv` : tableau de résultats généré après exécution.
- `emissions_totales_brut.png` et `emissions_habitant_brut.png` : deux premières visualisations.
- `emissions_totales_ameliore.png` et `emissions_habitant_ameliore.png` : versions améliorées.
