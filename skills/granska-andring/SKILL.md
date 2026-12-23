---
name: granska-andring
description: Granskar kodändringar i projektet med fokus på säkerhet, korrekthet och kodstil. Använd före varje commit eller pull request, eller när någon ber om en kodgranskning eller säkerhetsgranskning.
---

# Granska ändring

Hitta problem i en ändring innan den slås ihop med `main`. Granskningen rapporterar bara. Ändra inga filer om användaren inte ber om det.

## 1. Ta reda på vad som ändrats

```powershell
git status --short
git diff HEAD
git diff origin/main...HEAD
```

Det första kommandot visar även nya filer, som inte syns i `git diff`. Läs dem direkt. Läs också `AGENTS.md` och koden runt ändringen, inte bara de ändrade raderna.

## 2. Granska säkerheten

- **Hemligheter:** finns lösenord, nycklar, personuppgifter eller riktiga loggar i ändringen?
- **Indata:** hanteras oväntad inmatning utan att programmet kraschar eller fastnar i en loop?
- **Farliga funktioner:** används `eval`, `exec`, `os.system`, `subprocess` eller `pickle`? De bör normalt inte behövas i projektet.
- **Filer och nätverk:** läser, skriver eller skickar programmet mer än det behöver?
- **Beroenden:** har ett externt bibliotek lagts till? Det kräver godkännande enligt `AGENTS.md`.
- **Arbetsflöden:** har `.github/workflows` ändrats, till exempel så att skanningen försvagas eller får fler behörigheter?
- **Råd till användaren:** kan en text i `action` leda till en osäker åtgärd, till exempel att stänga av Defender?

## 3. Granska korrekthet och stil

- Gör ändringen det som efterfrågades, och inget mer?
- Fungerar befintliga funktioner fortfarande?
- Följer koden stilen i `AGENTS.md`?
- Följer `masterlist.csv` reglerna i `AGENTS.md`? Är fakta om nya event-ID:n kontrollerade mot en tillförlitlig källa?

## 4. Kontrollera fynden

Bekräfta varje fynd i koden innan det rapporteras. Ange om något är en misstanke och inte ett säkert fel. Hitta inte på problem för att ha något att rapportera.

## 5. Rapportera

Ange de allvarligaste fynden först:

| Nivå | Betydelse |
| --- | --- |
| Hög | Säkerhetsproblem, krasch eller fel information. Måste åtgärdas före merge. |
| Medel | Fel i vissa fall. Bör åtgärdas. |
| Låg | Stil eller läsbarhet. Kan åtgärdas senare. |

Använd det här formatet, som även kan klistras in i en pull request:

```markdown
### Skill: granska-andring

**Granskat:** <filer eller commits>
**Resultat:** <godkänd / åtgärder krävs>

- [Nivå] `fil:rad` – problem, konsekvens och förslag på lösning

**Inte granskat:** <vad och varför, eller "inget">
```

Om inget hittades, skriv "Inga fynd" i stället för listan.
