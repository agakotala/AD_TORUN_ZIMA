# Importuje bibliotekę pandas i nadaje jej standardowy skrót „pd”.
# Pandas służy do wczytywania, przetwarzania i analizowania danych tabelarycznych.
import pandas as pd

# Importuje bibliotekę NumPy i nadaje jej standardowy skrót „np”.
# NumPy jest wykorzystywane do wykonywania obliczeń numerycznych.
import numpy as np

# Importuje moduł pyplot z biblioteki Matplotlib i nadaje mu skrót „plt”.
# Moduł pyplot służy do tworzenia oraz wyświetlania wykresów.
import matplotlib.pyplot as plt

# Importuje funkcję pearsonr z biblioteki SciPy.
# Funkcja służy do obliczania współczynnika korelacji Pearsona oraz p-value.
# W obecnej wersji programu funkcja nie jest bezpośrednio używana.
from scipy.stats import pearsonr

# Importuje klasę LinearRegression z biblioteki scikit-learn.
# Klasa ta pozwala tworzyć modele regresji liniowej.
from sklearn.linear_model import LinearRegression

# Importuje funkcję train_test_split.
# Funkcja służy do dzielenia danych na zbiór treningowy i testowy.
from sklearn.model_selection import train_test_split

# Importuje funkcję mean_squared_error.
# Funkcja oblicza średni błąd kwadratowy, czyli MSE.
from sklearn.metrics import mean_squared_error

# Importuje funkcję r2_score.
# Funkcja oblicza współczynnik determinacji R².
from sklearn.metrics import r2_score

# Importuje funkcję mean_absolute_error.
# Funkcja oblicza średni błąd bezwzględny, czyli MAE.
from sklearn.metrics import mean_absolute_error


# Ustawia maksymalną liczbę kolumn wyświetlanych przez bibliotekę pandas na 100.
pd.set_option("display.max_columns", 100)

# Ustawia sposób wyświetlania liczb zmiennoprzecinkowych.
# Każda liczba będzie wyświetlana z dokładnością do trzech miejsc po przecinku.
pd.set_option("display.float_format", lambda x: f"{x:.3f}")


# Wyświetla nagłówek informujący o rozpoczęciu analizy marketingowej.
print("=== Start analizy: marketing i regresja sprzedaży ===")


# Wyświetla komunikat informujący o rozpoczęciu wczytywania danych.
print("Wczytywanie danych")


# Zapisuje w zmiennej „url” adres pliku CSV zawierającego dane reklamowe.
url = "https://www.statlearning.com/s/Advertising.csv"


# Wczytuje dane z pliku CSV znajdującego się pod wskazanym adresem.
# Parametr index_col=0 powoduje użycie pierwszej kolumny jako indeksu DataFrame.
df = pd.read_csv(url, index_col=0)


# Wyświetla komunikat potwierdzający wczytanie danych.
print("Dane zostały wczytane")


# Informuje, że zostanie pokazanych pierwszych pięć wierszy danych.
print("Pierwsze 5 wierszy danych:")

# Wyświetla pierwszych pięć rekordów DataFrame.
print(df.head(5))


# Wyświetla nagłówek sekcji dotyczącej podstawowych informacji o zbiorze.
print("=== Podstawowe informacje o zbiorze ===")


# Wyświetla liczbę wierszy i kolumn.
# Właściwość shape zwraca parę: liczba wierszy oraz liczba kolumn.
print("Liczba wierszy i kolumn:", df.shape)


# Informuje o wyświetleniu informacji dotyczących typów danych.
print("Informajce o typach danych:")

# Wyświetla informacje o DataFrame.
# Są to nazwy kolumn, liczba niebrakujących wartości,
# typy danych oraz przybliżone zużycie pamięci.
df.info()


# Informuje o wyświetleniu podstawowych statystyk opisowych.
print("Podstawowe statystyki opisowe:")

# Wyświetla statystyki opisowe dla wszystkich kolumn liczbowych.
# Są to między innymi średnia, odchylenie standardowe,
# minimum, kwartyle i maksimum.
print(df.describe())


# Informuje o sprawdzaniu liczby brakujących wartości.
print("Liczba braków danych w kolumnach:")

# Sprawdza, które komórki zawierają braki danych.
# Następnie sumuje liczbę braków osobno dla każdej kolumny.
print(df.isna().sum())


# Wyświetla informację o rozpoczęciu tworzenia wizualizacji rozkładów.
print("Wizualizacja rozkładów")


