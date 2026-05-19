# Importujemy bibliotekę `pandas` i nadajemy jej skróconą nazwę `pd`.
# `pandas` to popularna biblioteka w Pythonie służąca do pracy z danymi tabelarycznymi,
# czyli takimi, które przypominają tabelę w Excelu.
# Skrót `pd` jest standardowo używany przez programistów,
# żeby nie pisać za każdym razem pełnej nazwy `pandas`.
import pandas as pd


# Funkcja `pd.read_csv()` wczytuje dane z pliku CSV.
# Plik CSV to plik tekstowy, w którym dane są zapisane w formie tabeli,
# najczęściej rozdzielone przecinkami lub średnikami.
# Tutaj program próbuje otworzyć plik o nazwie `wynagrodzenia.csv`.
# Wczytane dane zostają zapisane do zmiennej `df`.
# Nazwa `df` pochodzi od `DataFrame`, czyli głównego typu danych w pandas.
# DataFrame można rozumieć jako tabelę z wierszami i kolumnami.
df = pd.read_csv("wynagrodzenia.csv")


# Funkcja `print()` wypisuje tekst na ekranie.
# Ten komunikat informuje użytkownika, że za chwilę zostanie wyświetlonych
# pierwszych 5 wierszy tabeli.
print("Pierwsze 5 wierszy:")

# Metoda `df.head()` pokazuje domyślnie pierwsze 5 wierszy DataFrame.
# Jest to przydatne, żeby szybko sprawdzić,
# czy plik został poprawnie wczytany i jak wyglądają dane.
print(df.head())


# Znak `\n` oznacza przejście do nowej linii.
# Dzięki temu przed kolejnym komunikatem pojawi się pusty odstęp,
# co poprawia czytelność wyników w konsoli.
# Ten komunikat informuje, że program pokaże ostatnie 5 wierszy danych.
print("\nOstatnie 5 wierszy:")

# Metoda `df.tail()` pokazuje domyślnie ostatnie 5 wierszy DataFrame.
# Dzięki temu można sprawdzić końcówkę pliku,
# na przykład czy dane nie urwały się albo czy ostatnie rekordy wyglądają poprawnie.
print(df.tail())


# Ten komunikat informuje użytkownika,
# że program za chwilę pokaże podstawowe informacje o całej tabeli.
print("\nInformacje o danych:")

# Metoda `df.info()` pokazuje techniczne informacje o DataFrame.
# Można tam zobaczyć między innymi:
# - liczbę wierszy,
# - liczbę kolumn,
# - nazwy kolumn,
# - liczbę niepustych wartości w każdej kolumnie,
# - typ danych w każdej kolumnie, na przykład `int`, `float` albo `object`.
# Uwaga: `df.info()` samo wypisuje wynik na ekranie,
# więc użycie go wewnątrz `print()` może dodatkowo wypisać `None`.
print(df.info())


# Ten komunikat informuje,
# że program będzie sprawdzał brakujące dane w każdej kolumnie.
print("Brakujące dane w każdej kolumnie:")

# Metoda `df.isnull()` sprawdza każdą komórkę tabeli
# i zwraca informację, czy w danym miejscu znajduje się brak danych.
# Brak danych to na przykład pusta wartość, oznaczana często jako `NaN`.
# Wynikiem `df.isnull()` jest tabela wartości logicznych:
# `True` oznacza, że dana komórka jest pusta,
# a `False` oznacza, że dana komórka zawiera jakąś wartość.
# Metoda `.sum()` zlicza wartości `True` w każdej kolumnie,
# czyli pokazuje, ile braków danych znajduje się w poszczególnych kolumnach.
print(df.isnull().sum())


# Ten komunikat informuje,
# że program pokaże podstawowe statystyki dla wszystkich kolumn liczbowych.
print("Statystyki dla wszystkich kolumn liczbowych:")

# Metoda `df.describe()` generuje podstawowe statystyki opisowe
# dla kolumn, które zawierają dane liczbowe.
# Pokazuje między innymi:
# - `count`, czyli liczbę niepustych wartości,
# - `mean`, czyli średnią,
# - `std`, czyli odchylenie standardowe,
# - `min`, czyli najmniejszą wartość,
# - `25%`, `50%`, `75%`, czyli kwartyle,
# - `max`, czyli największą wartość.
print(df.describe())


