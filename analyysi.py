avaa = input("anna tekstitiedoston nimi: ")

tiedostonimi = avaa + ".txt"

try:
    with open(tiedostonimi, "r", encoding='utf-8') as f:
        print(f.read())
        print(len(f))
except FileNotFoundError:
    print("tiedostoa ei ole")


