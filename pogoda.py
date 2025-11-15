import random

def generuj_prognoze(miasto):
    warunki_lista = ["Słonecznie", "Deszczowo", "Zachmurzenie"]

    prognoza = {
        "miasto": miasto,
        "temperatura": random.randint(-10, 35),
        "warunki": random.choice(warunki_lista)
    }

    return prognoza


def pokaz_prognozy(lista_prognoz):

    print("\n--- RAPORT POGODOWY ---")
    print(f"{'Miasto':<15}{'Temp [°C]':<12}{'Warunki':<15}")
    print("-" * 40)
    for p in lista_prognoz:
        print(f"{p['miasto']:<15}{p['temperatura']:<12}{p['warunki']:<15}")
    print("-" * 40)


def analizuj_dane(lista_prognoz):

    temps = [p["temperatura"] for p in lista_prognoz]

    srednia = sum(temps) / len(temps)
    max_p = max(lista_prognoz, key=lambda x: x["temperatura"])
    min_p = min(lista_prognoz, key=lambda x: x["temperatura"])

    return {
        "srednia": srednia,
        "max": max_p,
        "min": min_p
    }


def zapisz_do_pliku(lista_prognoz, analiza):
    with open("raport.txt", "w", encoding="utf-8") as f:
        f.write("RAPORT POGODOWY\n")
        f.write("-----------------------------\n\n")

        for p in lista_prognoz:
            f.write(f"Miasto: {p['miasto']}, "
                    f"Temperatura: {p['temperatura']}°C, "
                    f"Warunki: {p['warunki']}\n")

        f.write("\n--- ANALIZA ---\n")
        f.write(f"Średnia temperatura: {analiza['srednia']:.2f}°C\n")
        f.write(f"Najwyższa temperatura: {analiza['max']['temperatura']}°C ({analiza['max']['miasto']})\n")
        f.write(f"Najniższa temperatura: {analiza['min']['temperatura']}°C ({analiza['min']['miasto']})\n")



def main():
    print("Generator Raportów Pogodowych")
    miasta = input("Podaj miasta oddzielone przecinkami: ").split(",")
    miasta = [m.strip() for m in miasta]

    lista_prognoz = []

    for miasto in miasta:
        prognoza = generuj_prognoze(miasto)
        lista_prognoz.append(prognoza)

    pokaz_prognozy(lista_prognoz)

    analiza = analizuj_dane(lista_prognoz)

    print("\n--- ANALIZA ---")
    print(f"Średnia temperatura: {analiza['srednia']:.2f}°C")
    print(f"Najwyższa: {analiza['max']['temperatura']}°C ({analiza['max']['miasto']})")
    print(f"Najniższa: {analiza['min']['temperatura']}°C ({analiza['min']['miasto']})")

    zapisz_do_pliku(lista_prognoz, analiza)
    print("\nZapisano raport do pliku raport.txt")


if __name__ == "__main__":
    main()