# Wyświetla pustą linię i komunikat o tworzeniu histogramu budżetu TV.
# Znak \n oznacza przejście do nowego wiersza.
print("\nTworzenie histogramu budżetu TV")


# Tworzy histogram wartości z kolumny „TV”.
# Parametr bins=30 dzieli zakres wartości na 30 przedziałów.
plt.hist(df["TV"], bins=30)


# Ustawia podpis poziomej osi X.
plt.xlabel("Budżet TV")

# Ustawia podpis pionowej osi Y.
plt.ylabel("Liczba obserwacji")

# Ustawia tytuł histogramu.
plt.title("Rozkład budżetu TV")


# Wyświetla utworzony histogram.
plt.show()


# Wyświetla pustą linię i komunikat o tworzeniu histogramu budżetu radiowego.
print("\nTworzenie histogramu budżetu radio")


# Tworzy histogram wartości z kolumny „radio”.
# Parametr bins=30 dzieli wartości na 30 przedziałów.
plt.hist(df["radio"], bins=30)


# Ustawia podpis poziomej osi X.
plt.xlabel("Budżet radio")

# Ustawia podpis pionowej osi Y.
plt.ylabel("Liczba obserwacji")

# Ustawia tytuł histogramu.
plt.title("Rozkład budżetu radio")


# Wyświetla utworzony histogram.
plt.show()


# Wyświetla pustą linię i komunikat o tworzeniu histogramu sprzedaży.
print("\nTworzenie histogramu sprzedaży")


# Tworzy histogram wartości z kolumny „sales”.
# Zakres sprzedaży zostaje podzielony na 30 przedziałów.
plt.hist(df["sales"], bins=30)


# Ustawia podpis poziomej osi X.
plt.xlabel("Sprzedaż")

# Ustawia podpis pionowej osi Y.
plt.ylabel("Liczba obserwacji")

# Ustawia tytuł histogramu.
plt.title("Rozkład sprzedaży")


# Wyświetla utworzony histogram.
plt.show()


# Wyświetla nagłówek sekcji dotyczącej analizy korelacji.
print("=== Analiza korelacji ===")


# Informuje o wyświetleniu macierzy korelacji.
print("Macierz korelacji:")


# Oblicza i wyświetla macierz korelacji dla wszystkich kolumn liczbowych.
# Metoda corr() domyślnie wykorzystuje współczynnik korelacji Pearsona.
print(df.corr())


# Informuje o wyświetleniu korelacji poszczególnych zmiennych ze sprzedażą.
print("Korelacje zmiennych ze sprzedażą:")

# Oblicza macierz korelacji, wybiera kolumnę „sales”
# i sortuje wyniki od największej korelacji do najmniejszej.
print(df.corr()["sales"].sort_values(ascending=False))


# Informuje o rozpoczęciu tworzenia wykresów punktowych.
print("Wykresy punktowe")


# Wyświetla pustą linię i komunikat o tworzeniu wykresu TV a sprzedaż.
print("\nTworzenie wykresu punktowego: TV a sprzedaż")


# Tworzy wykres punktowy.
# Na osi X umieszcza budżet reklamowy TV.
# Na osi Y umieszcza wartość sprzedaży.
plt.scatter(df["TV"], df["sales"])


# Ustawia podpis poziomej osi X.
plt.xlabel("Budżet TV")

# Ustawia podpis pionowej osi Y.
plt.ylabel("Sprzedaż")

# Ustawia tytuł wykresu punktowego.
plt.title("TV a sprzedaż")


# Wyświetla utworzony wykres.
plt.show()


# Wyświetla pustą linię i komunikat o tworzeniu wykresu radio a sprzedaż.
print("\nTworzenie wykresu punktowego: radio a sprzedaż")


# Tworzy wykres punktowy.
# Na osi X umieszcza budżet reklamy radiowej.
# Na osi Y umieszcza wartość sprzedaży.
plt.scatter(df["radio"], df["sales"])


# Ustawia podpis poziomej osi X.
plt.xlabel("Budżet radio")

# Ustawia podpis pionowej osi Y.
plt.ylabel("Sprzedaż")

# Ustawia tytuł wykresu.
plt.title("Radio a sprzedaż")


# Wyświetla utworzony wykres.
plt.show()


# Wyświetla pustą linię i komunikat o tworzeniu wykresu gazety a sprzedaż.
print("\nTworzenie wykresu punktowego: gazety a sprzedaż")


