# Importuje bibliotekę pandas i nadaje jej standardowy skrót „pd”.
# Pandas służy do wczytywania, przetwarzania i analizowania danych tabelarycznych.
import pandas as pd

# Importuje bibliotekę NumPy i nadaje jej standardowy skrót „np”.
# NumPy jest używane do obliczeń numerycznych oraz operacji na tablicach.
import numpy as np

# Importuje moduł pyplot z biblioteki Matplotlib i nadaje mu skrót „plt”.
# Moduł ten służy do tworzenia wykresów.
import matplotlib.pyplot as plt

# Importuje funkcję pearsonr z biblioteki SciPy.
# Funkcja służy do obliczania współczynnika korelacji Pearsona i jego p-value.
# W obecnej wersji programu funkcja nie jest bezpośrednio używana.
from scipy.stats import pearsonr

# Importuje klasę LinearRegression z biblioteki scikit-learn.
# Klasa ta służy do tworzenia modeli regresji liniowej.
from sklearn.linear_model import LinearRegression

# Importuje funkcję służącą do dzielenia danych
# na część treningową i część testową.
from sklearn.model_selection import train_test_split

# Importuje funkcję obliczającą współczynnik determinacji R².
from sklearn.metrics import r2_score

# Importuje funkcję obliczającą średni błąd kwadratowy MSE.
from sklearn.metrics import mean_squared_error

# Importuje funkcję obliczającą średni błąd bezwzględny MAE.
from sklearn.metrics import mean_absolute_error


# Ustawia maksymalną liczbę kolumn wyświetlanych przez bibliotekę pandas na 150.
# Dzięki temu szerokie tabele nie będą zbyt szybko skracane.
pd.set_option("display.max_columns", 150)

# Ustawia sposób wyświetlania liczb zmiennoprzecinkowych.
# Każda liczba będzie pokazywana z dokładnością do trzech miejsc po przecinku.
pd.set_option("display.float_format", lambda x: f"{x:.3f}")


# Wyświetla nagłówek informujący o rozpoczęciu analizy cen nieruchomości.
print("=== Start analizy: regresja cen nieruchomości ===")


# Wyświetla informację o rozpoczęciu wczytywania danych.
print("Wczytywanie danych")


# Zapisuje adres podstawowego źródła danych w zmiennej „url_openintro”.
# Pod tym adresem znajduje się plik CSV z danymi o nieruchomościach w Ames.
url_openintro = "https://www.openintro.org/data/csv/ames.csv"


# Zapisuje adres zapasowego źródła danych.
# Zapasowy adres zostanie użyty, jeśli pobranie danych z OpenIntro się nie powiedzie.
url_zapasowy = (
    "https://vincentarelbundock.github.io/"
    "Rdatasets/csv/openintro/ames.csv"
)


# Rozpoczyna blok obsługi wyjątków.
# Program najpierw spróbuje pobrać dane z podstawowego źródła.
try:

    # Wczytuje dane z pliku CSV znajdującego się pod podstawowym adresem.
    df = pd.read_csv(

        # Przekazuje adres pliku CSV.
        url_openintro,

        # Przekazuje dodatkowe ustawienia żądania internetowego.
        storage_options={

            # Ustawia nagłówek User-Agent imitujący standardową przeglądarkę.
            # Może to zapobiec zablokowaniu żądania przez serwer.
            "User-Agent": "Mozilla/5.0",

            # Informuje serwer, że program akceptuje pliki CSV
            # oraz inne typy odpowiedzi.
            "Accept": "text/csv,*/*"
        }
    )

    # Wyświetla komunikat, jeśli pobieranie z OpenIntro zakończyło się sukcesem.
    print("Dane pobrane z OpenIntro")

# Przechwytuje dowolny wyjątek powstały podczas pobierania danych.
# Szczegóły wyjątku zostają zapisane w zmiennej „e”.
except Exception as e:

    # Informuje, że pobieranie danych z podstawowego źródła się nie powiodło.
    print("Nie udało się pobrać danych z OpenIntro")

    # Wyświetla nazwę klasy wyjątku, np. HTTPError lub URLError.
    print("Błąd:", type(e).__name__)

    # Informuje o przejściu do zapasowego źródła danych.
    print("Używam źródła zapasowego")

    # Wczytuje dane z zapasowego adresu internetowego.
    df = pd.read_csv(url_zapasowy)


