import random
def mostra_istruzioni():
    print("Benvento nel gioco dell'enigmista")
    print("Il tuo obiettivo oggi è indovinare il numero da me scelto")
    print("hai a disposizione 5 vite, ogni volta che sbaglierai ti verrà tolta una vita")
    print("Se non sei in grado abbiamo a disposizione diversi aiuti")
    print("Per accedere a questa funzione basta digitare aiuto")

def mostra_aiuto(numero_segreto, aiuti_rimasti):
    if aiuti_rimasti == 0:
        print("Non hai più aiuti!")
        return aiuti_rimasti

    aiuto_1 = "aiuto_1"
    aiuto_2 = "aiuto_2"

    print(f"{aiuto_1}: dice se il numero è pari o dispari.")
    print(f"{aiuto_2}: mostra il gruppo di dieci in cui si trova.")
    scelta = input(f"Scegli tra {aiuto_1} e {aiuto_2}: ").strip().lower()

    if scelta == aiuto_1:
        tipo = "pari" if numero_segreto % 2 == 0 else "dispari"
        print(f"Il numero è {tipo}.")
    elif scelta == aiuto_2:
        minimo = ((numero_segreto - 1) // 10) * 10 + 1
        massimo = min(minimo + 9, 100)
        print(f"Il numero si trova tra {minimo} e {massimo}.")
    else:
        print("Scelta non valida! Nessun aiuto consumato.")
        return aiuti_rimasti

    aiuti_rimasti -= 1
    print(f"Aiuti rimasti: {aiuti_rimasti}")
    return aiuti_rimasti

def gioca():
    mostra_istruzioni()

    numero_segreto = random.randint(1, 100)
    vite = 5
    aiuti = 2

    while vite > 0:
        risposta = input(
            "Inserisci un numero da 1 a 100, oppure scrivi 'aiuto' o 'vite': "
        ).strip().lower()

        if risposta == "aiuto":
            aiuti = mostra_aiuto(numero_segreto, aiuti)
            continue

        if risposta == "vite":
            print(f"Ti restano {vite} vite.")
            continue

        try:
            numero_utente = int(risposta)
        except ValueError:
            print("Inserisci un numero oppure scrivi 'aiuto' o 'vite'.")
            continue

        if not 1 <= numero_utente <= 100:
            print("Il numero deve essere tra 1 e 100.")
            continue

        if numero_utente == numero_segreto:
            print("Risposta corretta, bravissimo!")
            return

        vite -= 1
        print(f"Failed!!! Vite rimaste: {vite}")

        if numero_utente < numero_segreto:
            print("Il numero segreto è più alto.")
        else:
            print("Il numero segreto è più basso.")

    print("Sei un Fallimento!!! Riprova")


if __name__ == "__main__":
    gioca()