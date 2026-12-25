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

    val -- 1 --> las["Läs in masterlist.csv, varna för och hoppa över felaktiga rader"]
    las --> last{"Kunde listan läsas in?"}
    last -- Nej --> csvfel["Visa vad som är fel med filen"]
    last -- Ja --> fraga["Fråga efter event-ID"]
    fraga --> finns{"Finns ID:t i listan?"}
    finns -- Ja --> visa["Visa källa, information och åtgärd"]
    finns -- Nej --> siffror{"Är det bara siffror?"}
    siffror -- Ja --> saknas["Visa: Felaktigt event-ID"]
    siffror -- Nej --> text["Visa: Ange endast siffror!"]

    val -- 2 --> version["Visa version"]
    val -- 3 --> hjalp["Visa hjälptext"]
    hjalp --> hjalplas["Läs in masterlist.csv, varna för och hoppa över felaktiga rader"]
    hjalplas --> hjalplast{"Kunde listan läsas in?"}
    hjalplast -- Nej --> hjalpfel["Visa vad som är fel med filen"]
    hjalplast -- Ja --> lista["Visa alla event-ID:n"]
    val -- 4 --> slut
    val -- Annat --> ogiltigt["Visa felmeddelande"]

    visa --> igen(["Börja om från början"])
    saknas --> igen
    text --> igen
    version --> igen
    csvfel --> igen
    lista --> igen
    hjalpfel --> igen
    ogiltigt --> igen
```

"Börja om från början" betyder att skriptet kontrollerar operativsystemet och visar menyn igen, tills användaren väljer 4. Vid ett oväntat fel visas "Okänt fel" och skriptet börjar om på samma sätt.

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

### Meddelanden om masterlist.csv

Listan kontrolleras varje gång den läses in, alltså vid val `1` och `3`.

**Varningar** gäller en enskild rad. Raden hoppas över, men övriga event-ID:n fungerar som vanligt:

| Meddelande | Betydelse |
| --- | --- |
| `Varning!: Ogiltig data på rad ...` | Raden har ett tomt fält eller fel antal kolumner |
| `Varning!: Ogiltigt event-ID på rad ...` | Event-ID:t innehåller något annat än siffror |
| `Varning!: Event-ID ... förekommer flera gånger.` | Event-ID:t finns på flera rader, och bara den första används |

**Fel** gäller hela filen. Det går inte att söka förrän felet är åtgärdat:

| Meddelande | Betydelse |
| --- | --- |
| `Fel: masterlist.csv kunde inte hittas.` | Filen saknas, eller så startades skriptet från fel mapp |
| `Fel: Behörighet saknas för att läsa masterlist.csv.` | Filen är låst av ett annat program, eller så saknas läsbehörighet |
| `Fel: CSV-filen är tom.` | Filen saknar innehåll |
| `Fel: CSV-filen saknar obligatoriska kolumner.` | Någon av kolumnerna `eventid`, `source`, `info` och `action` saknas, eller så är de inte separerade med kommatecken |
| `Fel: CSV-filen innehåller inga event-ID:n.` | Filen har inga giltiga rader |
| `Fel: CSV-filen har felaktig teckenkodning.` | Filen är inte sparad som UTF-8 |
| `Fel: Ogiltigt CSV-format: ...` | Citattecken används på fel sätt i filen |
| `Fel vid läsning av CSV-filen: ...` | Filen kunde inte läsas av någon annan anledning |

Saknas ett event-ID? Skapa gärna en [issue](https://github.com/ottiliab/event-id-lookup/issues).

## Skärmdump

![exempel.png](exempel.png)
