# Importujemy bibliotekę `pandas` i nadajemy jej skróconą nazwę `pd`.
# Pandas służy do pracy z danymi w formie tabeli,
# czyli podobnie jak w Excelu: mamy kolumny i wiersze.
# W tym programie pandas będzie użyty do stworzenia tabeli z losowymi klientami
# oraz do zapisania tej tabeli do pliku CSV.
import pandas as pd

# Importujemy bibliotekę `numpy` i nadajemy jej skróconą nazwę `np`.
# NumPy służy między innymi do pracy z liczbami, tablicami i losowaniem danych.
# Tutaj użyjemy jej do losowego wybierania imion i miast z przygotowanych list.
import numpy as np


# Ustawiamy ziarno losowości, czyli tak zwany `seed`.
# Funkcja `np.random.seed(42)` sprawia, że losowanie będzie powtarzalne.
# Oznacza to, że za każdym uruchomieniem programu zostaną wylosowane
# dokładnie te same imiona i miasta w tej samej kolejności.
# Liczba `42` jest po prostu wybraną wartością startową dla generatora losowego.
# Można wpisać inną liczbę, ale wtedy wyniki losowania będą inne.
np.random.seed(42)


# Tworzymy listę o nazwie `imiona`.
# Lista w Pythonie przechowuje wiele wartości w jednej zmiennej.
# Tutaj lista zawiera przykładowe imiona,
# z których program będzie później losował imię dla każdego klienta.
# Każde imię jest tekstem, czyli typem `str`,
# dlatego znajduje się w cudzysłowie.
imiona = ["Anna", "Paweł", "Piotr", "Radosław", "Leon", "Maria", "Błażej", "Agata", "Joanna", "Sara", "Ludmiła", "Leonard", "Wiktoria", "Alicja", "Amanda", "Amadeusz", "Tomasz"]

# Tworzymy listę o nazwie `miasta`.
# Działa ona podobnie jak lista `imiona`,
# ale zamiast imion przechowuje nazwy miast.
# Z tej listy program będzie losował miasto dla każdego klienta.
# Dzięki temu każdy wygenerowany klient dostanie losowe miasto z podanej listy.
miasta = ["Warszawa", "Wrocław", "Pcim Dolny", "Adamczycha", "Józefów", "Wałbrzych", "Kraków", "Limanowa", "Mszana Dolna", "Wejherowo", "Gdańsk", "Szczecin", "Kobyla Góra", "Poznań", "Toruń"]


# Tworzymy DataFrame, czyli tabelę pandas.
# `pd.DataFrame({...})` buduje tabelę na podstawie słownika.
# W tym słowniku klucze, takie jak `klient_id`, `imie` i `miasto`,
# staną się nazwami kolumn.
# Wartości przypisane do tych kluczy staną się danymi w tych kolumnach.
# Cała tabela zostaje zapisana do zmiennej `df_random_klienci`.
df_random_klienci = pd.DataFrame({

    # Tworzymy kolumnę `klient_id`.
    # Funkcja `range(1, 1001)` generuje kolejne liczby od 1 do 1000.
    # Ważne: druga liczba w `range`, czyli `1001`, nie jest wliczana.
    # Dlatego zakres kończy się na 1000.
    # Ta kolumna będzie identyfikatorem klienta,
    # czyli każdy klient dostanie swój unikalny numer.
    'klient_id': range(1, 1001),

    # Tworzymy kolumnę `imie`.
    # Funkcja `np.random.choice(imiona, 1000)` losuje 1000 wartości
    # z wcześniej przygotowanej listy `imiona`.
    # Losowanie odbywa się ze zwracaniem,
    # czyli to samo imię może pojawić się wiele razy.
    # Dzięki temu każdy z 1000 klientów dostaje losowo wybrane imię.
    'imie': np.random.choice(imiona, 1000),

    # Tworzymy kolumnę `miasto`.
    # Funkcja `np.random.choice(miasta, 1000)` losuje 1000 wartości
    # z listy `miasta`.
    # Tak samo jak przy imionach, jedno miasto może zostać wylosowane wiele razy.
    # Dzięki temu każdy klient dostaje losowo przypisane miasto.
    'miasto': np.random.choice(miasta, 1000),
})


# Zapisujemy utworzoną tabelę do pliku CSV.
# Metoda `.to_csv()` zapisuje DataFrame jako plik tekstowy z danymi tabelarycznymi.
# Nazwa pliku to `"random_klienci.csv"`,
# więc po uruchomieniu programu powstanie plik o takiej nazwie.
# Parametr `index=False` oznacza, że pandas nie zapisze dodatkowej kolumny z indeksem wierszy.
# Bez tego parametru w pliku mogłaby pojawić się dodatkowa kolumna 0, 1, 2, 3 itd.
# Parametr `encoding="utf-8-sig"` ustawia kodowanie pliku.
# Jest to przydatne przy polskich znakach, takich jak `ł`, `ą`, `ę`, `ó`.
# Dzięki temu plik CSV powinien poprawnie otwierać się na przykład w Excelu.
df_random_klienci.to_csv("random_klienci.csv", index=False, encoding="utf-8-sig")