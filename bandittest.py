#testfil för att visa att Bandit stoppar osäker kod, ska inte mergas till main
usernumber = eval(input("Ange ett tal: ")) #osäkert: eval kör all kod som användaren skriver in
print(f"Du angav: {usernumber}")
