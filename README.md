# PY1010 – Prosjektoppgave
## Support dashboard for MORSE, uke 24

Dette prosjektet er laget som en del av prosjektoppgaven i **PY1010**.  
Programmet analyserer supportdata fra telefonselskapet **MORSE** for uke 24.

## Problemstilling

Hvordan kan supportdata brukes til å få innsikt i:

- arbeidsbelastning i løpet av uka
- samtalevarighet og effektivitet
- hvilke tidsrom som er mest travle
- kundetilfredshet målt med NPS

## Hva programmet gjør

Programmet leser inn en Excel-fil med supportdata og utfører følgende analyser:

- leser inn data fra fil og lagrer dem i arrays
- finner antall henvendelser per ukedag
- lager stolpediagram
- finner korteste og lengste samtaletid
- regner ut gjennomsnittlig samtaletid
- finner antall henvendelser i ulike tidsblokker
- lager kakediagram
- beregner Net Promoter Score (NPS)

## Filer i repoet

Repoet inneholder:

- `support_dashboard.py` – hovedprogrammet
- `support_uke_24.xlsx` – datagrunnlag
- `README.md` – prosjektbeskrivelse

## Hvordan kjøre programmet

1. Last ned filene fra repoet
2. Sørg for at `support_uke_24.xlsx` ligger i samme mappe som `support_dashboard.py`
3. Åpne programmet i for eksempel Spyder, Jupyter Notebook eller en annen Python-IDE
4. Kjør `support_dashboard.py`

## Biblioteker som brukes

Programmet bruker:

- `pandas`
- `numpy`
- `matplotlib`

## Kommentar om løsningen

Programmet er skrevet i en samlet Python-fil, slik oppgaven krever.  
Koden er kommentert med korte kommentarer og er testet med vedlagt Excel-fil.

## Oppsummering

Prosjektet viser hvordan rå supportdata kan brukes til å analysere både arbeidsmengde, samtaletid og kundetilfredshet.  
Målet har vært å lage en løsning som både svarer på oppgaven og presenterer resultatene på en ryddig måte.