# Ten komunikat informuje,
# że program pokaże statystyki tylko dla dwóch konkretnych kolumn:
# `wiek` oraz `dochód`.
print("Statystyki tylko dla kolumn wiek i dochód:")

# Zapis `df[["wiek", "dochód"]]` wybiera z tabeli tylko dwie kolumny:
# kolumnę `wiek` oraz kolumnę `dochód`.
# Podwójne nawiasy kwadratowe są tutaj ważne,
# ponieważ wybieramy więcej niż jedną kolumnę.
# Następnie metoda `.describe()` liczy statystyki tylko dla tych wybranych kolumn.
print(df[["wiek", "dochód"]].describe())


# Tworzymy nową zmienną `wiek_i_dochod`,
# do której zapisujemy tylko dwie kolumny z oryginalnego DataFrame:
# `wiek` oraz `dochód`.
# Oryginalna tabela `df` nadal istnieje i nie zostaje tutaj usunięta.
# Ta zmienna zawiera mniejszą tabelę, złożoną tylko z wybranych kolumn.
wiek_i_dochod = df[["wiek", "dochód"]]

# Tworzymy nową zmienną `powyzej_30`,
# która będzie zawierała tylko te wiersze,
# w których wartość w kolumnie `wiek` jest większa niż 30.
# Wyrażenie `df["wiek"] > 30` tworzy warunek logiczny dla każdego wiersza.
# Następnie `df[...]` wybiera tylko te wiersze,
# dla których warunek jest prawdziwy.
powyzej_30 = df[df["wiek"] > 30]

# Tworzymy nową zmienną `powyzej_30_kobiety`,
# która zawiera tylko kobiety powyżej 30 roku życia.
# Warunek `df["wiek"] > 30` sprawdza, czy osoba ma więcej niż 30 lat.
# Warunek `df["płeć"] == "K"` sprawdza, czy w kolumnie `płeć`
# znajduje się wartość `"K"`, czyli najprawdopodobniej kobieta.
# Operator `&` oznacza logiczne "i",
# czyli oba warunki muszą być spełnione jednocześnie.
# Nawiasy wokół warunków są konieczne,
# ponieważ pandas wymaga ich przy łączeniu wielu warunków.
powyzej_30_kobiety = df[(df["wiek"] > 30) & (df["płeć"] == "K")]


# Ten komunikat informuje,
# że program wyświetli tabelę zawierającą tylko kolumny `wiek` i `dochód`.
print("Tylko kolumny wiek i dochód:")

# Wyświetlamy pierwsze 5 wierszy z tabeli `wiek_i_dochod`.
# Dzięki `.head()` nie pokazujemy całej tabeli,
# tylko jej początek, żeby wynik był czytelniejszy.
print(wiek_i_dochod.head())


# Ten komunikat informuje,
# że program pokaże osoby, których wiek jest większy niż 30.
print("Osoby powyżej 30 lat:")

# Wyświetlamy pierwsze 5 wierszy z tabeli `powyzej_30`.
# Ta tabela zawiera tylko osoby spełniające warunek `wiek > 30`.
print(powyzej_30.head())


# Ten komunikat informuje,
# że program pokaże tylko kobiety powyżej 30 roku życia.
print("Tylko kobiety powyżej 30 lat:")

# Wyświetlamy pierwsze 5 wierszy z tabeli `powyzej_30_kobiety`.
# Ta tabela zawiera tylko rekordy, które spełniły dwa warunki:
# osoba ma więcej niż 30 lat oraz jej płeć to `"K"`.
print(powyzej_30_kobiety.head())


# Tworzymy zmienną `sredni_dochod_plec`,
# w której zapisujemy średni dochód pogrupowany według płci.
# Metoda `groupby("płeć")` dzieli dane na grupy według wartości w kolumnie `płeć`.
# Następnie `["dochód"]` oznacza, że interesuje nas tylko kolumna `dochód`.
# Metoda `.mean()` oblicza średnią wartość dochodu osobno dla każdej płci.
# Metoda `.round(2)` zaokrągla wynik do 2 miejsc po przecinku.
sredni_dochod_plec = df.groupby("płeć")["dochód"].mean().round(2)