# Informuje, że dane zostały wczytane.
# Komunikat zostanie wyświetlony niezależnie od tego, które źródło zostało użyte.
print("Dane zostały wczytane")


# Informuje, że zostanie pokazanych pierwszych pięć wierszy.
print("Pierwsze 5 wierszy danych:")

# Wyświetla pierwszych pięć wierszy DataFrame.
print(df.head())


# Wyświetla nagłówek sekcji zawierającej podstawowe informacje o zbiorze.
print("=== Podstawowe informacje o zbiorze ===")

# Wyświetla wymiary zbioru danych.
# Właściwość shape zwraca liczbę wierszy i liczbę kolumn.
print("Liczba wierszy i kolumn", df.shape)

# Informuje o wyświetleniu typów danych.
print("Informacje o typach danych")

# Wyświetla informacje o DataFrame.
# Są to m.in. nazwy kolumn, typy danych, liczba niepustych wartości
# oraz przybliżone zużycie pamięci.
df.info()


# Informuje o wyświetleniu listy wszystkich dostępnych kolumn.
print("Lista dostępnych kolumn:")

# Zamienia obiekt Index zawierający nazwy kolumn na zwykłą listę
# i wyświetla ją na ekranie.
print(df.columns.tolist())


# Wyświetla nagłówek sekcji dotyczącej wybierania potrzebnych kolumn.
print("=== Wybór potrzebnych kolumn ===")


# Definiuje funkcję pomocniczą szukającą pierwszej istniejącej nazwy kolumny.
# Funkcja jest potrzebna, ponieważ różne wersje zbioru Ames
# mogą używać różnych nazw tych samych zmiennych.
def wybierz_pierwsza_istniejaca(lista_kandydatow, kolumny):

    # Rozpoczyna pętlę po wszystkich możliwych nazwach danej kolumny.
    for kandydat in lista_kandydatow:

        # Sprawdza, czy aktualnie analizowana nazwa znajduje się w zbiorze danych.
        if kandydat in kolumny:

            # Zwraca pierwszą znalezioną nazwę kolumny.
            # Instrukcja return natychmiast kończy działanie funkcji.
            return kandydat

    # Zwraca None, jeśli żadna z podanych nazw nie została znaleziona.
    return None


# Tworzy słownik zawierający ujednolicone nazwy zmiennych
# oraz możliwe nazwy tych zmiennych w oryginalnym zbiorze.
kandydaci = {

    # Określa możliwe nazwy kolumny zawierającej cenę nieruchomości.
    "cena": ["price", "SalePrice"],

    # Określa możliwe nazwy kolumny zawierającej metraż nieruchomości.
    "metraz": ["area", "Gr.Liv.Area", "GrLivArea"],

    # Określa możliwe nazwy kolumny zawierającej liczbę sypialni.
    "liczba_sypialni": [
        "Bedroom.AbvGr",
        "Bedroom.AbvGrd",
        "Bedrooms.Above.Grade"
    ],

    # Określa możliwe nazwy kolumny zawierającej liczbę pokoi.
    "liczba_pokoi": [
        "TotRms.AbvGrd",
        "TotRmd.AbvGr",
        "Total.Rooms.Above.Grade"
    ],

    # Określa możliwe nazwy kolumny zawierającej rok budowy.
    "rok_budowy": ["Year.Built", "YearBuilt"],

    # Określa możliwe nazwy kolumny zawierającej ogólną jakość nieruchomości.
    "jakosc_ogolna": [
        "Overall.Qual",
        "OverallQual",
        "Overall.Quality"
    ]
}


# Tworzy słownik zawierający ujednolicone nazwy zmiennych
# oraz rzeczywiste nazwy kolumn znalezione w DataFrame.
wybrane = {

    # Dla każdej ujednoliconej nazwy wywołuje funkcję,
    # która szuka pierwszej istniejącej nazwy kolumny.
    nowa_nazwa: wybierz_pierwsza_istniejaca(
        stare_nazwy,
        df.columns
    )

    # Przechodzi po parach: ujednolicona nazwa i lista możliwych nazw.
    for nowa_nazwa, stare_nazwy in kandydaci.items()
}


# Informuje o wyświetleniu znalezionych nazw kolumn.
print("Wybrane kolumny:")

# Wyświetla słownik z ujednoliconymi nazwami
# i odpowiadającymi im nazwami źródłowymi.
print(wybrane)