# Tworzy wykres punktowy.
# Na osi X umieszcza budżet reklamy prasowej.
# Na osi Y umieszcza wartość sprzedaży.
plt.scatter(df["newspaper"], df["sales"])


# Ustawia podpis poziomej osi X.
plt.xlabel("Budżet gazety")

# Ustawia podpis pionowej osi Y.
plt.ylabel("Sprzedaż")

# Ustawia tytuł wykresu.
plt.title("Gazety a sprzedaż")


# Wyświetla utworzony wykres.
plt.show()


# Wyświetla nagłówek sekcji dotyczącej prostego modelu regresji liniowej.
# Model będzie przewidywał sprzedaż wyłącznie na podstawie budżetu TV.
print("=== Prosty model regresji: sprzedaż ~ tv ===")


# Informuje o przygotowaniu zmiennych X i y.
print("Przygotowanie zmiennej X i y")


# Tworzy zmienną objaśniającą X_tv.
# Zawiera ona wartości budżetu reklamowego TV.
# Podwójne nawiasy zachowują dwuwymiarową strukturę DataFrame.
X_tv = df[["TV"]]


# Tworzy zmienną objaśnianą y_tv.
# Zawiera ona rzeczywiste wartości sprzedaży.
y_tv = df["sales"]


# Informuje o rozpoczęciu trenowania modelu na całym zbiorze danych.
print("Trenowanie modelu liniowego na całym zbiorze")


# Tworzy pusty model regresji liniowej.
model_tv_pelny = LinearRegression()


# Dopasowuje model do budżetu TV oraz wartości sprzedaży.
# Model wyznacza prostą najlepiej opisującą zależność między zmiennymi.
model_tv_pelny.fit(X_tv, y_tv)


# Wyświetla współczynnik kierunkowy przypisany zmiennej TV.
# Informuje on, o ile przeciętnie zmienia się sprzedaż
# po zwiększeniu budżetu TV o jedną jednostkę.
print("Współczynnik TV:", model_tv_pelny.coef_[0])


# Wyświetla wyraz wolny modelu.
# Jest to przewidywana sprzedaż przy budżecie TV równym zero.
print("Wyraz wolny:", model_tv_pelny.intercept_)


# Informuje o przygotowywaniu linii regresji.
print("Tworzenie linii regresji dla modelu TV")


# Tworzy 100 równomiernie rozmieszczonych wartości budżetu TV.
# Zakres rozpoczyna się od najmniejszego budżetu TV
# i kończy na największym budżecie TV.
x_range = np.linspace(
    df["TV"].min(),
    df["TV"].max(),
    100
)


# Tworzy DataFrame zawierający wygenerowane wartości budżetu TV.
# Nazwa kolumny musi być zgodna z nazwą używaną przy trenowaniu modelu.
x_df = pd.DataFrame({
    "TV": x_range
})


# Używa modelu do przewidzenia sprzedaży
# dla każdej wygenerowanej wartości budżetu TV.
y_pred_line = model_tv_pelny.predict(x_df)


# Informuje o rozpoczęciu tworzenia wykresu regresji liniowej.
print("Tworzenie wykresu regresji liniowej sprzedaż ~ TV")


# Tworzy wykres punktowy rzeczywistych obserwacji.
plt.scatter(

    # Umieszcza budżet TV na osi X.
    df["TV"],

    # Umieszcza rzeczywistą sprzedaż na osi Y.
    df["sales"],

    # Ustawia niebieski kolor punktów.
    color="blue",

    # Ustawia podpis punktów widoczny w legendzie.
    label="Sprzedaż rzeczywista"
)


# Rysuje linię regresji.
plt.plot(

    # Przekazuje wartości budżetu TV na osi X.
    x_range,

    # Przekazuje przewidywane wartości sprzedaży na osi Y.
    y_pred_line,

    # Ustawia czerwony kolor linii.
    color="red",

    # Ustawia grubość linii na 2.
    linewidth=2,

    # Ustawia podpis linii widoczny w legendzie.
    label="Linia regresji"
)


# Ustawia podpis poziomej osi X.
plt.xlabel("Budżet TV")

# Ustawia podpis pionowej osi Y.
plt.ylabel("Sprzedaż")

# Ustawia tytuł wykresu regresji.
plt.title("Regresja liniowa: sprzedaż ~ TV")

# Wyświetla legendę opisującą punkty i linię regresji.
plt.legend()

# Wyświetla utworzony wykres.
plt.show()


