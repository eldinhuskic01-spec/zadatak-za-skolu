# Funkcija koja računa prosjek ocjena
def prosjek_ocjena(ime, *ocjene):
    if len(ocjene) == 0:
        print(f"Učenik {ime} nema upisanih ocjena.")
        return


    prosjek = sum(ocjene) / len(ocjene)
    prosjek = round(prosjek, 2)
    print(f"Prosjek učenika {ime} je: {prosjek}")


ime_ucenika = input("kako se zoves: ")
ocjene_ucenika = []
print("unesi svoje ocjene(napisi kraj kad si upiso ocjene)")

while True:
    ocjene = input(" ocjene: ")
    if ocjene == "kraj":
        break
    ocjene_ucenika.append(int(ocjene))

prosjek_ocjena(ime_ucenika, *ocjene_ucenika)
