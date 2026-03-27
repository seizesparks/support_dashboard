"""
PY1010 – Prosjektoppgave
Support dashboard for MORSE, uke 24

Problemstilling:
Hvordan kan supportavdelingen i MORSE bruke loggført supportdata fra uke 24
til å forstå arbeidsbelastning, samtaleeffektivitet og kundetilfredshet?

Programmet leser data fra en Excel-fil og gjennomfører analyser som viser:
- hvor mange henvendelser som kommer per ukedag
- hvor korte og lange samtalene er
- gjennomsnittlig samtaletid
- hvilke tidsrom på dagen som er mest belastet
- hvor fornøyde kundene er målt med NPS
"""

import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt


# ============================================================
# 1. DESIGN- OG HJELPEFUNKSJONER
# ============================================================

BREDDE = 74


def linje(tegn="═"):
    """Skriver en horisontal linje."""
    print(tegn * BREDDE)


def tittel(tekst):
    """Skriver hovedtittel i en ryddig ramme."""
    print("\n")
    linje()
    print(tekst.center(BREDDE))
    linje()


def undertittel(tekst):
    """Skriver undertittel for ny analyse-del."""
    print(f"\n{tekst}")
    print("─" * len(tekst))


def info_boks(overskrift, linjer):
    """
    Skriver en enkel informasjonsboks i konsollen.
    linjer skal være en liste med tekstlinjer.
    """
    print("\n┌" + "─" * (BREDDE - 2) + "┐")
    print("│ " + overskrift.ljust(BREDDE - 4) + " │")
    print("├" + "─" * (BREDDE - 2) + "┤")
    for linje_tekst in linjer:
        print("│ " + linje_tekst.ljust(BREDDE - 4) + " │")
    print("└" + "─" * (BREDDE - 2) + "┘")


