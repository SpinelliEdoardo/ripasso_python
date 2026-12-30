def conta_vocali(frase):
    return sum(1 for lettera in frase.lower() if lettera in "aeiou")