# Tworzy listę zmiennych, dla których nie znaleziono odpowiedniej kolumny.
brakujce = [

    # Dodaje ujednoliconą nazwę do listy.
    nowa_nazwa

    # Przechodzi przez wszystkie elementy słownika „wybrane”.
    for nowa_nazwa, stara_nazwa in wybrane.items()

    # Dodaje nazwę tylko wtedy, gdy wartością jest None.
    if stara_nazwa is None
]


# Sprawdza, czy lista brakujących zmiennych zawiera jakiekolwiek elementy.
if brakujce:

    # Wyświetla nazwy zmiennych, dla których nie znaleziono kolumn.
    print("Brakuje kolumn:", brakujce)

    # Sugeruje sprawdzenie dostępnych nazw kolumn.
    print("Sprawdź dostępne kolumny w df.columns.tolist()")

# Wykonuje ten fragment, jeśli wszystkie kolumny zostały znalezione.
else:

    # Informuje, że znaleziono wszystkie wymagane kolumny.
    print("Wszystkie potrzebne kolumny znalezione")


# Informuje o rozpoczęciu tworzenia roboczego zbioru danych.
print("Tworzenie roboczego zbioru danych z wybranych kolumn")


# Pobiera wszystkie wartości ze słownika „wybrane”
# i zamienia je na listę nazw kolumn źródłowych.
kolumny_zrodlowe = list(wybrane.values())


# Tworzy słownik mapujący stare nazwy kolumn na nowe, ujednolicone nazwy.
mapowanie = {

    # Kluczem jest oryginalna nazwa kolumny,
    # a wartością jest nowa polska nazwa.
    stara_nazwa: nowa_nazwa

    # Przechodzi przez wszystkie elementy słownika „wybrane”.
    for nowa_nazwa, stara_nazwa in wybrane.items()
}


# Wybiera z oryginalnego DataFrame tylko potrzebne kolumny.
# Następnie zmienia ich nazwy i tworzy niezależną kopię danych.
dane = (
    df[kolumny_zrodlowe]
    .rename(columns=mapowanie)
    .copy()
)


# Informuje o wyświetleniu pierwszych pięciu wierszy roboczego zbioru.
print("Pierwsze 5 wierszy roboczego zbioru danych:")

# Wyświetla pierwszych pięć wierszy DataFrame „dane”.
print(dane.head())


# Informuje o sprawdzaniu liczby brakujących wartości.
print("Liczba braków danych w wybranych kolumnach:")

# Oblicza i wyświetla liczbę braków danych w każdej wybranej kolumnie.
print(dane.isna().sum())


# Informuje o wyświetleniu podstawowych statystyk opisowych.
print("Podstawowe statystyki opisowe:")

# Wyświetla podstawowe statystyki dla wszystkich kolumn liczbowych.
# Są to m.in. liczebność, średnia, odchylenie standardowe,
# minimum, kwartyle i maksimum.
print(dane.describe())


# Informuje o obliczaniu statystyk ceny i metrażu.
print("Statystyki opisowe dla ceny i metrażu")

# Wybiera kolumny „cena” oraz „metraz”
# i oblicza dla nich wskazane statystyki.
print(
    dane[["cena", "metraz"]].agg(
        [
            # Liczba niebrakujących wartości.
            "count",

            # Średnia arytmetyczna.
            "mean",

            # Odchylenie standardowe.
            "std",

            # Mediana.
            "median",

            # Wartość minimalna.
            "min",

            # Wartość maksymalna.
            "max"
        ]
    )
)


# Informuje o rozpoczęciu tworzenia histogramu cen.
print("Tworzenie histogramu cen nieruchomości")


# Tworzy histogram cen nieruchomości.
# Parametr bins=30 dzieli zakres cen na 30 przedziałów.
plt.hist(dane["cena"], bins=30)


# Ustawia podpis poziomej osi X.
plt.xlabel("Cena")

# Ustawia podpis pionowej osi Y.
plt.ylabel("Liczba nieruchomości")

# Ustawia tytuł histogramu.
plt.title("Rozkład cen nieruchomości")


# Wyświetla utworzony histogram.
plt.show()


# Wyświetla pusty wiersz i informuje o tworzeniu histogramu metrażu.
# Znak \n oznacza przejście do nowej linii.
print("\nTworzenie histogramu metrażu")


