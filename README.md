# smart-money-news

Het dagelijkse goudnieuws voor de website Smart Money Systems. De website leest `today.json`.

## today.json bijwerken
Alle teksten in nl, en, fr, de, es. Korte zinnen, eenvoudige woorden, geen HTML. Nederlands met "je", Frans met "tu", Duits met "du", Spaans met "tú".

- `at`: tijd van nu, Belgische tijd met tijdzone (+01:00 winter, +02:00 zomer)
- `bias`: `bear`, `bull` of `neu`. Verander dit alleen als Fed, inflatie, rente of dollar echt draaien
- `price`, `chg`: spotprijs van goud (getal) en de verandering in procent tegenover het vorige slot
- `drivers`: `k` = fed, cpi, y10, dxy, eco, jobs, cb of geo; `v` = waarde met Engelse punt en komma ("4–4.25%", "-6,000"); `t` = bear, bull of neu voor goud; `w` = uitleg in 1 of 2 korte zinnen
- `news`: 1 tot 3 punten, alleen wat nieuw is sinds de vorige update. Het eerste punt staat ook in de pop-up
- `watch`: waar je straks op let. `lesson`: een les uit vandaag
- `dir`: de richting. `w` = welke kant het nieuws wijst en waarom. `dn` / `up` / `wt` = wanneer verder omlaag, wanneer terug omhoog, wanneer wachten. Die drie teksten lopen door na "Verder omlaag als", "Terug omhoog als", "Wachten als": begin met een kleine letter en noem een prijs of cijfer
- `levels`: `r` boven de prijs, `s` eronder
- `cal`: komende berichten met uur; `i` = h, m of l; `fc` verwacht, `pv` vorige, `ac` uitgekomen cijfer (alleen als het er is). Haal alles weg dat ouder is dan 1 dag
- `src`: minstens 2 bronnen die echt gebruikt zijn

Controleer altijd met `python3 check.py`. Staat er geen `OK`, dan niet publiceren.