# Ten komunikat informuje,
# że program wypisze średni dochód z podziałem na płeć.
print("Średni dochód według płci:")

# Wyświetlamy obliczony wcześniej średni dochód według płci.
# Wynikiem będzie najczęściej mała tabela,
# gdzie indeksami są wartości z kolumny `płeć`,
# a wartościami są średnie dochody.
print(sredni_dochod_plec)


# Tworzymy zmienną `agregaty`,
# która zawiera kilka różnych statystyk policzonych według płci.
# Ponownie używamy `groupby("płeć")`,
# czyli dzielimy dane na grupy według kolumny `płeć`.
# Metoda `.agg()` pozwala obliczyć kilka statystyk naraz
# dla różnych kolumn.
agregaty = df.groupby("płeć").agg({

    # Dla kolumny `dochód` liczymy trzy statystyki:
    # `mean`, czyli średnią,
    # `median`, czyli medianę,
    # oraz `std`, czyli odchylenie standardowe.
    # Odchylenie standardowe pokazuje,
    # jak bardzo wartości różnią się od średniej.
    "dochód": ["mean", "median", "std"],

    # Dla kolumny `wiek` liczymy:
    # `min`, czyli najmniejszy wiek w danej grupie,
    # `max`, czyli największy wiek w danej grupie,
    # oraz `count`, czyli liczbę osób w danej grupie.
    "wiek": ["min", "max", "count"]

# Po obliczeniu agregatów zaokrąglamy wartości liczbowe do 2 miejsc po przecinku.
}).round(2)


# Ten komunikat informuje,
# że program pokaże bardziej rozbudowane statystyki według płci.
print("Agregaty według płci:")

# Wyświetlamy tabelę `agregaty`.
# Tabela będzie miała grupy według płci
# oraz kilka statystyk dla dochodu i wieku.
print(agregaty)


# Definiujemy własną funkcję o nazwie `przydziel_wiek`.
# Funkcja przyjmuje jeden argument o nazwie `wiek`.
# Jej zadaniem jest przypisanie osoby do grupy wiekowej
# na podstawie podanej liczby.
def przydziel_wiek(wiek):

    # Ten warunek sprawdza, czy przekazany do funkcji wiek jest mniejszy niż 30.
    # Jeśli tak, funkcja zwróci tekst `"młody"`.
    if wiek < 30:

        # Instrukcja `return` zwraca wynik działania funkcji.
        # Po wykonaniu `return` funkcja kończy swoje działanie.
        return "młody"

    # Ten warunek sprawdzany jest tylko wtedy,
    # gdy poprzedni warunek `wiek < 30` był fałszywy.
    # Sprawdza, czy wiek jest mniejszy niż 60.
    # W praktyce oznacza to osoby od 30 do 59 lat.
    elif wiek < 60:

        # Jeśli wiek mieści się w zakresie od 30 do 59,
        # funkcja zwraca tekst `"dorosły"`.
        return "dorosły"

    # Blok `else` wykona się wtedy,
    # gdy żaden wcześniejszy warunek nie był spełniony.
    # Skoro wiek nie jest mniejszy niż 30 ani mniejszy niż 60,
    # to oznacza, że wiek wynosi 60 lub więcej.
    else:

        # Dla wieku 60 lub więcej funkcja zwraca tekst `"senior"`.
        return "senior"


# Tworzymy nową kolumnę w tabeli `df` o nazwie `wiek_grupa`.
# Zapis `df["wiek_grupa"] = ...` oznacza,
# że dodajemy nową kolumnę albo nadpisujemy istniejącą kolumnę o tej nazwie.
# Metoda `.apply(przydziel_wiek)` uruchamia funkcję `przydziel_wiek`
# dla każdej wartości z kolumny `wiek`.
# Dzięki temu każda osoba dostaje etykietę grupy wiekowej:
# `"młody"`, `"dorosły"` albo `"senior"`.
df["wiek_grupa"] = df["wiek"].apply(przydziel_wiek)


# Ten komunikat informuje,
# że program pokaże nowo utworzoną kolumnę `wiek_grupa`.
print("Kolumna wiek_grupa:")

# Wyświetlamy pierwsze 10 wierszy tylko z kolumn `wiek` i `wiek_grupa`.
# Dzięki temu można łatwo sprawdzić,
# czy funkcja poprawnie przypisała grupy wiekowe do konkretnych wartości wieku.
print(df[["wiek", "wiek_grupa"]].head(10))