# Tworzy histogram metrażu nieruchomości.
# Zakres wartości zostaje podzielony na 30 przedziałów.
plt.hist(dane["metraz"], bins=30)


# Ustawia podpis poziomej osi X.
plt.xlabel("Metraż")

# Ustawia podpis pionowej osi Y.
plt.ylabel("Liczba nieruchomości")

# Ustawia tytuł histogramu metrażu.
plt.title("Rozkład metrażu")


# Wyświetla utworzony histogram.
plt.show()


# Informuje o rozpoczęciu tworzenia wykresu punktowego.
print("Tworzenie wykresu punktowego: cena a metraż z trzecią cechą")


# Tworzy wykres punktowy przedstawiający zależność ceny od metrażu.
plt.scatter(

    # Umieszcza metraż na poziomej osi X.
    dane["metraz"],

    # Umieszcza cenę na pionowej osi Y.
    dane["cena"],

    # Używa liczby pokoi do określenia koloru każdego punktu.
    c=dane["liczba_pokoi"],

    # Ustawia mapę kolorów „viridis”.
    cmap="viridis",

    # Ustawia częściową przezroczystość punktów.
    alpha=0.7
)


# Ustawia podpis poziomej osi X.
plt.xlabel("Metraż")

# Ustawia podpis pionowej osi Y.
plt.ylabel("Cena")

# Ustawia tytuł wykresu punktowego.
plt.title("Zależność ceny od metrażu z uwzględnieniem liczby pokoi")


# Dodaje skalę kolorów wyjaśniającą,
# jaki kolor odpowiada określonej liczbie pokoi.
plt.colorbar(label="Liczba pokoi")


# Wyświetla utworzony wykres punktowy.
plt.show()


# Wyświetla nagłówek sekcji dotyczącej analizy korelacji.
print("=== Analiza korelacji ===")


# Informuje o wyświetleniu macierzy korelacji.
print("Macierz korelacji:")


# Oblicza macierz korelacji dla wszystkich kolumn liczbowych.
# Parametr numeric_only=True powoduje pominięcie kolumn nieliczbowych.
# Metoda corr() domyślnie oblicza współczynnik korelacji Pearsona.
macierz_korelacji = dane.corr(numeric_only=True)

# Wyświetla obliczoną macierz korelacji.
print(macierz_korelacji)


# Informuje o wyświetleniu korelacji poszczególnych zmiennych z ceną.
print("Korelacje zmiennych z ceną:")


# Wybiera z macierzy korelacji kolumnę dotyczącą ceny.
# Następnie sortuje wyniki malejąco.
print(
    macierz_korelacji["cena"].sort_values(
        ascending=False
    )
)


# Wyświetla nagłówek sekcji prostego modelu regresji liniowej.
print("=== Prosty model regresji liniowej: cena ~ metraż")


# Informuje o przygotowywaniu danych wejściowych do modelu.
print("Przygotowanie zmiennej X i y")


# Tworzy zmienną objaśniającą X.
# Zawiera ona metraż nieruchomości.
# Podwójne nawiasy zachowują dwuwymiarową strukturę DataFrame.
X = dane[["metraz"]]


# Tworzy zmienną objaśnianą y.
# Zawiera ona ceny nieruchomości.
# W tym przypadku y również ma postać dwuwymiarowego DataFrame.
y = dane[["cena"]]


# Informuje o trenowaniu prostego modelu na całym zbiorze.
print("Trenowanie prostego modelu regresji liniowej na całym zbiorze")


# Tworzy pusty model regresji liniowej.
model_prosty = LinearRegression()


# Trenuje model na podstawie metrażu i ceny.
# Model szuka najlepiej dopasowanej prostej opisującej zależność ceny od metrażu.
model_prosty.fit(X, y)


# Wyświetla współczynnik kierunkowy modelu.
# Ponieważ y jest DataFrame, wynik ma postać tablicy.
print("Współczynnik:", model_prosty.coef_[0])


# Wyświetla wyraz wolny modelu.
# Jest to przewidywana cena dla metrażu równego zero.
print("Wyraz wolny:", model_prosty.intercept_)


# Informuje o przygotowywaniu linii regresji do wykresu.
print("Tworzenie linii regresji")


