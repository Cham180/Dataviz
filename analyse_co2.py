import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

URL = "https://catalog.ourworldindata.org/emissions/owid_co2/owid_co2.csv"
OUT = Path(".")
TOP_N = 10

def main():
    print("Téléchargement des données Our World in Data...")
    df = pd.read_csv(URL)

    required = {"country", "iso_code", "year", "co2", "co2_per_capita"}
    missing = required - set(df.columns)
    if missing:
        raise ValueError(f"Colonnes absentes du CSV : {sorted(missing)}")

    data = df[["country", "iso_code", "year", "co2", "co2_per_capita"]].copy()
    data["iso_code"] = data["iso_code"].fillna("").astype(str).str.strip()
    data = data[data["iso_code"].str.fullmatch(r"[A-Z]{3}")].copy()
    data["year"] = pd.to_numeric(data["year"], errors="coerce")
    data["co2"] = pd.to_numeric(data["co2"], errors="coerce")
    data["co2_per_capita"] = pd.to_numeric(data["co2_per_capita"], errors="coerce")

    # Exclure les agrégats (World, continents, régions) :
    # le fichier récent utilise isic_section ou des métadonnées variables ;
    # on garde les lignes pays présentes dans le fichier de référence OWID.
    aggregates = {
        "World", "Africa", "Asia", "Europe", "North America",
        "South America", "Oceania", "European Union", "High-income countries",
        "Low-income countries", "Lower-middle-income countries",
        "Upper-middle-income countries"
    }
    data = data[~data["country"].isin(aggregates)]

    valid_years = data.dropna(subset=["co2", "co2_per_capita"]).groupby("year").size()
    if valid_years.empty:
        raise ValueError("Aucune année avec les deux indicateurs disponibles.")
    year = int(valid_years.index.max())

    current = data[data["year"] == year].dropna(subset=["co2", "co2_per_capita"]).copy()
    total = current.nlargest(TOP_N, "co2").sort_values("co2", ascending=True)
    capita = current.nlargest(TOP_N, "co2_per_capita").sort_values("co2_per_capita", ascending=True)

    # Export des données utilisées pour permettre la vérification des chiffres.
    result = pd.concat([
        total.assign(indicateur="Émissions totales").rename(columns={"co2": "valeur"}),
        capita.assign(indicateur="Émissions par habitant").rename(columns={"co2_per_capita": "valeur"})
    ], ignore_index=True)
    result[["country", "year", "indicateur", "valeur"]].to_csv(
        OUT / "resultats_top10.csv", index=False, encoding="utf-8-sig"
    )

    def chart(frame, column, title, xlabel, filename, improved):
        fig, ax = plt.subplots(figsize=(11, 7))
        bars = ax.barh(frame["country"], frame[column])
        ax.set_title(title, loc="left", fontsize=15, weight="bold", pad=14)
        ax.set_xlabel(xlabel)
        ax.set_ylabel("")
        ax.grid(axis="x", alpha=0.2 if improved else 0.0)
        ax.set_axisbelow(True)
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)
        if improved:
            ax.spines["left"].set_visible(False)
            ax.spines["bottom"].set_visible(False)
        max_value = frame[column].max()
        ax.set_xlim(0, max_value * 1.18)
        for bar, value in zip(bars, frame[column]):
            label = f"{value:,.1f}".replace(",", " ")
            ax.text(value + max_value * 0.012, bar.get_y() + bar.get_height()/2,
                    label, va="center", fontsize=9)
        fig.text(0.01, 0.01, f"Source : Our World in Data · Année : {year}", fontsize=8)
        fig.tight_layout(rect=(0, 0.04, 1, 1))
        fig.savefig(OUT / filename, dpi=180, bbox_inches="tight")
        plt.close(fig)

    chart(total, "co2",
          f"Top 10 des pays par émissions totales de CO₂ ({year})",
          "Émissions annuelles de CO₂ (millions de tonnes)",
          "emissions_totales_brut.png", False)
    chart(capita, "co2_per_capita",
          f"Top 10 des pays par émissions de CO₂ par habitant ({year})",
          "Tonnes de CO₂ par personne et par an",
          "emissions_habitant_brut.png", False)
    chart(total, "co2",
          f"Émissions totales de CO₂ — Top 10 ({year})",
          "Millions de tonnes de CO₂ par an",
          "emissions_totales_ameliore.png", True)
    chart(capita, "co2_per_capita",
          f"Émissions de CO₂ par habitant — Top 10 ({year})",
          "Tonnes de CO₂ par habitant et par an",
          "emissions_habitant_ameliore.png", True)

    print(f"\nAnnée retenue automatiquement : {year}")
    print("\nTOP 10 — ÉMISSIONS TOTALES")
    print(total[["country", "co2"]].to_string(index=False))
    print("\nTOP 10 — ÉMISSIONS PAR HABITANT")
    print(capita[["country", "co2_per_capita"]].to_string(index=False))
    print("\nFichiers PNG et resultats_top10.csv créés.")

if __name__ == "__main__":
    main()
