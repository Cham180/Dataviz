# Une même donnée, plusieurs interprétations — émissions de CO₂

## Problématique

Quels pays contribuent le plus aux émissions de CO₂, et comment l'interprétation change-t-elle selon l'indicateur et la représentation graphique utilisés ?

## Données

Source : [Our World in Data — CO₂ and Greenhouse Gas Emissions](https://ourworldindata.org/datasets/emissions/owid-co2)

Le script télécharge le CSV public d'Our World in Data au lancement. Il sélectionne automatiquement la dernière année disposant de données pour les deux indicateurs.

- `co2` : émissions annuelles totales de CO₂, en millions de tonnes dans le jeu de données.
- `co2_per_capita` : émissions annuelles de CO₂ par habitant, en tonnes par personne.

Les agrégats géographiques (continents, régions et monde) sont exclus grâce au filtrage des codes ISO. Certains territoires restent présents dans le classement par habitant.

## Méthode et visualisations

L'analyse porte sur l'année 2025 et compare deux indicateurs :

1. Les émissions annuelles totales de CO₂.
2. Les émissions annuelles de CO₂ par habitant.

Pour chaque indicateur, deux graphiques sont produits : une première représentation et une version améliorée.

### 1. Émissions totales de CO₂

![Graphique des émissions totales](emissions_totales_ameliore.png)

La Chine arrive largement en tête avec environ 12 417 millions de tonnes de CO₂, suivie des États-Unis avec environ 5 036 millions de tonnes et de l'Inde avec environ 3 203 millions de tonnes.

Ce classement met en évidence le poids global des grands pays dans les émissions annuelles.

### 2. Émissions de CO₂ par habitant

![Graphique des émissions par habitant](emissions_habitant_ameliore.png)

Le Qatar arrive en tête avec environ 31,5 tonnes de CO₂ par habitant. Il est suivi du Brunei avec 23,2 tonnes et de Bahreïn avec 22,5 tonnes.

Ce classement est très différent du précédent. La Chine et les États-Unis, qui occupent les premières places en émissions totales, ne figurent plus dans ce Top 10.

## Interprétation

Les deux indicateurs ne répondent pas à la même question.

Les émissions totales mettent en évidence le poids global d'un pays dans les rejets annuels. Elles dépendent notamment de la taille de sa population et de son activité économique.

Les émissions par habitant rapportent les émissions à la population. Elles permettent donc de comparer les niveaux moyens d'émissions par personne.

Les résultats montrent que le classement change fortement selon l'indicateur choisi. La Chine domine les émissions totales, tandis que le Qatar arrive en première position pour les émissions par habitant.

Cela montre qu'un pays peut être très émetteur au niveau mondial sans avoir les émissions par habitant les plus élevées.

Il ne faut toutefois pas confondre émissions territoriales annuelles et responsabilité historique, ni interpréter une moyenne nationale comme le comportement de chaque habitant.

## Limites

- Les émissions par habitant sont une moyenne nationale : elles ne décrivent pas les inégalités entre habitants.
- Les émissions territoriales ne comptabilisent pas nécessairement les émissions liées aux biens importés comme si elles avaient été produites dans le pays consommateur.
- Le classement dépend de l'année et de la disponibilité des données.
- Les émissions annuelles ne représentent pas les émissions cumulées depuis le début de l'industrialisation.
- Certains territoires apparaissent dans le classement par habitant et ne sont pas des pays souverains.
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
- `emissions_totales_brut.png` et `emissions_habitant_brut.png` : premières visualisations.
- `emissions_totales_ameliore.png` et `emissions_habitant_ameliore.png` : versions améliorées.