# Tworzy 100 równomiernie rozmieszczonych wartości metrażu.
# Zakres rozpoczyna się od najmniejszego metrażu w zbiorze
# i kończy na największym metrażu.
x_range = np.linspace(
    dane["metraz"].min(),
    dane["metraz"].max(),
    100
)


# Tworzy DataFrame z wygenerowanymi wartościami metrażu.
# Nazwa kolumny musi być taka sama jak podczas trenowania modelu.
x_df = pd.DataFrame({
    "metraz": x_range
})


# Oblicza przewidywane ceny dla każdej wartości metrażu z x_range.
y_pred_line = model_prosty.predict(x_df)


# Informuje o rozpoczęciu tworzenia wykresu regresji.
print("Tworzenie wykresu regresji liniowej")


# Tworzy wykres punktowy rzeczywistych wartości metrażu i ceny.
plt.scatter(
    dane["metraz"],
    dane["cena"]
)


# Rysuje linię regresji.
plt.plot(

    # Przekazuje wartości metrażu na osi X.
    x_range,

    # Przekazuje przewidywane przez model ceny na osi Y.
    y_pred_line,

    # Ustawia czerwony kolor linii regresji.
    color="red",

    # Ustawia grubość linii na 3.
    linewidth=3
)


# Ustawia podpis poziomej osi X.
plt.xlabel("Metraż")

# Ustawia podpis pionowej osi Y.
plt.ylabel("Cena")

# Ustawia tytuł wykresu.
plt.title("Regresja liniowa: cena ~ metraż")

# Wyświetla wykres punktowy wraz z linią regresji.
plt.show()


# Wyświetla nagłówek sekcji oceny prostego modelu.
print("=== Ocena prostego modelu na zbiorze testowym ===")


# Ponownie tworzy zmienną X zawierającą metraż.
X = dane[["metraz"]]

# Ponownie tworzy zmienną y zawierającą cenę.
y = dane[["cena"]]


# Informuje o rozpoczęciu dzielenia danych.
print("Dzielenie danych na zbiór treningowy i testowy")


# Dzieli dane na zbiór treningowy i testowy.
X_train, X_test, y_train, y_test = train_test_split(

    # Przekazuje zmienną objaśniającą.
    X,

    # Przekazuje zmienną objaśnianą.
    y,

    # Ustala, że 20% obserwacji trafi do zbioru testowego.
    test_size=0.2,

    # Ustala ziarno losowości.
    # Dzięki temu podział będzie taki sam przy każdym uruchomieniu.
    random_state=42
)


# Wyświetla liczbę obserwacji użytych do trenowania modelu.
print("Liczba obserwacji treningowych:", len(X_train))

# Wyświetla liczbę obserwacji użytych do testowania modelu.
print("Liczba obserwacji testowych:", len(X_test))


# Informuje o trenowaniu prostego modelu na zbiorze treningowym.
print("Trenowanie prostego modelu na zbiorze treningowym")


# Tworzy nowy model regresji liniowej.
# Zmienna „model_prosty” zastępuje poprzedni model trenowany na całym zbiorze.
model_prosty = LinearRegression()

# Trenuje model wyłącznie na danych treningowych.
model_prosty.fit(X_train, y_train)


# Informuje o przewidywaniu cen dla zbioru testowego.
print("Przewidywanie cen dla zbioru testowego")


# Oblicza przewidywane ceny dla obserwacji ze zbioru testowego.
pred_prosty = model_prosty.predict(X_test)


# Informuje o wyświetleniu wyników prostego modelu.
print("Wyniki prostego modelu")


# Oblicza współczynnik determinacji R².
# R² informuje, jaka część zmienności cen jest wyjaśniana przez model.
print("R2:", r2_score(y_test, pred_prosty))


# Oblicza średni błąd bezwzględny MAE.
# Informuje on, o ile przeciętnie przewidywania różnią się
# od rzeczywistych cen, bez uwzględniania znaku błędu.
print("MAE:", mean_absolute_error(y_test, pred_prosty))


# Oblicza średni błąd kwadratowy MSE.
# Większe błędy mają większy wpływ na wynik,
# ponieważ różnice są podnoszone do kwadratu.
print("MSE:", mean_squared_error(y_test, pred_prosty))


# Wyświetla nagłówek sekcji dotyczącej modelu wielorakiego.
print("=== Model wieloraki ===")


