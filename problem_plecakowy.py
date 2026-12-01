import random
random.seed(42)

class ProblemPlecakowy:

    def __init__(self):
        # Dane z zestawu 12
        self.wagi = [7, 12, 3, 4, 9, 6, 11, 15, 6, 1]
        self.wartosci = [14, 2, 12, 14, 8, 3, 10, 2, 8, 9]

        # Maksymalna pojemność plecaka
        self.waga_max = 52

        # Parametry algorytmu genetycznego
        self.liczba_osobnikow = 20
        self.prawdopodobienstwo_krzyzowania = 0.8
        self.prawdopodobienstwo_mutacji = 0.1

    def oblicz_wage(self, osobnik):
        return sum(
            gen * waga
            for gen, waga in zip(osobnik, self.wagi)
        )

    def oblicz_wartosc(self, osobnik):
        return sum(
            gen * wartosc
            for gen, wartosc in zip(osobnik, self.wartosci)
        )

    def ocena_przystosowania(self, osobnik):
        waga = self.oblicz_wage(osobnik)
        wartosc = self.oblicz_wartosc(osobnik)

        if waga > self.waga_max:
            return 0

        return wartosc

    def generuj_populacje(self):
        populacja = []

        for _ in range(self.liczba_osobnikow):
            osobnik = [
                random.randint(0, 1)
                for _ in range(len(self.wagi))
            ]

            populacja.append(osobnik)

        return populacja

    def ocen_populacje(self, populacja):
        wyniki = []

        for osobnik in populacja:
            waga = self.oblicz_wage(osobnik)
            wartosc = self.oblicz_wartosc(osobnik)
            przystosowanie = self.ocena_przystosowania(osobnik)

            wyniki.append({
                "osobnik": osobnik,
                "waga": waga,
                "wartosc": wartosc,
                "przystosowanie": przystosowanie
            })

        return wyniki

    def selekcja_ruletka(self, wyniki):
        osobniki = [wynik["osobnik"] for wynik in wyniki]
        przystosowania = [wynik["przystosowanie"] for wynik in wyniki]

        suma_przystosowania = sum(przystosowania)

        # Gdy wszystkie osobniki mają ocenę 0,
        # wybieramy losowo, z jednakową szansą.
        if suma_przystosowania == 0:
            return random.choices(
                osobniki,
                k=self.liczba_osobnikow
            )

        # Selekcja proporcjonalna do przystosowania
        nowa_populacja = random.choices(
            osobniki,
            weights=przystosowania,
            k=self.liczba_osobnikow
        )

        return nowa_populacja

    def krzyzowanie(self, populacja):
        nowa_populacja = []

        for i in range(0, len(populacja), 2):
            rodzic1 = populacja[i]
            rodzic2 = populacja[i + 1]

            if random.random() < self.prawdopodobienstwo_krzyzowania:
                # Losowanie punktu krzyżowania
                punkt = random.randint(1, len(rodzic1) - 1)

                potomek1 = rodzic1[:punkt] + rodzic2[punkt:]
                potomek2 = rodzic2[:punkt] + rodzic1[punkt:]

            else:
                # Brak krzyżowania - rodzice przechodzą dalej
                potomek1 = rodzic1.copy()
                potomek2 = rodzic2.copy()

            nowa_populacja.append(potomek1)
            nowa_populacja.append(potomek2)

        return nowa_populacja

    def mutacja(self, populacja):
        nowa_populacja = []

        for osobnik in populacja:
            nowy_osobnik = osobnik.copy()

            for i in range(len(nowy_osobnik)):
                if random.random() < self.prawdopodobienstwo_mutacji:
                    # Zmiana genu: 0 na 1 lub 1 na 0
                    nowy_osobnik[i] = 1 - nowy_osobnik[i]

            nowa_populacja.append(nowy_osobnik)

        return nowa_populacja


# Utworzenie obiektu
plecak = ProblemPlecakowy()

# Przykładowy osobnik
osobnik = [1, 0, 1, 1, 0, 0, 1, 0, 1, 1]

print("Waga plecaka:", plecak.oblicz_wage(osobnik))
print("Wartość przedmiotów:", plecak.oblicz_wartosc(osobnik))
print("Ocena przystosowania:", plecak.ocena_przystosowania(osobnik))

