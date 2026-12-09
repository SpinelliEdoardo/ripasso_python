
drink_alcolici = [
    "Negroni",
    "Spritz",
    "Mojito",
    "Moscow Mule",
    "Gin Tonic",
    "Margarita",
    "Daiquiri",
    "Old Fashioned",
    "Cosmopolitan",
    "Whiskey Sour",
    "Americano",
    "Piña Colada",
    "Espresso Martini",
    "Manhattan",
    "Garibaldi"
]

# # Esempio per stampare la lista
# for drink in drink_alcolici:
#     print(drink)

drink_analcolici = [
    "Virgin Mojito",
    "Virgin Piña Colada",
    "Shirley Temple",
    "Crodino",
    "Sanbittèr",
    "Chinotto",
    "Cedrata",
    "Virgin Mary",
    "Safe Sex on the Beach",
    "Arnold Palmer",
    "Roy Rogers",
    "Cinderella",
    "Bora Bora",
    "Acqua Tonica con Limone",
    "Succo di Pomodoro Condito"
]



print("Ciao sono EdoBot")
print("Sono il bot di questo bar, come ti chiami?")

nome = input("Scrivi il tuo nome: ")
print(f"Ciao {nome}, un piacere averti qui")
print("Mi dici il tuo anno di nascita?")
anno_utente = int(input("Inserisci il tuo anno di nascita"))

# Calcolo dell'età dell'utente
età = 2026 - anno_utente

# Ogni drink parte con 5 unità di scorta
scorte = {drink: 5 for drink in drink_alcolici + drink_analcolici}

if età >= 18:
    print("Perfetto, sei maggiorenne! Ecco la lista dei drink alcolici disponibili:")
    drink_selezionabili = drink_alcolici
else:
    print("Mi dispiace, sei minorenne. Ecco la lista dei drink analcolici disponibili:")
    drink_selezionabili = drink_analcolici

for drink in drink_selezionabili:
    print(drink)

# Permette di inserire il nome senza preoccuparsi di maiuscole e minuscole
drink_per_nome = {drink.casefold(): drink for drink in drink_selezionabili}

while True:
    scelta = input("Quale drink vuoi ordinare? (scrivi 'esci' per terminare): ").strip()

    if scelta.casefold() == "esci":
        break

    try:
        drink = drink_per_nome[scelta.casefold()]

        if scorte[drink] == 0:
            raise ValueError(f"{drink} è esaurito.")

        scorte[drink] -= 1
    except KeyError:
        print("Drink non valido: scegli uno di quelli nella lista.")
    except ValueError as errore:
        print(errore)
    else:
        print(f"Hai ordinato {drink}. Scorte rimaste: {scorte[drink]}") 