# Tworzy listę zmiennych objaśniających używanych w modelu wielorakim.
cechy = [

    # Metraż nieruchomości.
    "metraz",

    # Liczba sypialni.
    "liczba_sypialni",

    # Łączna liczba pokoi.
    "liczba_pokoi",

    # Rok budowy nieruchomości.
    "rok_budowy",

    # Ogólna ocena jakości nieruchomości.
    "jakosc_ogolna"
]


# Wyświetla listę cech używanych w modelu wielorakim.
print("Cechy użyte w modelu wielorakim:", cechy)


# Tworzy zmienną X zawierającą wszystkie cechy objaśniające.
X = dane[cechy]


# Tworzy zmienną y zawierającą ceny nieruchomości.
y = dane[["cena"]]


# Informuje o dzieleniu danych dla modelu wielorakiego.
print(
    "Dzielenie danych na zbiór treningowy "
    "i testowy dla modelu wielorakiego"
)


# Dzieli dane modelu wielorakiego na zbiór treningowy i testowy.
X_train, X_test, y_train, y_test = train_test_split(

    # Przekazuje zbiór cech objaśniających.
    X,

    # Przekazuje zmienną objaśnianą.
    y,

    # Przeznacza 20% obserwacji na zbiór testowy.
    test_size=0.2,

    # Zapewnia powtarzalność podziału danych.
    random_state=42
)


# Wyświetla liczbę obserwacji w zbiorze treningowym.
print("Liczba obserwacji treningowych:", len(X_train))

# Wyświetla liczbę obserwacji w zbiorze testowym.
print("Liczba obserwacji testowych:", len(X_test))


# Informuje o rozpoczęciu trenowania modelu wielorakiego.
print("Trenowanie modelu wielorakiego")


# Tworzy model wielorakiej regresji liniowej.
model_wieloraki = LinearRegression()

# Trenuje model na zbiorze treningowym.
model_wieloraki.fit(X_train, y_train)


# Informuje o przewidywaniu cen dla zbioru testowego.
print("Przewidywanie cen dla zbioru testowego")

# Oblicza przewidywane ceny na podstawie wszystkich cech ze zbioru testowego.
pred_wieloraki = model_wieloraki.predict(X_test)


# Informuje o wyświetleniu współczynników modelu.
print("Współczynniki modelu wielorakiego:")


# Tworzy tabelę zawierającą nazwy zmiennych
# oraz odpowiadające im współczynniki regresji.
wspolczynniki = pd.DataFrame({

    # Tworzy kolumnę zawierającą nazwy cech.
    "zmienna": cechy,

    # Pobiera współczynniki modelu.
    # Metoda ravel() zamienia tablicę wielowymiarową na tablicę jednowymiarową.
    "wspolczynniki": model_wieloraki.coef_.ravel()

# Sortuje tabelę od największego do najmniejszego współczynnika.
}).sort_values(
    "wspolczynniki",
    ascending=False
)


# Wyświetla tabelę współczynników.
print(wspolczynniki)


# Informuje o rozpoczęciu oceny modelu wielorakiego.
print("Ocena modelu wielorakiego")


# Wyświetla wyraz wolny modelu wielorakiego.
print("Wyraz wolny:", model_wieloraki.intercept_)

# Oblicza i wyświetla współczynnik determinacji R².
print("R2:", r2_score(y_test, pred_wieloraki))

# Oblicza i wyświetla średni błąd bezwzględny MAE.
print("MAE:", mean_absolute_error(y_test, pred_wieloraki))

# Oblicza i wyświetla średni błąd kwadratowy MSE.
print("MSE:", mean_squared_error(y_test, pred_wieloraki))


# Informuje o porównywaniu modelu prostego i wielorakiego.
print("Porównanie modelu prostego i wielorakiego")


# Tworzy tabelę porównującą wyniki obu modeli.
porownanie_modeli = pd.DataFrame({

    # Tworzy kolumnę zawierającą nazwy modeli.
    "model": [
        "Model prosty: metraż",
        "Model wieloraki"
    ],

    # Tworzy kolumnę zawierającą wartości R² dla obu modeli.
    "R2": [

        # Oblicza R² dla modelu prostego.
        # Z aktualnego X_test wybiera tylko kolumnę „metraz”,
        # ponieważ model prosty został wytrenowany na jednej zmiennej.
        r2_score(
            y_test,
            model_prosty.predict(X_test[["metraz"]])
        ),

        # Oblicza R² dla modelu wielorakiego.
        r2_score(
            y_test,
            pred_wieloraki
        )
    ],

    # Tworzy kolumnę zawierającą wartości MAE dla obu modeli.
    "MAE": [

        # Oblicza MAE dla modelu prostego.
        mean_absolute_error(
            y_test,
            model_prosty.predict(X_test[["metraz"]])
        ),

        # Oblicza MAE dla modelu wielorakiego.
        mean_absolute_error(
            y_test,
            pred_wieloraki
        )
    ]
})


