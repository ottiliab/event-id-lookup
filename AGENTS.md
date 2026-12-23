# AGENTS.md

Instruktioner för AI-agenter som arbetar i det här projektet.

## Om projektet

Ett terminalprogram i Python som visar information om event-ID:n från Windows Event Viewer. Det är ett skolprojekt, så koden ska vara enkel att förstå och förklara. Läs `VISIONS.md` för syfte och framtidsplan.

| Fil | Innehåll |
| --- | --- |
| `projektas20.py` | Hela programmet: meny, sökning och kontroll av operativsystem |
| `masterlist.csv` | Alla event-ID:n med källa, information och åtgärd |
| `VISIONS.md` | Vision och framtidsplan |

## Köra programmet

Kör från projektets rotmapp, eftersom `masterlist.csv` öppnas med relativ sökväg:

```powershell
py projektas20.py
```

- Kräver Windows och Python 3.12 eller senare (f-strängarna återanvänder samma citattecken)
- Använder bara Pythons standardbibliotek, inget behöver installeras

## Arbetssätt

- Gör bara det som efterfrågas. Föreslå andra förbättringar i stället för att genomföra dem.
- Håll ändringarna små och förklara kort vad som ändrats och varför.
- Fråga om uppgiften är oklar, i stället för att gissa.
- Punkterna i `VISIONS.md` är idéer, inte uppdrag. Påbörja dem bara på begäran.

## Agent Skills

Projektets skills ligger i `skills/`. Läs hela filen och följ stegen när en skill passar uppgiften:

| Skill | Använd när |
| --- | --- |
| `skills/granska-andring/SKILL.md` | En ändring ska granskas, även ur säkerhetssynpunkt |
| `skills/testa-andring/SKILL.md` | `projektas20.py` eller `masterlist.csv` har ändrats |

Använd `granska-andring` före varje pull request, och även `testa-andring` om programmet eller listan har ändrats. Beskrivningen av varje pull request ska ange vilka skills som har tillämpats och hur resultatet har verifierats. Använd rapportformatet i respektive skill.

## Kodstil

- Skriv ny kod i samma stil som den befintliga koden.
- Skriv små funktioner med ett tydligt syfte. Använd inte klasser om det inte behövs.
- Namnge funktioner och variabler med gemener utan understreck, till exempel `geteventlist` och `userinput`.
- Skriv korta kommentarer på svenska där koden inte är självklar.
- Skriv all text som visas för användaren på svenska.
- Välj enkel och läsbar kod framför avancerade lösningar.
- Lägg inte till externa bibliotek utan att fråga först.

## Regler för masterlist.csv

- Behåll kolumnerna `eventid,source,info,action` i den ordningen.
- Behåll kodningen UTF-8 med BOM, så att å, ä och ö visas rätt.
- Omge text som innehåller kommatecken med citattecken (`"..."`). Skriv citattecken inuti sådan text som `""`.
- Använd varje `eventid` bara en gång. Vid dubbletter skriver den sista raden över de tidigare utan felmeddelande.
- Skriv på svenska: `info` beskriver kort vad händelsen innebär och `action` ger ett konkret nästa steg.
- Kontrollera fakta mot tillförlitliga källor, i första hand Microsofts dokumentation. Hitta inte på uppgifter, utan säg till om något är osäkert.

## Testa ändringar

Det finns inga automatiska tester. Kör programmet och kontrollera det som påverkas av ändringen:

1. Sök på ett event-ID som finns, till exempel `4624`. Alla fyra fälten ska visas.
2. Sök på ett som inte finns, till exempel `99999`. Meddelandet om felaktigt event-ID ska visas.
3. Sök på text, till exempel `abc`. Programmet ska be om siffror.
4. Prova övriga menyval och kontrollera att `4` avslutar programmet.

Sök även på varje event-ID som lagts till eller ändrats, och kontrollera att hela texten visas. Om något inte kunde testas, säg det.

## Git

- Arbeta inte direkt i `main`. Använd `staging` eller en egen branch, och gå via pull request till `main`.
- Committa och pusha bara på begäran.
- Skriv korta commit-meddelanden på svenska, till exempel "Lagt till felhantering".
- Ändra inte arbetsflödet i `.github/workflows` utan att fråga först.
- Lägg aldrig in lösenord, nycklar eller riktiga loggar med personuppgifter.