# Wyświetla nagłówek sekcji oceny modelu TV na zbiorze testowym.
print("=== Ocena modelu TV na zbiorze testowym ===")


# Ponownie przygotowuje zmienną objaśniającą zawierającą budżet TV.
X_tv = df[["TV"]]

# Tworzy zmienną objaśnianą zawierającą sprzedaż.
y = df["sales"]


# Informuje o rozpoczęciu dzielenia danych.
print("Dzielenie danych na zbiór treningowy i testowy")


# Dzieli dane na zbiór treningowy i testowy.
X_tv_train, X_tv_test, y_train, y_test = train_test_split(

    # Przekazuje budżet TV jako zmienną objaśniającą.
    X_tv,

    # Przekazuje sprzedaż jako zmienną objaśnianą.
    y,

    # Ustala, że 20% danych zostanie wykorzystanych do testowania.
    test_size=0.2,

    # Ustala ziarno losowości.
    # Dzięki temu podział będzie taki sam przy każdym uruchomieniu.
    random_state=42
)


# Wyświetla liczbę obserwacji w zbiorze treningowym.
print("Liczba obserwacji treningowych:", len(X_tv_train))

# Wyświetla liczbę obserwacji w zbiorze testowym.
print("Liczba obserwacji testowych:", len(X_tv_test))


# Informuje o rozpoczęciu trenowania modelu na zbiorze treningowym.
print("Trenowanie modelu TV na zbiorze treningowym")


# Tworzy nowy model regresji liniowej.
model_tv = LinearRegression()

# Trenuje model wyłącznie na danych treningowych.
model_tv.fit(X_tv_train, y_train)


# Informuje o rozpoczęciu przewidywania sprzedaży.
print("Przewidywanie sprzedaży dla zbioru testowego")


# Oblicza przewidywane wartości sprzedaży dla zbioru testowego.
pred_tv = model_tv.predict(X_tv_test)


# Oblicza współczynnik determinacji R² dla modelu TV.
# R² informuje, jaka część zmienności sprzedaży
# została wyjaśniona przez model.
r2_tv = r2_score(y_test, pred_tv)

# Oblicza średni błąd bezwzględny modelu TV.
mae_tv = mean_absolute_error(y_test, pred_tv)

# Oblicza średni błąd kwadratowy modelu TV.
mse_tv = mean_squared_error(y_test, pred_tv)


# Informuje o wyświetleniu wyników modelu TV.
print("Wyniki modelu TV:")

# Wyświetla współczynnik determinacji R².
print("R2:", r2_tv)

# Wyświetla średni błąd bezwzględny MAE.
print("MAE:", mae_tv)

# Wyświetla średni błąd kwadratowy MSE.
print("MSE:", mse_tv)


# Wyświetla nagłówek sekcji dotyczącej modelu wielorakiego.
# Model będzie wykorzystywał reklamy TV, radio i prasę.
print("=== Model wieloraki: TV + radio + prasa ===")


# Tworzy listę cech używanych w modelu wielorakim.
cechy = ["TV", "radio", "newspaper"]


# Wyświetla listę cech używanych w modelu.
print("Cechy użyte w modelu:", cechy)


# Tworzy zbiór zmiennych objaśniających.
# Zawiera budżety TV, radio i newspaper.
X = df[cechy]

# Tworzy zmienną objaśnianą zawierającą sprzedaż.
y = df["sales"]


# Informuje o rozpoczęciu dzielenia danych.
print("Dzielenie danych na zbiór treningowy i testowy")

# Dzieli dane na zbiór treningowy i testowy.
X_train, X_test, y_train, y_test = train_test_split(

    # Przekazuje zmienne objaśniające.
    X,

    # Przekazuje zmienną objaśnianą.
    y,

    # Przeznacza 20% danych na zbiór testowy.
    test_size=0.2,

    # Zapewnia powtarzalność podziału danych.
    random_state=42
)


# Wyświetla liczbę obserwacji treningowych.
print("Liczba obserwacji treningowych:", len(X_train))

# Wyświetla liczbę obserwacji testowych.
print("Liczba obserwacji testowych:", len(X_test))


# Informuje o rozpoczęciu trenowania modelu wielorakiego.
print("Trenowanie modelu wielorakiego")


# Tworzy model wielorakiej regresji liniowej.
model_multi = LinearRegression()

# Trenuje model na podstawie danych treningowych.
model_multi.fit(X_train, y_train)