# Wyświetla tabelę porównującą oba modele.
print(porownanie_modeli)


# Wyświetla nagłówek sekcji dotyczącej prognozy dla nowej nieruchomości.
print("=== Predykcja dla nowej nieruchomości ===")


# Tworzy DataFrame zawierający parametry jednej nowej nieruchomości.
nowa_nieruchomosc = pd.DataFrame({

    # Ustawia metraż nowej nieruchomości na 1800.
    "metraz": [1800],

    # Ustawia liczbę sypialni na 3.
    "liczba_sypialni": [3],

    # Ustawia liczbę pokoi na 8.
    "liczba_pokoi": [8],

    # Ustawia rok budowy na 2009.
    "rok_budowy": [2009],

    # Ustawia ogólną jakość nieruchomości na poziomie 7.
    "jakosc_ogolna": [7]
})


# Informuje o wyświetleniu parametrów nowej nieruchomości.
print("Dane nowej nieruchomości:")

# Wyświetla utworzony DataFrame.
print(nowa_nieruchomosc)


# Używa wytrenowanego modelu wielorakiego
# do przewidzenia ceny nowej nieruchomości.
przewidywana_cena = model_wieloraki.predict(
    nowa_nieruchomosc
)


# Wyświetla pierwszą przewidywaną wartość.
# Wynik jest tablicą, ponieważ model otrzymał dane w postaci DataFrame.
print("Przewidywana cena:", przewidywana_cena[0])


# Wyświetla nagłówek sekcji porównującej ceny rzeczywiste i przewidywane.
print("=== Porównanie cen rzeczywistych i przewidywanych ===")


# Ponownie wyświetla ten sam nagłówek.
# Ta linia jest powtórzona i nie wpływa na obliczenia.
print("=== Porównanie cen rzeczywistych i przewidywanych ===")


# Tworzy DataFrame zawierający ceny rzeczywiste
# i ceny przewidziane przez model wieloraki.
porownanie = pd.DataFrame({

    # Zamienia rzeczywiste ceny z tablicy dwuwymiarowej
    # na tablicę jednowymiarową.
    "cena_rzeczywista": np.ravel(y_test),

    # Zamienia przewidywane ceny z tablicy dwuwymiarowej
    # na tablicę jednowymiarową.
    "cena_przewidywana": np.ravel(pred_wieloraki)
})


# Oblicza błąd predykcji dla każdej nieruchomości.
# Błąd jest różnicą między ceną rzeczywistą a ceną przewidywaną.
porownanie["blad"] = (
    porownanie["cena_rzeczywista"]
    - porownanie["cena_przewidywana"]
)


# Informuje o wyświetleniu pierwszych dziesięciu wyników.
print("Pierwsze 10 wyników porównania:")

# Wyświetla pierwszych dziesięć wierszy tabeli porównawczej.
print(porownanie.head(10))


# Wyświetla pustą linię i informuje o tworzeniu wykresu porównawczego.
print("\nTworzenie wykresu: ceny rzeczywiste vs przewidywane...")


# Tworzy wykres punktowy.
# Na osi X umieszcza ceny rzeczywiste,
# a na osi Y ceny przewidywane przez model.
plt.scatter(
    porownanie["cena_rzeczywista"],
    porownanie["cena_przewidywana"]
)


# Ponownie rysuje dokładnie te same punkty.
# Ta instrukcja jest powtórzona i nie wnosi nowych informacji do wykresu.
plt.scatter(
    porownanie["cena_rzeczywista"],
    porownanie["cena_przewidywana"]
)


# Ustawia podpis poziomej osi X.
plt.xlabel("Cena rzeczywista")

# Ustawia podpis pionowej osi Y.
plt.ylabel("Cena przewidywana")

# Ustawia tytuł wykresu.
plt.title("Ceny rzeczywiste vs przewidywane")


# Wyświetla utworzony wykres punktowy.
plt.show()