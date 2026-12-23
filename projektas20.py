import csv
import platform

def geteventlist():
    eventlist = {}
    with open("masterlist.csv", newline="", encoding="utf-8-sig") as file: #hämta in csv-filen
        reader = csv.DictReader(file)
        for line in reader:
            eventlist[line["eventid"]] = line #skapar nästlad dictionary med 'eventid' som nyckelvärde
    return eventlist


def eventidsearch():
        eventidlist = geteventlist()
        userinput = (input("Ange ett event-ID: "))
        if userinput in eventidlist: 
            search = eventidlist[userinput]
            print(f"*****************\nEventid: {search["eventid"]}\nKälla: {search["source"]}\nInformation: {search["info"]}\nÅtgärd: {search["action"]}")
        elif userinput.isdigit() == False: #om input innehåller något annat än siffror
            print("Ange endast siffror!")
        else:
            print("*****************\nFelaktigt event-ID\nOm event-ID:t finns men inte hittas, skapa gärna en ticket: github.com/ottiliab/event-id-lookup/issues")

    
def meny():
    choice = int(input("************************Meny************************\n1. Sök event-id\n2. Visa version\n3. Hjälp\n4. Avsluta\nAnge ditt val: "))
    return choice
def checkos():
    os = platform.system()
    return os


while True:
    try:
        system = checkos() #Kontrollerar vilket operativsystem som används
        if system == "Windows":
            pass
        else:
            print(f"{system} upptäckt. Vänligen kör programmet i windows")
            break
        choice = meny()
        if choice == 1:
            eventidsearch()
        elif choice == 2:
            print("Ver. 1.0")
        elif choice == 3:
            print("Det här är ett uppslagsverk för event-id:n från Windows Event Viewer.\nTryck på 1 i menyn och ange ett event-id för att få information om detta och åtgärder man kan vidta.\nTillgängliga ID:n\n1116\n1117\n4625\n4672\n4720\n4732\n4740\n1102\n7045")

        elif choice == 4:
            break
        else:
            print("Felaktigt val, försök igen")
    except Exception as e:
        print(f"Okänt fel: {e}")