# Informuje o rozpoczęciu przewidywania sprzedaży.
print("Przewidywanie sprzedaży dla zbioru testowego")

# Oblicza przewidywane wartości sprzedaży dla danych testowych.
pred_multi = model_multi.predict(X_test)


# Informuje o wyświetleniu współczynników modelu wielorakiego.
print("Współczynniki modelu wielorakiego:")


# Tworzy tabelę zawierającą nazwy zmiennych i współczynniki modelu.
wspolczynniki = pd.DataFrame({

    # Tworzy kolumnę zawierającą nazwy zmiennych.
    "zmienna": cechy,

    # Tworzy kolumnę zawierającą współczynniki regresji.
    "wspolczynnik": model_multi.coef_

# Sortuje tabelę od największego współczynnika do najmniejszego.
}).sort_values(
    "wspolczynnik",
    ascending=False
)


# Wyświetla tabelę współczynników.
print(wspolczynniki)


# Oblicza współczynnik determinacji R² dla modelu wielorakiego.
r2_multi = r2_score(y_test, pred_multi)

# Oblicza średni błąd bezwzględny MAE dla modelu wielorakiego.
mae_multi = mean_absolute_error(y_test, pred_multi)

# Oblicza średni błąd kwadratowy MSE dla modelu wielorakiego.
mse_multi = mean_squared_error(y_test, pred_multi)


# Informuje o wyświetleniu wyników modelu wielorakiego.
print("Wyniki modelu wielorakiego:")


# Wyświetla wyraz wolny modelu wielorakiego.
print("Wyraz wolny:", model_multi.intercept_)

# Wyświetla współczynnik determinacji R².
print("R2:", r2_multi)

# Wyświetla średni błąd bezwzględny MAE.
print("MAE:", mae_multi)

# Wyświetla średni błąd kwadratowy MSE.
print("MSE:", mse_multi)


# Informuje o rozpoczęciu porównywania modeli.
print("Porównanie modelu TV i modelu wielorakiego")


# Tworzy tabelę porównującą wyniki modelu TV i modelu wielorakiego.
porownanie_modeli = pd.DataFrame({

    # Tworzy kolumnę zawierającą nazwy modeli.
    "model": [
        "Tylko TV",
        "TV + radio + prasa"
    ],

    # Tworzy kolumnę zawierającą wartości R² obu modeli.
    "R2": [
        r2_tv,
        r2_multi
    ],

    # Tworzy kolumnę zawierającą wartości MAE obu modeli.
    "MAE": [
        mae_tv,
        mae_multi
    ],

    # Tworzy kolumnę zawierającą wartości MSE obu modeli.
    "MSE": [
        mse_tv,
        mse_multi
    ]
})


# Wyświetla tabelę porównawczą modeli.
print(porownanie_modeli)


# Wyświetla nagłówek sekcji analizy błędów modelu wielorakiego.
print("=== Analiza błędów modelu wielorakiego ===")


# Tworzy DataFrame zawierający rzeczywistą i przewidywaną sprzedaż.
wyniki = pd.DataFrame({

    # Dodaje rzeczywiste wartości sprzedaży ze zbioru testowego.
    "sales_rzeczywiste": y_test,

    # Dodaje wartości sprzedaży przewidziane przez model.
    "sales_przewidywane": pred_multi
})


# Oblicza błąd predykcji dla każdej obserwacji.
# Błąd jest różnicą między wartością rzeczywistą a przewidywaną.
wyniki["blad"] = (
    wyniki["sales_rzeczywiste"]
    - wyniki["sales_przewidywane"]
)


# Informuje o wyświetleniu pierwszych dziesięciu wyników.
print("Pierwsze 10 wyników predykcji:")

# Wyświetla pierwszych dziesięć wierszy tabeli.
print(wyniki.head(10))


# Informuje o rozpoczęciu tworzenia wykresu porównawczego.
print("Tworzenie wykresu: sprzedaż rzeczywista vs przewidywana")


# Tworzy wykres punktowy rzeczywistych wartości sprzedaży.
plt.scatter(

    # Umieszcza indeks obserwacji na osi X.
    wyniki.index,

    # Umieszcza rzeczywistą sprzedaż na osi Y.
    wyniki["sales_rzeczywiste"],

    # Ustawia niebieski kolor punktów.
    color="blue",

    # Ustawia etykietę widoczną w legendzie.
    label="Sprzedaż rzeczywista"
)