def sekunder_til_tidstekst(sekunder):
    """Gjør om sekunder til formatet tt:mm:ss."""
    timer = int(sekunder // 3600)
    minutter = int((sekunder % 3600) // 60)
    sek = int(sekunder % 60)
    return f"{timer:02d}:{minutter:02d}:{sek:02d}"


def legg_tall_over_stolper(verdier):
    """Skriver tall over stolpene i stolpediagrammet."""
    for i, verdi in enumerate(verdier):
        plt.text(i, verdi + 1, str(verdi), ha="center", fontsize=10)


# ============================================================
# 2. LESE DATA FRA FIL
# ============================================================

def finn_filnavn():
    """
    Finner Excel-filen i samme mappe som programmet.
    """
    mulige_filer = ["support_uke_24.xlsx"]

    for filnavn in mulige_filer:
        if os.path.exists(filnavn):
            return filnavn

    raise FileNotFoundError(
        "Fant ikke Excel-filen. Legg support_uke_24.xlsx i samme mappe som programmet."
    )


def les_data(filnavn):
    """
    Leser data fra Excel-filen og lagrer kolonnene i arrays.
    """
    data = pd.read_excel(filnavn)

    u_dag = data.iloc[:, 0].to_numpy()
    kl_slett = data.iloc[:, 1].to_numpy()
    varighet = data.iloc[:, 2].to_numpy()
    score = data.iloc[:, 3].to_numpy()

    return u_dag, kl_slett, varighet, score


# ============================================================
# 3. DEL B - UKEDAGSANALYSE
# ============================================================

def analyser_ukedager(u_dag):
    """
    Finner antall henvendelser per ukedag og viser stolpediagram.
    """
    tittel("DEL B – ARBEIDSBELASTNING PER UKEDAG")

    dager = ["Mandag", "Tirsdag", "Onsdag", "Torsdag", "Fredag"]
    antall_per_dag = []

    for dag in dager:
        antall = np.sum(u_dag == dag)
        antall_per_dag.append(antall)

    linjer = [f"{dag:<10}: {antall} henvendelser" for dag, antall in zip(dager, antall_per_dag)]
    info_boks("Resultat per ukedag", linjer)

    plt.figure(figsize=(10, 5.5))
    plt.bar(dager, antall_per_dag, edgecolor="black", linewidth=0.8)
    legg_tall_over_stolper(antall_per_dag)
    plt.title("Antall supporthenvendelser per ukedag", fontsize=13, pad=12)
    plt.xlabel("Ukedag")
    plt.ylabel("Antall henvendelser")
    plt.grid(axis="y", alpha=0.25)
    plt.tight_layout()
    plt.show()

    return dager, antall_per_dag


# ============================================================
# 4. DEL C OG D – VARIGHETSANALYSE
# ============================================================

def analyser_varighet(varighet):
    """
    Finner korteste samtale, lengste samtale og gjennomsnittlig samtaletid.
    """
    tittel("DEL C OG D – SAMTALEVARIGHET OG EFFEKTIVITET")

    varighet_td = pd.to_timedelta(varighet)
    varighet_sek = varighet_td.dt.total_seconds()

    minste = np.min(varighet_sek)
    lengste = np.max(varighet_sek)
    gjennomsnitt = np.mean(varighet_sek)

    info_boks(
        "Analyse av samtalevarighet",
        [
            f"Korteste samtale        : {sekunder_til_tidstekst(minste)}",
            f"Lengste samtale         : {sekunder_til_tidstekst(lengste)}",
            f"Gjennomsnittlig varighet: {sekunder_til_tidstekst(gjennomsnitt)}",
        ],
    )

    return minste, lengste, gjennomsnitt


# ============================================================
# 5. DEL E – TIDSBLOKKER
# ============================================================

def analyser_tidsrom(kl_slett):
    """
    Finner antall henvendelser i fire 2-timers bolker og viser kakediagram.
    """
    tittel("DEL E – BELASTNING FORDELT PÅ TIDSBLOKKER")

    klokke = pd.to_datetime(kl_slett, format="%H:%M:%S")
    timer = klokke.dt.hour

    ant_08_10 = np.sum((timer >= 8) & (timer < 10))
    ant_10_12 = np.sum((timer >= 10) & (timer < 12))
    ant_12_14 = np.sum((timer >= 12) & (timer < 14))
    ant_14_16 = np.sum((timer >= 14) & (timer < 16))

    labels = ["08-10", "10-12", "12-14", "14-16"]
    verdier = [ant_08_10, ant_10_12, ant_12_14, ant_14_16]

    linjer = [f"{label:<5}: {verdi} henvendelser" for label, verdi in zip(labels, verdier)]
    info_boks("Resultat per tidsblokk", linjer)

    plt.figure(figsize=(7.5, 7.5))
    plt.pie(
        verdier,
        labels=labels,
        autopct="%1.1f%%",
        startangle=90,
        wedgeprops={"edgecolor": "white", "linewidth": 1.2},
    )
    plt.title("Fordeling av supporthenvendelser per tidsrom", fontsize=13, pad=14)
    plt.tight_layout()
    plt.show()

    return labels, verdier


# ============================================================
# 6. DEL F – NPS
# ============================================================

def analyser_nps(score):
    """
    Regner ut Net Promoter Score (NPS).
    """
    tittel("DEL F – KUNDETILFREDSHET OG NPS")

    gyldige_score = score[~np.isnan(score)]

    negative = np.sum((gyldige_score >= 1) & (gyldige_score <= 6))
    nøytrale = np.sum((gyldige_score >= 7) & (gyldige_score <= 8))
    positive = np.sum((gyldige_score >= 9) & (gyldige_score <= 10))

    totalt = len(gyldige_score)

    prosent_negative = (negative / totalt) * 100
    prosent_positive = (positive / totalt) * 100
    nps = prosent_positive - prosent_negative

    info_boks(
        "NPS-resultat",
        [
            f"Antall gyldige svar : {totalt}",
            f"Negative kunder     : {negative} ({prosent_negative:.1f} %)",
            f"Nøytrale kunder     : {nøytrale}",
            f"Positive kunder     : {positive} ({prosent_positive:.1f} %)",
            f"NPS                 : {nps:.1f}",
        ],
    )

    return nps, negative, nøytrale, positive, totalt


# ============================================================
# 7. SAMLET OPPSUMMERING
# ============================================================

def skriv_oppsummering(dager, antall_per_dag, minste, lengste, gjennomsnitt,
                       labels, verdier, nps):
    """
    Skriver en samlet og helhetlig oppsummering.
    """
    tittel("SAMLET OPPSUMMERING OG INNSIKT")

    mest_travel_dag = dager[np.argmax(antall_per_dag)]
    mest_travel_tidsrom = labels[np.argmax(verdier)]

    info_boks(
        "Hovedfunn fra uke 24",
        [
            f"Travleste ukedag            : {mest_travel_dag}",
            f"Korteste samtale            : {sekunder_til_tidstekst(minste)}",
            f"Lengste samtale             : {sekunder_til_tidstekst(lengste)}",
            f"Gjennomsnittlig samtaletid  : {sekunder_til_tidstekst(gjennomsnitt)}",
            f"Mest belastede tidsrom      : {mest_travel_tidsrom}",
            f"Supportavdelingens NPS      : {nps:.1f}",
        ],
    )

    print("\nTolkning:")
    print("Programmet viser hvordan rå supportdata kan omformes til innsikt om")
    print("arbeidsbelastning, effektivitet og kundetilfredshet.")
    print("Dette gjør løsningen relevant som et enkelt beslutningsstøtteverktøy.")


# ============================================================
# 8. HOVEDPROGRAM
# ============================================================

def main():
    """
    Kjør hele analysen fra start til slutt.
    """
    tittel("SUPPORT DASHBOARD – MORSE UKE 24")

    print("Velkommen til analyseverktøyet for supportavdelingen.")
    print("Programmet går fra rådata til ferdig innsikt i flere steg.\n")

    filnavn = finn_filnavn()

    info_boks(
        "Datafil",
        [f"Excel-fil funnet: {filnavn}"]
    )

    u_dag, kl_slett, varighet, score = les_data(filnavn)

    info_boks(
        "Data lest inn i arrays",
        [
            f"u_dag     : {len(u_dag)} verdier",
            f"kl_slett  : {len(kl_slett)} verdier",
            f"varighet  : {len(varighet)} verdier",
            f"score     : {len(score)} verdier",
        ],
    )

    dager, antall_per_dag = analyser_ukedager(u_dag)
    minste, lengste, gjennomsnitt = analyser_varighet(pd.Series(varighet))
    labels, verdier = analyser_tidsrom(pd.Series(kl_slett))
    nps, negative, nøytrale, positive, totalt = analyser_nps(score)

    skriv_oppsummering(
        dager, antall_per_dag, minste, lengste, gjennomsnitt,
        labels, verdier, nps
    )

    tittel("ANALYSE FERDIG")
    print("Alle deloppgaver a–f er gjennomført.")
    print("Takk for at du brukte dashboardet.\n")


if __name__ == "__main__":
    main()