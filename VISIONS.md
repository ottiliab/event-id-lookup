# Vision: Event ID Lookup

> Det här är ett levande dokument. Punkterna i framtidsplanen är förslag och kan ändras under projektets gång.

## Om projektet

Event ID Lookup är ett uppslagsverk för event-ID:n från Windows Event Viewer. Användaren anger ett event-ID i terminalen och får veta:

- **Källa:** vilken logg händelsen kommer från, till exempel Security eller System
- **Information:** vad händelsen innebär
- **Åtgärd:** vad man bör kontrollera eller göra härnäst

Projektet är ett skolprojekt skrivet i Python.

## Syfte och målgrupp

Windows loggar händelser med ID-nummer som säger ganska lite för den som inte redan kan dem. Programmet ska göra det lättare att snabbt förstå en händelse och komma vidare.

Det riktar sig till den som:

- felsöker problem i Windows-miljöer
- analyserar larm som är kopplade till event-ID:n
- vill lära sig mer om Windows-loggar

## Vision

Ett uppslagsverk på svenska där den som felsöker eller analyserar ett larm snabbt får svar på två frågor: **vad betyder händelsen, och vad gör jag nu?**

## Nuläge: MVP (version 1.0)

Programmet är en första fungerande version med avsiktligt begränsat innehåll.

**Det här finns i dag:**

- En textbaserad meny med sökning, version och hjälp
- Sökning på event-ID
- 10 event-ID:n, främst säkerhetsrelaterade, i 'masterlist.csv'
- Data skild från kod, så att nya event-ID:n kan läggas till utan att programmet ändras

**Kända begränsningar:**

- Det går bara att söka på exakt event-ID, inte på källa eller nyckelord
- Varje event-ID kan bara ha en post, trots att olika källor i Windows kan använda samma nummer
- Programmet körs endast i Windows

## Framtidsplan

### Utöka innehållet

Projektets viktigaste mål är att markant öka antalet event-ID:n.

- [ ] Lägg till fler event-ID:n, till exempel:
  - inloggning och konton
  - behörigheter och grupper
  - tjänster och schemalagda aktiviteter
  - Defender och brandvägg
  - PowerShell
  - systemfel och omstarter

### Gör programmet mer användbart vid analys

- [ ] Sökning på nyckelord och källa
- [ ] Hänvisningar mellan relaterade händelser, till exempel 4625 (misslyckad inloggning) och 4740 (låst konto)
- [ ] Allvarlighetsgrad eller prioritet för varje händelse

### Idéer på längre sikt

- Koppling till MITRE ATT&CK för säkerhetsrelaterade händelser
- Grafiskt gränssnitt eller webbversion
- Stöd för fler operativsystem, eftersom själva uppslagningen inte kräver Windows

## Principer för innehållet

- **Begripligt:** texterna ska gå att förstå utan djupa förkunskaper
- **Handlingsinriktat:** varje post ska ge ett konkret nästa steg
- **Korrekt:** uppgifter ska kontrolleras mot tillförlitliga källor
- **Nyanserat:** en händelse är inte alltid ett hot, så texterna bör även nämna vanliga legitima orsaker

## Bidra

Saknas ett event-ID eller är något fel? Skapa gärna en ticket på [GitHub](https://github.com/ottiliab/event-id-lookup/issues).