# Tworzy wykres punktowy przewidywanych wartości sprzedaży.
plt.scatter(

    # Umieszcza indeks obserwacji na osi X.
    wyniki.index,

    # Umieszcza przewidywaną sprzedaż na osi Y.
    wyniki["sales_przewidywane"],

    # Ustawia pomarańczowy kolor punktów.
    color="orange",

    # Ustawia częściową przezroczystość punktów.
    alpha=0.7,

    # Ustawia etykietę widoczną w legendzie.
    label="Sprzedaż przewidywana"
)


# Ustawia podpis poziomej osi X.
plt.xlabel("Numer obserwacji")

# Ustawia podpis pionowej osi Y.
plt.ylabel("Sprzedaż")

# Ustawia tytuł wykresu.
plt.title("Sprzedaż rzeczywista i przewidywana")

# Wyświetla legendę opisującą obie serie punktów.
plt.legend()


# Wyświetla utworzony wykres.
plt.show()


# Wyświetla nagłówek sekcji dotyczącej nowych kampanii reklamowych.
print("=== Predykcja dla nowych kampanii ===")


# Tworzy DataFrame zawierający dane trzech nowych kampanii.
nowe_kampanie = pd.DataFrame({

    # Określa budżety reklamowe TV.
    "TV": [100, 200, 300],

    # Określa budżety reklam radiowych.
    "radio": [20, 40, 10],

    # Określa budżety reklam prasowych.
    "newspaper": [10, 30, 50]
})


# Informuje o wyświetleniu danych nowych kampanii.
print("Dane nowych kampanii:")

# Wyświetla dane nowych kampanii.
print(nowe_kampanie)


# Używa modelu wielorakiego do przewidzenia sprzedaży
# dla każdej nowej kampanii.
# Wyniki zapisuje w nowej kolumnie.
nowe_kampanie["przewidywana_sprzedaz"] = model_multi.predict(
    nowe_kampanie
)


# Informuje o wyświetleniu kampanii razem z prognozami.
print("Nowe kampanie z przewidywaną sprzedażą:")

# Wyświetla dane kampanii i przewidywane wartości sprzedaży.
print(nowe_kampanie)


# Wyświetla nagłówek sekcji dotyczącej modelu bez reklam prasowych.
print("=== MODEL BEZ REKLAM W GAZETACH ===")


# Tworzy listę cech używanych w modelu bez zmiennej newspaper.
cechy_bez_gazet = ["TV", "radio"]


# Wyświetla listę cech używanych w modelu.
print("Cechy użyte w modelu bez gazet:", cechy_bez_gazet)


# Tworzy zbiór zmiennych objaśniających.
# Zawiera wyłącznie budżet TV i budżet radiowy.
X = df[cechy_bez_gazet]


# Tworzy zmienną objaśnianą zawierającą sprzedaż.
y = df["sales"]


# Informuje o rozpoczęciu dzielenia danych.
print("Dzielenie danych na zbiór treningowy i testowy...")


# Dzieli dane na zbiór treningowy i testowy.
X_train, X_test, y_train, y_test = train_test_split(

    # Przekazuje zmienne TV i radio.
    X,

    # Przekazuje wartości sprzedaży.
    y,

    # Przeznacza 20% obserwacji na zbiór testowy.
    test_size=0.2,

    # Zapewnia taki sam podział przy każdym uruchomieniu.
    random_state=42
)


# Informuje o rozpoczęciu trenowania modelu bez zmiennej newspaper.
print("Trenowanie modelu bez zmiennej newspaper...")


# Tworzy nowy model regresji liniowej.
model_bez_gazet = LinearRegression()


# Trenuje model na podstawie budżetu TV i radia.
model_bez_gazet.fit(X_train, y_train)


# Informuje o przewidywaniu sprzedaży dla danych testowych.
print("Przewidywanie sprzedaży dla zbioru testowego...")


# Oblicza przewidywane wartości sprzedaży dla zbioru testowego.
pred_bez_gazet = model_bez_gazet.predict(X_test)


# Informuje o wyświetleniu wyników modelu bez gazet.
print("Wyniki modelu bez gazet:")


# Oblicza i wyświetla współczynnik determinacji R².
print("R2:", r2_score(y_test, pred_bez_gazet))


# Oblicza i wyświetla średni błąd bezwzględny MAE.
print("MAE:", mean_absolute_error(y_test, pred_bez_gazet))


# Oblicza i wyświetla średni błąd kwadratowy MSE.
print("MSE:", mean_squared_error(y_test, pred_bez_gazet))