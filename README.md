# Event ID Lookup

Ett uppslagsverk i terminalen för event-ID:n från Windows Event Viewer. Ange ett event-ID och få veta vad händelsen betyder och vad du bör göra härnäst.

## Syfte och mål

Windows loggar händelser med ID-nummer som säger ganska lite för den som inte redan kan dem. Syftet med skriptet är att göra det lättare för den som felsöker eller analyserar larm att snabbt förstå en händelse.

Målet är att ge svar på två frågor:

- Vad betyder händelsen?
- Vad gör jag nu?

Skriptet är ett skolprojekt och en första version (MVP) med 10 event-ID:n. Målet framåt är att utöka listan markant. Läs mer i [VISIONS.md](VISIONS.md).

## Flödesschema

```mermaid
flowchart TD
    start([Starta skriptet]) --> os{"Körs det i Windows?"}
    os -- Nej --> fel["Visa meddelande om att Windows krävs"] --> slut([Avsluta])
    os -- Ja --> meny["Visa menyn och läs in val"]
    meny --> val{"Vilket val?"}

    val -- 1 --> las["Läs in masterlist.csv"]
    las --> fraga["Fråga efter event-ID"]
    fraga --> finns{"Finns ID:t i listan?"}
    finns -- Ja --> visa["Visa källa, information och åtgärd"]
    finns -- Nej --> siffror{"Är det bara siffror?"}
    siffror -- Ja --> saknas["Visa: Felaktigt event-ID"]
    siffror -- Nej --> text["Visa: Ange endast siffror!"]

    val -- 2 --> version["Visa version"]
    val -- 3 --> hjalp["Visa hjälptext och alla event-ID:n i masterlist.csv"]
    val -- 4 --> slut
    val -- Annat --> ogiltigt["Visa felmeddelande"]

    visa --> igen(["Börja om från början"])
    saknas --> igen
    text --> igen
    version --> igen
    hjalp --> igen
    ogiltigt --> igen
```

"Börja om från början" betyder att skriptet kontrollerar operativsystemet och visar menyn igen, tills användaren väljer 4. Vid ett oväntat fel, till exempel om `masterlist.csv` saknas, visas felet och skriptet börjar om på samma sätt.

## Systemkrav

- Windows
- [Python](https://www.python.org/downloads/) 3.12 eller senare
- [Git](https://git-scm.com/downloads), om du vill klona repot

Skriptet använder bara Pythons standardbibliotek, så inga extra paket behöver installeras.

Kontrollera din Python-version i PowerShell:

```powershell
py --version
```

## Installation

Klona repot och gå till mappen:

```powershell
git clone https://github.com/ottiliab/event-id-lookup.git
cd event-id-lookup
```

Du kan också ladda ner projektet utan Git: välj **Code** och sedan **Download ZIP** på GitHub, packa upp filen och öppna mappen i PowerShell.

## Användning

Starta skriptet från projektets mapp:

```powershell
py projektas20.py
```

Om `py` inte hittas, prova `python projektas20.py`.

Skriptet måste startas från mappen där `masterlist.csv` ligger, annars hittas inte listan.

### Exempel: sök efter ett event-ID

Välj `1` i menyn och ange ett ID, till exempel `4625`:

```text
Ange ditt val: 1
Ange ett event-ID: 4625
*****************
Eventid: 4625
Källa: Security
Information: Misslyckad inloggning
Åtgärd: Kontrollera antal misslyckade inloggningar. Väldigt många misslyckade försök kan tyda på en brute force-attack.
```

## Alternativ

| Val | Funktion | Beskrivning |
| --- | --- | --- |
| `1` | Sök event-id | Frågar efter ett event-ID och visar källa, information och åtgärd |
| `2` | Visa version | Visar skriptets version |
| `3` | Hjälp | Förklarar skriptet och listar alla tillgängliga event-ID:n |
| `4` | Avsluta | Avslutar skriptet |

### Meddelanden vid felaktig inmatning

| Meddelande | Betydelse |
| --- | --- |
| `Fel! Ange endast siffror` | Menyvalet innehåller något annat än siffror eller är tomt |
| `Felaktigt val, försök igen` | Siffran finns inte i menyn |
| `Ange endast siffror!` | Sökningen innehåller något annat än siffror eller är tom |
| `Felaktigt event-ID` | Event-ID:t finns inte i listan |

Saknas ett event-ID? Skapa gärna en [issue](https://github.com/ottiliab/event-id-lookup/issues).

## Skärmdump

![exempel.png](exempel.png)
