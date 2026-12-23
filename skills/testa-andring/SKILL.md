---
name: testa-andring
description: Testar att programmet och masterlist.csv fungerar efter en ändring och dokumenterar resultatet. Använd när projektas20.py eller masterlist.csv har ändrats, före en pull request, eller när någon ber om att en ändring ska testas eller verifieras.
---

# Testa ändring

Visa att en ändring fungerar genom att köra programmet, inte bara genom att läsa koden. Rätta inga fel om användaren inte ber om det.

## Förutsättningar

Kör kommandona i PowerShell på Windows från projektets rotmapp. Python 3.12 eller senare krävs. Om `py` saknas, använd `python`.

## 1. Planera testet

Ta reda på vad som ändrats med `git status --short` och `git diff HEAD`. Bestäm vad som behöver testas utöver grundtestet nedan, och vilket resultat som förväntas.

## 2. Kontrollera masterlist.csv

```powershell
py -c "import csv; from collections import Counter; r=list(csv.reader(open('masterlist.csv',encoding='utf-8-sig',newline=''))); ids=Counter(x[0] for x in r[1:] if x); print('Rubriker OK:', r[0]==['eventid','source','info','action']); print('Antal poster:', len(r)-1); print('Dubbletter:', [i for i,n in ids.items() if n>1]); print('Felaktiga rader:', [x for x in r[1:] if len(x)!=4 or not x[0].isdigit() or any(not f.strip() or f.strip()=='placeholder' for f in x)])"
```

Godkänt resultat: `Rubriker OK: True`, tomma listor för dubbletter och felaktiga rader, och ett rimligt antal poster.

## 3. Kör grundtestet

Kommandot matar in svar i menyn automatiskt:

```powershell
"abc","9","2","3","1","4624","1","99999","1","abc","4" | py projektas20.py
```

**Viktigt:** avsluta alltid listan med `"4"`. Annars tar inmatningen slut och programmet skriver ut felmeddelanden utan att stanna.

| Inmatning | Förväntat resultat |
| --- | --- |
| `abc` i menyn | Felmeddelande, menyn visas igen |
| `9` i menyn | "Felaktigt val, försök igen" |
| `2` | Versionen visas |
| `3` | Hjälptexten visas |
| `1`, `4624` | Eventid, källa, information och åtgärd visas |
| `1`, `99999` | "Felaktigt event-ID" |
| `1`, `abc` | "Ange endast siffror!" |
| `4` | Programmet avslutas |

Om menyn har ändrats, anpassa inmatningen och uppdatera den här filen efter användarens godkännande.

## 4. Testa det som ändrats

- **Nya eller ändrade event-ID:n:** sök på varje ID och kontrollera att hela texten visas, med rätt å, ä och ö.
- **Ny eller ändrad kod:** testa ett normalt fall, ett felaktigt fall och ett gränsfall, till exempel tom inmatning.

## 5. Rapportera

Ange bara det som faktiskt har körts. Om ett test misslyckas, visa utskriften. Använd det här formatet, som även kan klistras in i en pull request:

```markdown
### Skill: testa-andring

**Resultat:** <godkänt / underkänt>

| Test | Resultat |
| --- | --- |
| Kontroll av masterlist.csv | <resultat> |
| Grundtest | <resultat> |
| <test av ändringen> | <resultat> |

**Inte testat:** <vad och varför, eller "inget">
```