populacja = plecak.generuj_populacje()

print("\nPOCZĄTKOWA POPULACJA:")

for i, osobnik in enumerate(populacja, start=1):
    print(i, osobnik)

wyniki = plecak.ocen_populacje(populacja)

print("\nOCENA POPULACJI:")
print("-" * 75)

for i, wynik in enumerate(wyniki, start=1):
    print(
        f"Osobnik {i:2}: "
        f"Waga = {wynik['waga']:2}, "
        f"Wartość = {wynik['wartosc']:2}, "
        f"Przystosowanie = {wynik['przystosowanie']:2}"
    )

nowa_populacja = plecak.selekcja_ruletka(wyniki)

print("\nPOPULACJA PO SELEKCJI - RULETKA:")

for i, osobnik in enumerate(nowa_populacja, start=1):
    print(i, osobnik)

populacja_po_krzyzowaniu = plecak.krzyzowanie(nowa_populacja)

print("\nPOPULACJA PO KRZYŻOWANIU:")

for i, osobnik in enumerate(populacja_po_krzyzowaniu, start=1):
    print(i, osobnik)

populacja_po_mutacji = plecak.mutacja(populacja_po_krzyzowaniu)

print("\nPOPULACJA PO MUTACJI:")

for i, osobnik in enumerate(populacja_po_mutacji, start=1):
    print(i, osobnik)


wyniki_po_mutacji = plecak.ocen_populacje(populacja_po_mutacji)

print("\nOCENA POPULACJI PO MUTACJI:")
print("-" * 75)

for i, wynik in enumerate(wyniki_po_mutacji, start=1):
    print(
        f"Osobnik {i:2}: "
        f"Waga = {wynik['waga']:2}, "
        f"Wartość = {wynik['wartosc']:2}, "
        f"Przystosowanie = {wynik['przystosowanie']:2}"
    )

# Wybór najlepszego osobnika
najlepszy = max(
    wyniki_po_mutacji,
    key=lambda wynik: wynik["przystosowanie"]
)

print("\nNAJLEPSZY OSOBNIK PO PIERWSZEJ ITERACJI:")
print("Genotyp:", najlepszy["osobnik"])
print("Waga:", najlepszy["waga"])
print("Wartość:", najlepszy["wartosc"])
print("Przystosowanie:", najlepszy["przystosowanie"])


# DRUGA ITERACJA ALGORYTMU GENETYCZNEGO

print("\n========== DRUGA ITERACJA ==========")

# Selekcja
populacja_2 = plecak.selekcja_ruletka(wyniki_po_mutacji)

# Krzyżowanie
populacja_2 = plecak.krzyzowanie(populacja_2)

# Mutacja
populacja_2 = plecak.mutacja(populacja_2)

# Ocena nowej populacji
wyniki_2 = plecak.ocen_populacje(populacja_2)

print("\nWYNIKI DRUGIEJ ITERACJI:")

for i, wynik in enumerate(wyniki_2, start=1):
    print(
        f"Osobnik {i:2}: "
        f"Waga = {wynik['waga']:2}, "
        f"Wartość = {wynik['wartosc']:2}, "
        f"Przystosowanie = {wynik['przystosowanie']:2}"
    )

najlepszy_2 = max(
    wyniki_2,
    key=lambda wynik: wynik["przystosowanie"]
)

print("\nNAJLEPSZY OSOBNIK PO DRUGIEJ ITERACJI:")
print("Genotyp:", najlepszy_2["osobnik"])
print("Waga:", najlepszy_2["waga"])
print("Wartość:", najlepszy_2["wartosc"])
print("Przystosowanie:", najlepszy_2["przystosowanie"])

najlepszy_koncowy = max(
    [najlepszy, najlepszy_2],
    key=lambda wynik: wynik["przystosowanie"]
)

print("\nNAJLEPSZE ROZWIĄZANIE KOŃCOWE:")
print("Genotyp:", najlepszy_koncowy["osobnik"])
print("Waga:", najlepszy_koncowy["waga"])
print("Wartość:", najlepszy_koncowy["wartosc"])