import random
print("Benvento nel gioco dell'enigmista")
print("Il tuo obiettivo oggi è indovinare il numero da me scelto")
print("hai a disposizione 5 vite, ogni volta che sbaglierai ti verrà tolta una vita")
print("Se non sei in grado abbiamo a disposizione diversi aiuti")
print("Per accedere a questa funzione basta digitare aiuto")

numero_incognito = random.randint(1, 100)
vite = 5
aiuti = 2
while vite > 0:
    risposta = input("Inserisci un numero da 1 a 100, oppure scrivi 'aiuto' o 'vite': ").strip().lower()
    if risposta == "aiuto".strip().lower():
        if aiuti > 0:
            aiuto_1 = "aiuto_1"
            aiuto_2 = "aiuto_2"
            print(f"{aiuto_1} Ti dice se il numero è pari o dispari")
            print(f"{aiuto_2} Ti dice il range di 10 del numero: es: tra 40 è 50")
            scelta_aiuto = input(f"Scegli tra {aiuto_1} e {aiuto_2}: ").strip().lower()

            if scelta_aiuto == aiuto_1:
                aiuti -= 1
                tipo = "pari" if numero_incognito % 2 == 0 else "dispari"
                print(f"Il numero è {tipo}. Aiuti rimasti: {aiuti}")

            elif scelta_aiuto == aiuto_2:
                aiuti -= 1
                if numero_incognito == 100:
                    min_val, max_val = 90, 100
                else:
                    min_val = ((numero_incognito - 1) // 10) * 10 + 1
                    max_val = min_val + 9
                print(f"Il numero si trova tra {min_val} e {max_val}. Aiuti rimasti: {aiuti}")
            else:
                print("Scelta non valida! Nessun aiuto consumato.")
        else:
            print("Non hai più aiuti!")
        continue
    if risposta == "vite".strip().lower():
        print(f"Ti restano {vite} vite.")
        continue
    try:
        numero_utente = int(risposta)
    except ValueError:
        print("Inserisci un numero oppure scrivi 'aiuto' o 'vite' ")
        continue

    if not 1 <= numero_utente <= 100:
        print("Il numero deve essere tra 1 e 100.")
        continue

    if numero_utente == numero_incognito:
        print("Risposta corretta bravissimo!")
        break
    else:
        vite -= 1
        print(f"Failed!!! Vite rimaste: {vite}")
        if numero_utente < numero_incognito:
            print("Il numero segreto è più alto")
        else:
            print("Il numero segreto è più basso")
if vite == 0:
    print("Sei un Fallimento!!! Riprova")