# Tworzymy zmienną `sredni_dochod_wg_grupy`,
# w której zapisujemy średni dochód według grupy wiekowej.
# Metoda `groupby("wiek_grupa", observed=False)` grupuje dane
# według wartości w kolumnie `wiek_grupa`.
# Parametr `observed=False` ma znaczenie głównie przy danych kategorycznych.
# Oznacza, że pandas może uwzględnić także kategorie,
# które istnieją jako możliwe wartości, nawet jeśli nie pojawiły się w danych.
# Następnie `["dochód"]` wybiera kolumnę dochodu,
# `.mean()` liczy średnią,
# a `.round(2)` zaokrągla wynik do 2 miejsc po przecinku.
sredni_dochod_wg_grupy = df.groupby("wiek_grupa", observed=False)["dochód"].mean().round(2)


# Ten komunikat informuje,
# że program pokaże średni dochód dla każdej grupy wiekowej.
print("Średni dochód według grupy wiekowej: ")

# Wyświetlamy średni dochód pogrupowany według wartości:
# `"młody"`, `"dorosły"` i `"senior"`.
print(sredni_dochod_wg_grupy)


# Ten komunikat informuje,
# że program pokaże liczbę osób w każdej kategorii stanu cywilnego.
print("Liczba osób według stanu cywilnego:")

# Zapis `df["stan_cywilny"]` wybiera kolumnę `stan_cywilny`.
# Metoda `.value_counts()` liczy,
# ile razy występuje każda unikalna wartość w tej kolumnie.
# Dzięki temu można zobaczyć na przykład,
# ile osób jest w związku małżeńskim, ile jest singlami itd.,
# zależnie od tego, jakie wartości znajdują się w pliku.
print(df["stan_cywilny"].value_counts())


# Ten komunikat informuje,
# że program pokaże 10 osób z najwyższym dochodem.
print("TOP 10 osób z najwyższym dochodem:")

# Metoda `df.sort_values("dochód", ascending=False)` sortuje całą tabelę
# według kolumny `dochód`.
# Parametr `ascending=False` oznacza sortowanie malejące,
# czyli od największej wartości do najmniejszej.
# Następnie `.head(10)` wybiera pierwsze 10 wierszy po sortowaniu.
# W efekcie dostajemy 10 rekordów z najwyższym dochodem.
print(df.sort_values("dochód", ascending=False).head(10))


# Ten komunikat oddziela końcową część programu,
# w której wyświetlane jest krótkie podsumowanie całego zbioru danych.
print("PODSUMOWANIE:")

# Funkcja `len(df)` zwraca liczbę wierszy w DataFrame.
# W tym przypadku oznacza to liczbę rekordów,
# czyli liczbę osób lub obserwacji znajdujących się w pliku.
# F-string, czyli zapis z literą `f` przed cudzysłowem,
# pozwala wstawić wynik wyrażenia bezpośrednio do tekstu.
print(f"Liczba rekordów: {len(df)}")

# Zapis `df['wiek']` wybiera kolumnę `wiek`.
# Metoda `.mean()` oblicza średnią wartość w tej kolumnie.
# Fragment `:.2f` oznacza,
# że wynik zostanie wyświetlony jako liczba z 2 miejscami po przecinku.
print(f"Średni wiek: {df['wiek'].mean():.2f}")

# Zapis `df['dochód']` wybiera kolumnę `dochód`.
# Metoda `.mean()` oblicza średni dochód dla wszystkich rekordów.
# Formatowanie `:.2f` sprawia,
# że wynik będzie pokazany z dokładnością do 2 miejsc po przecinku.
print(f"Średni dochód: {df['dochód'].mean():.2f}")

# Metoda `.median()` oblicza medianę dochodu.
# Mediana to wartość środkowa po uporządkowaniu danych od najmniejszej do największej.
# Często jest przydatna przy analizie zarobków,
# ponieważ pojedyncze bardzo wysokie dochody mogą mocno zawyżać średnią.
# Formatowanie `:.2f` ponownie ogranicza wynik do 2 miejsc po przecinku.
print(f"Mediana dochodu: {df['dochód'].median():.2f}")