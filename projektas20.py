
import csv
import platform


def geteventlist():
    eventlist = {}
    required = {"eventid", "source", "info", "action"}

    try:
        with open(
            "masterlist.csv",
            newline="",
            encoding="utf-8-sig"
        ) as file:
            reader = csv.DictReader(file, strict=True)

            if not reader.fieldnames:
                print("Fel: CSV-filen är tom.")
                return None

            if not required.issubset(reader.fieldnames):
                print("Fel: CSV-filen saknar obligatoriska kolumner.")
                return None

            for line in reader:
                if None in line or any(
                    not line.get(field) or not line[field].strip()
                    for field in required
                ):
                    print(f"Varning!: Ogiltig data på rad {reader.line_num}.")
                    continue

                eventid = line["eventid"]

                if not eventid.isdigit():
                    print(f"Varning!: Ogiltigt event-ID på rad {reader.line_num}.")
                    continue

                if eventid in eventlist:
                    print(f"Varning!: Event-ID {eventid} förekommer flera gånger.")
                    continue

                eventlist[eventid] = line

            if not eventlist:
                print("Fel: CSV-filen innehåller inga event-ID:n.")
                return None

    except FileNotFoundError:
        print("Fel: masterlist.csv kunde inte hittas.")
        return None

    except PermissionError:
        print("Fel: Behörighet saknas för att läsa masterlist.csv.")
        return None

    except UnicodeDecodeError:
        print("Fel: CSV-filen har felaktig teckenkodning.")
        return None

    except csv.Error as e:
        print(f"Fel: Ogiltigt CSV-format: {e}")
        return None

    except OSError as e:
        print(f"Fel vid läsning av CSV-filen: {e}")
        return None

    return eventlist


def eventidsearch():
    eventidlist = geteventlist()

    if eventidlist is None:
        return

    userinput = input("Ange ett event-ID: ")

    if userinput in eventidlist:
        search = eventidlist[userinput]

        print(
            f"*****************\n"
            f"Eventid: {search['eventid']}\n"
            f"Källa: {search['source']}\n"
            f"Information: {search['info']}\n"
            f"Åtgärd: {search['action']}"
        )

    elif not userinput.isdigit():
        print("Ange endast siffror!")

    else:
        print(
            "*****************\n"
            "Felaktigt event-ID\n"
            "Om event-ID:t finns men inte hittas, skapa gärna en ticket: "
            "github.com/ottiliab/event-id-lookup/issues"
        )


def meny():
    choice = input(
        "************************Meny************************\n"
        "1. Sök event-id\n"
        "2. Visa version\n"
        "3. Hjälp\n"
        "4. Avsluta\n"
        "Ange ditt val: "
    )
    return choice


def checkos():
    os = platform.system()
    return os


while True:
    try:
        # Kontrollerar vilket operativsystem som används
        system = checkos()

        if system != "Windows":
            print(
                f"{system} upptäckt. "
                "Vänligen kör programmet i Windows"
            )
            break

        choice = meny()

        if choice == "1":
            eventidsearch()

        elif choice == "2":
            print("Ver. 1.1")

        elif choice == "3":
            print(
                "Det här är ett uppslagsverk för event-id:n "
                "från Windows Event Viewer.\n"
                "Tryck på 1 i menyn och ange ett event-id "
                "för att få information om detta och åtgärder "
                "man kan vidta.\n"
                "Tillgängliga ID:n:"
            )

            eventidlist = geteventlist()

            if eventidlist is None:
                continue

            # Skriver ut alla tillgängliga event-ID:n
            # och tillhörande information
            for eventid in eventidlist:
                print(f"{eventid} - {eventidlist[eventid]['info']}")

        elif choice == "4":
            break

        elif not choice.isdigit():
            print("Fel! Ange endast siffror")

        else:
            print("Felaktigt val, försök igen")

    except Exception as e:
        print(f"Okänt fel: {e}")
