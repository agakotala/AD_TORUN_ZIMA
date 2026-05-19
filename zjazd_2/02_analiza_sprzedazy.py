# Importujemy bibliotekę `pandas` i nadajemy jej skróconą nazwę `pd`.
# Pandas służy do pracy z danymi tabelarycznymi, czyli takimi,
# które wyglądają podobnie jak arkusz w Excelu: mają kolumny i wiersze.
# Będziemy jej używać głównie do wczytania pliku CSV, czyszczenia danych,
# filtrowania danych oraz grupowania wyników.
import pandas as pd

# Importujemy bibliotekę `numpy` i nadajemy jej skróconą nazwę `np`.
# NumPy służy do szybkich obliczeń matematycznych na liczbach i tablicach.
# W tym programie używamy jej między innymi do liczenia średniej,
# mediany, minimum, maksimum oraz korelacji.
import numpy as np


# Definiujemy funkcję o nazwie `analiza_sprzedazy_pandas_numpy`.
# Funkcja to wydzielony blok kodu, który można później uruchomić po nazwie.
# Tutaj cała analiza sprzedaży znajduje się w jednej funkcji,
# dzięki czemu kod jest bardziej uporządkowany.
def analiza_sprzedazy_pandas_numpy():

    # Rozpoczynamy blok `try`, czyli fragment kodu,
    # w którym może wystąpić błąd.
    # Program spróbuje wykonać kod znajdujący się w tym bloku.
    # Jeśli pojawi się błąd, zostanie on obsłużony w sekcji `except`.
    try:

        # Funkcja `pd.read_csv()` wczytuje dane z pliku CSV.
        # Plik CSV to plik tekstowy zawierający dane tabelaryczne.
        # Program próbuje wczytać plik `sprzedaz.csv`,
        # który znajduje się katalog wyżej, dlatego przed nazwą pliku jest `../`.
        # Parametr `encoding="utf-8-sig"` pomaga poprawnie odczytać polskie znaki
        # oraz usuwać problem z niewidocznym znakiem BOM na początku pliku.
        # Wczytane dane zostają zapisane do zmiennej `df`.
        # `df` oznacza DataFrame, czyli tabelę danych w pandas.
        df = pd.read_csv("../sprzedaz.csv", encoding="utf-8-sig")

    # Ten blok wykona się, jeśli Python nie znajdzie pliku `sprzedaz.csv`.
    # `FileNotFoundError` oznacza konkretny błąd braku pliku.
    except FileNotFoundError:

        # Wyświetlamy użytkownikowi komunikat,
        # że plik wymagany do działania programu nie został znaleziony.
        print("Błąd: Plik 'sprzedaz.csv' nie został znaleziony")

        # Instrukcja `return` kończy działanie funkcji.
        # Nie ma sensu wykonywać dalszej analizy,
        # jeśli dane nie zostały wczytane.
        return

    # Ten blok obsługuje każdy inny błąd,
    # który może pojawić się podczas wczytywania pliku.
    # `Exception as e` zapisuje szczegóły błędu do zmiennej `e`.
    except Exception as e:

        # Wyświetlamy komunikat błędu.
        # Dzięki f-stringowi `{e}` zostanie zastąpione konkretną treścią błędu.
        print(f"Błąd podczas wczytywania pliku: {e}")

        # Kończymy działanie funkcji,
        # bo jeśli pliku nie dało się poprawnie wczytać,
        # dalsze operacje na danych nie mają sensu.
        return


    # W tej części czyścimy nazwy kolumn w tabeli.
    # Czasami po wczytaniu CSV nazwy kolumn mogą zawierać ukryte znaki,
    # spacje na początku lub końcu albo znak BOM.
    # Dlatego tworzymy poprawione nazwy kolumn i przypisujemy je z powrotem do `df.columns`.
    df.columns = (

        # `pd.Index(df.columns)` zamienia listę nazw kolumn na obiekt Index pandas.
        # Dzięki temu można wygodnie używać metod tekstowych na nazwach kolumn.
        pd.Index(df.columns)

        # `.astype(str)` zamienia wszystkie nazwy kolumn na tekst.
        # To zabezpieczenie na wypadek, gdyby jakaś nazwa kolumny nie była tekstem.
        .astype(str)

        # `.str.replace("\ufeff", "", regex=False)` usuwa znak BOM,
        # czyli niewidoczny znak, który czasem pojawia się na początku plików CSV.
        # `regex=False` oznacza, że szukamy zwykłego tekstu,
        # a nie wzorca wyrażenia regularnego.
        .str.replace("\ufeff", "", regex=False)

        # `.str.strip()` usuwa białe znaki z początku i końca nazwy kolumny,
        # na przykład spacje albo znaki nowej linii.
        .str.strip()
    )


    # Tworzymy listę wymaganych kolumn.
    # Program zakłada, że plik CSV musi zawierać właśnie te kolumny,
    # żeby analiza sprzedaży mogła zostać wykonana poprawnie.
    # Jeśli którejś z tych kolumn zabraknie, program przerwie działanie.
    wymagane = ["transakcja_id", "produkt", "ilość", "cena"]


    # Tworzymy listę brakujących kolumn.
    # Wyrażenie listowe sprawdza każdą nazwę z listy `wymagane`.
    # Jeśli dana kolumna nie znajduje się w `df.columns`,
    # zostaje dodana do listy `brakujace`.
    # Dzięki temu możemy później poinformować użytkownika,
    # których dokładnie kolumn brakuje w pliku.
    brakujace = [c for c in wymagane if c not in df.columns]


    # Sprawdzamy, czy lista `brakujace` zawiera jakiekolwiek elementy.
    # Pusta lista oznacza, że niczego nie brakuje.
    # Lista z elementami oznacza, że plik CSV nie ma wszystkich wymaganych kolumn.
    if brakujace:

        # Wyświetlamy komunikat błędu z nazwami brakujących kolumn.
        # Dzięki temu użytkownik wie, co trzeba poprawić w pliku CSV.
        print(f"Błąd: brakuje kolumn w pliku CSV: {brakujace}")

        # Kończymy działanie funkcji,
        # ponieważ bez wymaganych kolumn dalsza analiza nie może działać poprawnie.
        return


    # Konwertujemy kolumnę `transakcja_id` na wartości liczbowe.
    # `pd.to_numeric()` próbuje zamienić dane na liczby.
    # Parametr `errors="coerce"` oznacza,
    # że jeśli jakaś wartość nie da się zamienić na liczbę,
    # zostanie zamieniona na `NaN`, czyli brak danych.
    df["transakcja_id"] = pd.to_numeric(df["transakcja_id"], errors="coerce")

    # Konwertujemy kolumnę `ilość` na wartości liczbowe.
    # Jest to potrzebne, ponieważ później będziemy sprawdzać zakres ilości,
    # sumować ilość oraz mnożyć ją przez cenę.
    df["ilość"] = pd.to_numeric(df["ilość"], errors="coerce")

    # Konwertujemy kolumnę `cena` na wartości liczbowe.
    # Cena musi być liczbą, ponieważ później będzie używana do obliczania przychodu.
    df["cena"] = pd.to_numeric(df["cena"], errors="coerce")


    # Kolumnę `produkt` zamieniamy na tekst.
    # Dzięki temu mamy pewność, że można używać na niej metod tekstowych.
    # `.str.strip()` usuwa spacje z początku i końca nazwy produktu.
    # To przydatne, bo `"A"` i `" A "` dla komputera są różnymi tekstami.
    df["produkt"] = df["produkt"].astype(str).str.strip()

    # Do zmiennej `przed` zapisujemy liczbę wierszy przed usuwaniem brakujących danych.
    # `len(df)` zwraca liczbę rekordów w tabeli.
    # Ta zmienna mogłaby być użyta do sprawdzenia,
    # ile rekordów zostało usuniętych podczas czyszczenia danych.
    przed = len(df)


    # Usuwamy wiersze, w których brakuje danych w ważnych kolumnach.
    # `dropna()` usuwa rekordy zawierające `NaN`.
    # Parametr `subset=[...]` mówi, że interesują nas tylko podane kolumny:
    # `transakcja_id`, `produkt`, `ilość` i `cena`.
    # Jeśli w którejś z tych kolumn w danym wierszu jest brak danych,
    # cały wiersz zostanie usunięty.
    df = df.dropna(subset=["transakcja_id", "produkt", "ilość", "cena"])


    # Po usunięciu braków danych zamieniamy `transakcja_id` na typ `int`,
    # czyli liczbę całkowitą.
    # Identyfikator transakcji powinien być liczbą całkowitą,
    # na przykład 1, 2, 3, a nie liczbą z przecinkiem.
    df["transakcja_id"] = df["transakcja_id"].astype(int)

    # Zamieniamy kolumnę `ilość` na typ `int`.
    # Ilość sprzedanych sztuk również powinna być liczbą całkowitą,
    # ponieważ nie sprzedajemy na przykład 2.5 sztuki produktu.
    df["ilość"] = df["ilość"].astype(int)

    # Zamieniamy kolumnę `cena` na typ `float`.
    # `float` oznacza liczbę zmiennoprzecinkową,
    # czyli taką, która może mieć część dziesiętną,
    # na przykład 19.99.
    df["cena"] = df["cena"].astype(float)


    # Tworzymy maskę logiczną dla kolumny `produkt`.
    # Maska logiczna to seria wartości True/False dla każdego wiersza.
    # `.str.match(r"^[A-E]$", na=False)` sprawdza,
    # czy produkt jest dokładnie jedną literą od A do E.
    # `^` oznacza początek tekstu, `$` oznacza koniec tekstu,
    # a `[A-E]` oznacza jedną literę z zakresu od A do E.
    # `na=False` oznacza, że brakujące wartości mają być traktowane jako False.
    mask_produkt = df["produkt"].str.match(r"^[A-E]$", na=False)

    # Tworzymy maskę logiczną dla kolumny `ilość`.
    # `.between(1, 9, inclusive="both")` sprawdza,
    # czy liczba sztuk mieści się w zakresie od 1 do 9 włącznie.
    # `inclusive="both"` oznacza, że wartości graniczne 1 i 9 też są akceptowane.
    mask_ilosc = df["ilość"].between(1, 9, inclusive="both")


    # Filtrujemy tabelę, zostawiając tylko te wiersze,
    # które spełniają oba warunki jednocześnie:
    # produkt musi być literą od A do E,
    # a ilość musi być od 1 do 9.
    # Operator `&` oznacza logiczne "i".
    # `.copy()` tworzy kopię przefiltrowanych danych,
    # co pomaga uniknąć ostrzeżeń pandas przy późniejszej modyfikacji tabeli.
    df = df[mask_produkt & mask_ilosc].copy()


    # Do zmiennej `po` zapisujemy liczbę wierszy po czyszczeniu i filtrowaniu danych.
    # Można to porównać ze zmienną `przed`,
    # żeby zobaczyć, ile rekordów zostało odrzuconych.
    po = len(df)


    # Sprawdzamy, czy po filtrowaniu zostały jakiekolwiek dane.
    # Jeśli `po == 0`, oznacza to, że tabela jest pusta
    # i nie ma czego analizować.
    if po == 0:

        # Wyświetlamy komunikat informujący,
        # że po czyszczeniu nie ma danych do dalszej analizy.
        print("Brak danych do analizy")

        # Kończymy działanie funkcji,
        # ponieważ na pustej tabeli nie da się policzyć sensownych statystyk.
        return


    # Tworzymy nową kolumnę `przychod`.
    # Przychód dla jednej transakcji liczymy jako ilość sprzedanych sztuk razy cena.
    # Na przykład jeśli sprzedano 3 sztuki po 10 zł,
    # to przychód wynosi 3 * 10 = 30 zł.
    df["przychod"] = df["ilość"] * df["cena"]


    # Wypisujemy nagłówek sekcji z podstawowymi statystykami sprzedaży.
    # Dzięki temu wynik w konsoli jest czytelniej podzielony na części.
    print("=== PODSTAWOWE STATYSTYKI SPRZEDAŻY ===")


    # `len(df)` zwraca liczbę wierszy w tabeli.
    # Po wcześniejszym czyszczeniu każdy wiersz oznacza jedną poprawną transakcję.
    # Dlatego wynik zapisujemy jako liczbę transakcji.
    liczba_transakcji = len(df)

    # Wyświetlamy liczbę transakcji.
    # F-string pozwala wstawić wartość zmiennej bezpośrednio do tekstu.
    print(f"Liczba transakcji: {liczba_transakcji}")


    # Sumujemy wartości z kolumny `przychod`.
    # `.sum()` dodaje wszystkie przychody z pojedynczych transakcji.
    # W efekcie otrzymujemy całkowity przychód ze sprzedaży.
    laczny_przychod = df["przychod"].sum()

    # Wyświetlamy łączny przychód.
    # `:.2f` oznacza, że liczba zostanie pokazana z dwoma miejscami po przecinku.
    print(f"Liczba przychód: {laczny_przychod:.2f} zł")


    # Obliczamy średnią wartość transakcji.
    # `df["przychod"].to_numpy()` zamienia kolumnę pandas na tablicę NumPy.
    # `np.mean(...)` liczy średnią arytmetyczną z wartości w tej tablicy.
    # Wynik zapisujemy do zmiennej `srednia_trans`.
    srednia_trans = np.mean(df["przychod"].to_numpy())

    # Wyświetlamy średnią wartość jednej transakcji.
    # `:.2f` formatuje wynik do dwóch miejsc po przecinku.
    print(f"Średnia wartość transakcji: {srednia_trans:.2f} zł")


    # Sumujemy wszystkie wartości z kolumny `ilość`.
    # Otrzymujemy łączną liczbę sprzedanych sztuk wszystkich produktów.
    # `int(...)` zamienia wynik na liczbę całkowitą.
    laczna_ilosc = int(df["ilość"].sum())

    # Wyświetlamy łączną liczbę sprzedanych sztuk.
    print(f"Łączna liczba sprzedanych sztuk: {laczna_ilosc}")


    # Wypisujemy nagłówek sekcji dotyczącej analizy produktów.
    print("\n=== ANALIZA PRODUKTÓW ===")

    # Informujemy użytkownika,
    # że za chwilę zostanie pokazany ranking produktów według przychodu.
    print("Ranking produktów według przychodu: ")


    # Tworzymy tabelę `produkty`, która zawiera podsumowanie dla każdego produktu.
    # Najpierw grupujemy dane według kolumny `produkt`,
    # czyli osobno analizujemy produkt A, B, C, D i E.
    produkty = (

        # `groupby("produkt")` dzieli tabelę na grupy według nazwy produktu.
        df.groupby("produkt")

        # `.agg(...)` pozwala policzyć kilka statystyk dla każdej grupy.
        .agg(

            # Dla każdej grupy liczymy sumę przychodu.
            # Nowa kolumna w wyniku będzie miała nazwę `przychod`.
            przychod=("przychod", "sum"),

            # Dla każdej grupy liczymy łączną liczbę sprzedanych sztuk.
            # Wynik zapisze się w kolumnie `ilosc`.
            ilosc=("ilość", "sum"),

            # Dla każdej grupy liczymy liczbę transakcji.
            # `count` zlicza liczbę niepustych wartości w kolumnie `transakcja_id`.
            transakcje=("transakcja_id", "count"),
        )

        # Sortujemy produkty według kolumny `przychod`.
        # `ascending=False` oznacza sortowanie malejące,
        # czyli produkt z największym przychodem będzie na górze.
        .sort_values("przychod", ascending=False)
    )


    # Przechodzimy pętlą przez każdy produkt w tabeli `produkty`.
    # `.iterrows()` zwraca pary: indeks wiersza oraz dane wiersza.
    # Tutaj indeksem jest nazwa produktu, a `row` zawiera jego statystyki.
    for produkt, row in produkty.iterrows():

        # Wyświetlamy informacje o danym produkcie.
        # Pokazujemy przychód, liczbę sprzedanych sztuk oraz liczbę transakcji.
        # `:.2f` formatuje przychód do dwóch miejsc po przecinku.
        # `int(...)` zamienia wartości na liczby całkowite,
        # żeby wyglądały czytelniej w wyniku.
        print(
            f"Produkt {produkt}: {row['przychod']:.2f} zł"
            f"({int(row['ilosc'])} szt., {int(row['transakcje'])} transakcji."
        )


    # Wypisujemy nagłówek sekcji dotyczącej efektywności produktów.
    print("\n=== EFEKTYWNOŚĆ PRODUKTÓW ===")


    # Tworzymy tabelę `efektywnosc`,
    # która pokazuje średnie wartości dla każdego produktu.
    efektywnosc = (

        # Grupujemy dane według produktu.
        # Dzięki temu osobno liczymy statystyki dla produktu A, B, C, D i E.
        df.groupby("produkt")

        # Liczymy kilka średnich wartości dla każdej grupy produktu.
        .agg(

            # Średnia liczba sztuk sprzedawanych w jednej transakcji.
            srednia_ilosc=("ilość", "mean"),

            # Średnia cena produktu w transakcjach.
            srednia_cena=("cena", "mean"),

            # Średni przychód z jednej transakcji danego produktu.
            sredni_przychod=("przychod", "mean"),
        )

        # Sortujemy wynik według indeksu,
        # czyli według nazw produktów w kolejności alfabetycznej.
        .sort_index()
    )


    # Przechodzimy przez każdy produkt w tabeli `efektywnosc`.
    # Dla każdego produktu wyświetlimy jego średnie wartości.
    for produkt, row in efektywnosc.iterrows():

        # Wyświetlamy nazwę produktu.
        print(f"Produkt {produkt}:")

        # Wyświetlamy średnią ilość sztuk na transakcję.
        # `:.1f` oznacza jedno miejsce po przecinku.
        print(f"Średnia ilość/szt.: {row['srednia_ilosc']:.1f}")

        # Wyświetlamy średnią cenę produktu.
        # `:.2f` oznacza dwa miejsca po przecinku.
        print(f"Średnia cena: {row['srednia_cena']:.2f} zł")

        # Wyświetlamy średni przychód z jednej transakcji dla danego produktu.
        print(f"Średni przychód/trans.: {row['sredni_przychod']:.2f} zł")


    # Wypisujemy nagłówek sekcji dotyczącej wielkości transakcji.
    print("\n=== ANALIZA WIELKOŚCI TRANSAKCJI ===")

    # Informujemy, że program pokaże,
    # ile transakcji było dla różnych liczby sprzedanych sztuk.
    print("Rozkład transakcji według liczby sztuk:")


    # `df["ilość"]` wybiera kolumnę z liczbą sprzedanych sztuk.
    # `.value_counts()` liczy, ile razy występuje każda wartość.
    # Na przykład ile było transakcji po 1 sztuce, ile po 2 sztuki itd.
    # `.sort_index()` sortuje wynik według liczby sztuk,
    # a nie według liczby wystąpień.
    rozklad_ilosci = df["ilość"].value_counts().sort_index()


    # Pętla przechodzi przez rozkład ilości.
    # `ilosc` to liczba sztuk w transakcji,
    # a `liczba` to liczba transakcji z taką ilością sztuk.
    for ilosc, liczba in rozklad_ilosci.items():

        # Obliczamy procent transakcji dla danej liczby sztuk.
        # Dzielimy liczbę takich transakcji przez liczbę wszystkich transakcji
        # i mnożymy przez 100, żeby otrzymać procent.
        procent = (liczba / liczba_transakcji) * 100

        # Wyświetlamy liczbę sztuk, liczbę transakcji oraz procentowy udział.
        # `:.1f` oznacza pokazanie procentu z jednym miejscem po przecinku.
        print(f"{int(ilosc)} sztuk: {int(liczba)} transakcji ({procent:.1f}%)")


    # Wypisujemy nagłówek sekcji dotyczącej wartości transakcji.
    print("\n=== ANALIZA WARTOŚCI TRANSKACJI ===")


    # Zamieniamy kolumnę `przychod` na tablicę NumPy.
    # Dzięki temu możemy używać funkcji NumPy takich jak `np.min`,
    # `np.max`, `np.mean` i `np.median`.
    wartosci = df["przychod"].to_numpy()


    # `np.min(wartosci)` znajduje najmniejszą wartość transakcji.
    # Czyli pokazuje, jaka była najmniej wartościowa transakcja.
    print(f"Minimalna wartość: {np.min(wartosci):.2f} zł")

    # `np.max(wartosci)` znajduje największą wartość transakcji.
    # Czyli pokazuje, jaka była najbardziej wartościowa transakcja.
    print(f"Maksymalna wartość: {np.max(wartosci):.2f} zł")

    # `np.mean(wartosci)` oblicza średnią wartość transakcji.
    # To suma wszystkich wartości podzielona przez liczbę transakcji.
    print(f"Średnia wartość: {np.mean(wartosci):.2f} zł")

    # `np.median(wartosci)` oblicza medianę wartości transakcji.
    # Mediana to wartość środkowa po posortowaniu danych.
    # Jest przydatna, bo nie jest tak mocno zaburzana przez pojedyncze bardzo duże wartości.
    print(f"Mediana wartości: {np.median(wartosci):.2f} zł")


    # Wypisujemy nagłówek sekcji z dziesięcioma największymi transakcjami.
    print("\n=== TOP 10 NAJBARDZIEJ WARTOŚCIOWYCH TRANSAKCJI ===")


    # Sortujemy całą tabelę według kolumny `przychod`.
    # `ascending=False` oznacza sortowanie od największego przychodu do najmniejszego.
    # `.head(10)` wybiera pierwsze 10 wierszy po sortowaniu.
    # W efekcie otrzymujemy 10 najbardziej wartościowych transakcji.
    top10 = df.sort_values("przychod", ascending=False).head(10)


    # Resetujemy indeks tabeli `top10`.
    # Po sortowaniu indeksy mogą pochodzić z oryginalnej tabeli,
    # na przykład 57, 12, 88.
    # `reset_index(drop=True)` ustawia nowe indeksy od 0 do 9
    # i usuwa stary indeks.
    top10 = top10.reset_index(drop=True)


    # Pętla przechodzi przez wszystkie wiersze tabeli `top10`.
    # `range(len(top10))` tworzy liczby od 0 do liczby wierszy minus 1.
    # Dzięki temu możemy odwoływać się do kolejnych rekordów po numerze indeksu.
    for i in range(len(top10)):

        # Pobieramy identyfikator transakcji z aktualnego wiersza.
        # `loc[i, "transakcja_id"]` oznacza:
        # weź wiersz o indeksie `i` i kolumnę `transakcja_id`.
        # `int(...)` zamienia wartość na liczbę całkowitą.
        tid = int(top10.loc[i, "transakcja_id"])

        # Pobieramy przychód z aktualnej transakcji.
        # `float(...)` zamienia wartość na liczbę zmiennoprzecinkową.
        przych = float(top10.loc[i, "przychod"])

        # Pobieramy nazwę produktu z aktualnej transakcji.
        # `str(...)` zamienia wartość na tekst.
        prod = str(top10.loc[i, "produkt"])

        # Pobieramy liczbę sprzedanych sztuk z aktualnej transakcji.
        # `int(...)` zamienia ją na liczbę całkowitą.
        il = int(top10.loc[i, "ilość"])

        # Pobieramy cenę jednostkową produktu z aktualnej transakcji.
        # `float(...)` pozwala zachować wartości z miejscami po przecinku.
        cena = float(top10.loc[i, "cena"])


        # Wyświetlamy jedną transakcję z listy TOP 10.
        # `{i+1:2d}` oznacza numer pozycji, zaczynając od 1,
        # wyrównany do szerokości 2 znaków.
        # `{tid:4d}` oznacza ID transakcji wyrównane do 4 znaków.
        # `{przych:7.2f}` oznacza przychód wyrównany do 7 znaków
        # i pokazany z dwoma miejscami po przecinku.
        # Dzięki temu wynik w konsoli wygląda równo i czytelnie.
        print(
            f"{i+1:2d}. ID:{tid:4d} | {przych:7.2f} zł |"
            f"Produkt {prod} | {il} szt. x {cena} zł"
        )


    # Wypisujemy nagłówek sekcji dotyczącej częstotliwości sprzedaży.
    print("\n=== CZĘSTOTLIWOŚĆ SPRZEDAŻY ===")


    # Pobieramy najmniejszy identyfikator transakcji.
    # `.min()` znajduje minimalną wartość w kolumnie `transakcja_id`.
    # `int(...)` zamienia wynik na liczbę całkowitą.
    pierwsza = int(df["transakcja_id"].min())

    # Pobieramy największy identyfikator transakcji.
    # `.max()` znajduje maksymalną wartość w kolumnie `transakcja_id`.
    ostatnia = int(df["transakcja_id"].max())


    # Wyświetlamy zakres ID transakcji,
    # czyli od najmniejszego do największego identyfikatora.
    print(f"Zakres transakcji: ID {pierwsza} - {ostatnia}")


    # `.nunique()` liczy liczbę unikalnych wartości w kolumnie `produkt`.
    # Czyli sprawdza, ile różnych produktów występuje w danych.
    liczba_produktow = df["produkt"].nunique()


    # Obliczamy średnią liczbę transakcji przypadającą na jeden produkt.
    # Dzielimy liczbę wszystkich transakcji przez liczbę różnych produktów.
    # `:.1f` oznacza, że wynik zostanie pokazany z jednym miejscem po przecinku.
    print(f"Średnia liczba transakcji na produkt: {liczba_transakcji / liczba_produktow:.1f}")


    # Wypisujemy nagłówek sekcji dotyczącej korelacji.
    print("\n=== ANALIZA KORELACJI ===")


    # Pętla przechodzi przez unikalne produkty występujące w danych.
    # `df["produkt"].unique()` zwraca listę różnych produktów.
    # `sorted(...)` sortuje je alfabetycznie,
    # żeby wyniki były wypisywane w stałej, czytelnej kolejności.
    for produkt in sorted(df["produkt"].unique()):

        # Tworzymy mniejszą tabelę `d`,
        # która zawiera tylko transakcje dla jednego konkretnego produktu.
        # Na przykład jeśli `produkt` to `"A"`,
        # to w `d` będą tylko wiersze dotyczące produktu A.
        d = df[df["produkt"] == produkt]


        # Sprawdzamy, czy dla danego produktu mamy więcej niż jedną transakcję.
        # Korelacji nie ma sensu liczyć dla jednej wartości,
        # bo potrzebujemy co najmniej dwóch obserwacji.
        if len(d) <= 1:

            # `continue` pomija resztę kodu w tej iteracji pętli
            # i przechodzi od razu do następnego produktu.
            continue


        # Zamieniamy kolumnę `ilość` na tablicę NumPy.
        # Będziemy jej używać do sprawdzenia zakresu ilości
        # oraz do policzenia korelacji.
        ilosci = d["ilość"].to_numpy()

        # Zamieniamy kolumnę `przychod` na tablicę NumPy.
        # Będziemy sprawdzać zależność między ilością sprzedanych sztuk
        # a przychodem dla danego produktu.
        przychody = d["przychod"].to_numpy()


        # Sprawdzamy, czy wszystkie wartości ilości są takie same.
        # Jeśli największa ilość jest równa najmniejszej ilości,
        # oznacza to, że nie ma żadnej zmienności.
        # W takiej sytuacji korelacja nie ma sensu,
        # ponieważ jedna ze zmiennych jest stała.
        if np.max(ilosci) == np.min(ilosci):

            # Pomijamy ten produkt i przechodzimy do kolejnego.
            continue


        # Wyświetlamy zakres ilości oraz zakres przychodów dla danego produktu.
        # `np.min(ilosci)` pokazuje najmniejszą sprzedaną ilość,
        # a `np.max(ilosci)` największą sprzedaną ilość.
        # `np.min(przychody)` pokazuje najmniejszy przychód,
        # a `np.max(przychody)` największy przychód dla tego produktu.
        print(
            f"Produkt {produkt}: ilość {int(np.min(ilosci))} - {int(np.max(ilosci))} szt.,"
            f"przychod {np.min(przychody):.2f} - {np.max(przychody):.2f} zł"
        )


        # `np.corrcoef(ilosci, przychody)` liczy macierz korelacji
        # między liczbą sztuk a przychodem.
        # Wynik to tabela 2x2, dlatego `[0, 1]` pobiera konkretną wartość korelacji
        # między pierwszą zmienną, czyli `ilosci`,
        # a drugą zmienną, czyli `przychody`.
        # `float(...)` zamienia wynik na zwykłą liczbę typu float.
        r = float(np.corrcoef(ilosci, przychody)[0, 1])

        # Wyświetlamy współczynnik korelacji `r`.
        # Korelacja pokazuje, jak mocno dwie wartości są ze sobą powiązane.
        # Wynik bliski 1 oznacza silną dodatnią zależność,
        # wynik bliski -1 oznacza silną ujemną zależność,
        # a wynik bliski 0 oznacza słabą zależność liniową.
        print(f" Korelacja (ilość vs przychod): r={r:.3f})")


# Ten warunek sprawdza, czy plik został uruchomiony bezpośrednio,
# a nie zaimportowany jako moduł w innym pliku.
# `__name__` to specjalna zmienna Pythona.
# Jeśli plik jest uruchamiany bezpośrednio,
# Python ustawia `__name__` na `"__main__"`.
if __name__ == "__main__":

    # Uruchamiamy funkcję z analizą sprzedaży.
    # Dzięki temu cały kod analizy wykona się dopiero tutaj,
    # a nie w momencie samego definiowania funkcji.
    analiza_sprzedazy_pandas_numpy()