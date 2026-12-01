# Problem plecakowy – Algorytm genetyczny

## Opis projektu

Projekt przedstawia rozwiązanie problemu plecakowego z wykorzystaniem algorytmu genetycznego.

Celem jest wybranie zestawu przedmiotów o jak największej łącznej wartości, przy zachowaniu ograniczenia maksymalnej wagi plecaka.

### 1.Dane problemu

Liczba przedmiotów: 10

Maksymalna waga plecaka: 52

Zestaw danych: 12

### 2.Parametry algorytmu

Liczebność populacji: 20 osobników

Prawdopodobieństwo krzyżowania: 0,8

Prawdopodobieństwo mutacji: 0,1

Liczba iteracji: 2

Selekcja: metoda ruletki

Krzyżowanie: jednopunktowe

### 3.Kodowanie

Każdy osobnik jest reprezentowany przez ciąg 10 genów:

1 – przedmiot zostaje umieszczony w plecaku

0 – przedmiot zostaje pominięty

Osobnik przekraczający maksymalną wagę otrzymuje ocenę przystosowania równą 0.

### 4.Technologie

Python

Moduł random

Uruchomienie

### 5. Uruchom plik problem_plecakowy.py.

## Autor

Projekt edukacyjny.
