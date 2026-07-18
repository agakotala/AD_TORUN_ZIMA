# Importuje bibliotekę pandas i nadaje jej standardowy skrót „pd”.
# Pandas służy do wczytywania, przetwarzania i analizowania danych tabelarycznych.
import pandas as pd

# Importuje bibliotekę NumPy i nadaje jej standardowy skrót „np”.
# NumPy służy do wykonywania obliczeń numerycznych i operacji na tablicach.
import numpy as np

# Importuje moduł pyplot z biblioteki Matplotlib i nadaje mu skrót „plt”.
# Moduł ten służy do tworzenia wykresów.
import matplotlib.pyplot as plt

# Importuje funkcję ttest_ind z biblioteki SciPy.
# Funkcja wykonuje test t-Studenta dla dwóch niezależnych grup.
from scipy.stats import ttest_ind

# Importuje funkcję pearsonr z biblioteki SciPy.
# Funkcja służy do obliczania współczynnika korelacji Pearsona oraz p-value.
# W aktualnej wersji programu funkcja ta nie jest bezpośrednio używana.
from scipy.stats import pearsonr

# Importuje klasę LinearRegression z biblioteki scikit-learn.
# Klasa ta służy do tworzenia modelu regresji liniowej.
from sklearn.linear_model import LinearRegression

# Importuje funkcję train_test_split.
# Funkcja służy do dzielenia danych na zbiór treningowy i testowy.
from sklearn.model_selection import train_test_split

# Importuje metryki R² oraz średni błąd bezwzględny.
# Metryki te służą do oceny jakości modelu regresyjnego.
from sklearn.metrics import r2_score, mean_absolute_error

# Ponownie importuje funkcję mean_absolute_error.
# Ten import jest zbędny, ponieważ funkcja została już zaimportowana powyżej.
from sklearn.metrics import mean_absolute_error

# Importuje funkcję mean_squared_error.
# Funkcja oblicza średni błąd kwadratowy modelu.
from sklearn.metrics import mean_squared_error


# Ustawia maksymalną liczbę kolumn wyświetlanych przez pandas na 100.
# Dzięki temu pandas może wyświetlić więcej kolumn bez ich ukrywania.
pd.set_option("display.max_columns", 100)

# Ustawia sposób wyświetlania liczb zmiennoprzecinkowych.
# Każda liczba będzie wyświetlana z dokładnością do trzech miejsc po przecinku.
pd.set_option("display.float_format", lambda x: f"{x:.3f}")


# Wyświetla nagłówek informujący o rozpoczęciu analizy danych edukacyjnych.
print("=== Start analizy: edukacja ===")


# Wyświetla komunikat o rozpoczęciu wczytywania danych.
print("Wczytywanie danych")


# Zapisuje w zmiennej adres podstawowego źródła danych CSV.
# Dane pochodzą ze strony OpenIntro.
url_openintro = "https://www.openintro.org/data/csv/gpa_study_hours.csv"

# Zapisuje w zmiennej adres zapasowego źródła danych CSV.
# Źródło zapasowe zostanie użyte, gdy podstawowy adres nie zadziała.
url_zapasowy = (
    "https://vincentarelbundock.github.io/"
    "Rdatasets/csv/openintro/gpa_study_hours.csv"
)


# Rozpoczyna blok obsługi wyjątków.
# Program najpierw spróbuje pobrać dane z podstawowego źródła.
try:

    # Wczytuje plik CSV z podstawowego adresu internetowego.
    df = pd.read_csv(

        # Przekazuje adres podstawowego źródła danych.
        url_openintro,

        # Ustawia dodatkowe opcje połączenia HTTP.
        storage_options={

            # Ustawia nagłówek User-Agent imitujący standardową przeglądarkę.
            # Może to zapobiec odrzuceniu żądania przez serwer.
            "User-Agent": "Mozilla/5.0",

            # Informuje serwer, że program oczekuje pliku CSV lub innego typu danych.
            "Accept": "text/csv,*/*"
        }
    )

    # Wyświetla komunikat potwierdzający pobranie danych z OpenIntro.
    print("Dane pobrane z OpenIntro")

# Przechwytuje dowolny wyjątek, który może wystąpić podczas pobierania danych.
# Szczegóły błędu zostają zapisane w zmiennej „e”.
except Exception as e:

    # Informuje, że pobranie danych z podstawowego źródła nie powiodło się.
    print("Nie udało się pobrać danych z OpenIntro")

    # Wyświetla nazwę typu błędu oraz jego szczegółowy komunikat.
    print("Błąd:", type(e).__name__, e)

    # Informuje o użyciu zapasowego źródła danych.
    print("Używam źródła zapasowego")

    # Wczytuje dane z zapasowego adresu CSV.
    df = pd.read_csv(url_zapasowy)


# Usuwa kolumnę „rownames”, jeżeli znajduje się ona w zbiorze.
# Parametr errors="ignore" zapobiega błędowi, gdy kolumna nie istnieje.
df = df.drop(columns=["rownames"], errors="ignore")


# Informuje, że zostanie pokazanych pierwszych pięć wierszy danych.
print("Pierwsze 5 wierszy danych:")

# Wyświetla pierwszych pięć rekordów DataFrame.
print(df.head())


# Wyświetla liczbę wierszy i kolumn w zbiorze.
# Właściwość shape zwraca parę: liczba wierszy, liczba kolumn.
print("Liczba wierszy i kolumn:", df.shape)

# Informuje, że zostaną wyświetlone typy danych.
print("Informacje o typach danych:")

# Wyświetla informacje o DataFrame.
# Obejmują one nazwy kolumn, typy danych, liczbę niepustych wartości i zużycie pamięci.
df.info()


# Informuje o wyświetleniu podstawowych statystyk opisowych.
print("Podstawowe statystyki opisowe:")

# Oblicza i wyświetla podstawowe statystyki dla kolumn liczbowych.
# Są to m.in. liczebność, średnia, odchylenie standardowe, minimum i kwartyle.
print(df.describe())


# Informuje o sprawdzaniu brakujących wartości.
print("Liczba braków danych w kolumnach:")

# Sprawdza, które komórki zawierają braki danych.
# Następnie sumuje liczbę braków w każdej kolumnie.
print(df.isna().sum())


# Informuje o wyświetleniu nazw wszystkich kolumn.
print("Nazwy kolumn w zbiorze:")

# Wyświetla obiekt zawierający nazwy kolumn DataFrame.
print(df.columns)


# Informuje o rozpoczęciu analizy opisowej GPA i godzin nauki.
print("Statystyki dla GPA i liczby godzin nauki:")


# Wybiera kolumny „gpa” oraz „study_hours”.
# Następnie oblicza dla nich wskazane statystyki opisowe.
print(
    df[["gpa", "study_hours"]].agg(
        [
            # Oblicza średnią arytmetyczną.
            "mean",

            # Oblicza odchylenie standardowe.
            "std",

            # Oblicza medianę.
            "median",

            # Oblicza wartość minimalną.
            "min",

            # Oblicza wartość maksymalną.
            "max",

            # Oblicza liczbę niebrakujących obserwacji.
            "count"
        ]
    )
)


# Informuje o rozpoczęciu tworzenia histogramu godzin nauki.
print("Tworzenie histogramu liczby godzin nauki")


# Usuwa braki danych z kolumny „study_hours”.
# Następnie tworzy histogram podzielony na 15 przedziałów.
plt.hist(df["study_hours"].dropna(), bins=15)


# Ustawia podpis poziomej osi X.
plt.xlabel("Liczba godzin nauki")

# Ustawia podpis pionowej osi Y.
plt.ylabel("Liczba studentów")

# Ustawia tytuł histogramu.
plt.title("Rozkład liczby godzin nauki")

# Wyświetla utworzony histogram.
plt.show()


# Informuje o rozpoczęciu tworzenia histogramu GPA.
print("Tworzenie histogramu GPA")

# Usuwa braki danych z kolumny „gpa”.
# Następnie tworzy histogram podzielony na 15 przedziałów.
plt.hist(df["gpa"].dropna(), bins=15)


# Ustawia podpis poziomej osi X.
plt.xlabel("GPA")

# Ustawia podpis pionowej osi Y.
plt.ylabel("Liczba studentów")

# Ustawia tytuł histogramu.
plt.title("Rozkład GPA")

# Wyświetla utworzony histogram.
plt.show()


# Informuje o rozpoczęciu tworzenia wykresu punktowego.
print("Tworzenie wykresu punktowego: godziny nauki a GPA")


# Tworzy wykres punktowy.
# Na osi X umieszcza liczbę godzin nauki.
# Na osi Y umieszcza wartość GPA.
plt.scatter(df["study_hours"], df["gpa"])

# Ustawia podpis poziomej osi X.
plt.xlabel("Liczba godzin nauki")

# Ustawia podpis pionowej osi Y.
plt.ylabel("GPA")

# Ustawia tytuł wykresu punktowego.
plt.title("Zależność między liczbą godzin nauki a GPA")

# Wyświetla utworzony wykres.
plt.show()


# Informuje o obliczaniu macierzy korelacji.
print("Macierz korelacji dla liczby godzin nauki i GPA:")


# Wybiera kolumny „study_hours” i „gpa”.
# Metoda corr() domyślnie oblicza współczynnik korelacji Pearsona.
print(df[["study_hours", "gpa"]].corr())


# Informuje o rozpoczęciu obliczania mediany godzin nauki.
print("Obliczanie mediany liczby godzin nauki")


# Oblicza medianę wartości w kolumnie „study_hours”.
# Wynik zapisuje w zmiennej „mediana_godzin”.
mediana_godzin = df["study_hours"].median()


# Wyświetla obliczoną medianę liczby godzin nauki.
print("Mediana liczby godzin nauki:", mediana_godzin)


# Informuje o rozpoczęciu tworzenia grup studentów.
print("Tworzenie grup studentów według liczby godzin nauki")


# Tworzy nową kolumnę „grupa_nauki”.
# Funkcja np.where działa podobnie do instrukcji warunkowej.
df["grupa_nauki"] = np.where(

    # Sprawdza, czy liczba godzin nauki jest większa lub równa medianie.
    df["study_hours"] >= mediana_godzin,

    # Przypisuje wartość „duzo”, gdy warunek jest prawdziwy.
    "duzo",

    # Przypisuje wartość „malo”, gdy warunek jest fałszywy.
    "malo"
)


# Informuje o wyświetleniu danych po utworzeniu nowej kolumny.
print("Dane po dodaniu kolumny grupa_nauki:")

# Wyświetla pierwszych dziesięć wierszy DataFrame.
print(df.head(10))


# Informuje o wyświetleniu liczebności grup.
print("Liczebność grup nauki:")

# Liczy liczbę studentów przypisanych do każdej grupy nauki.
print(df["grupa_nauki"].value_counts())


# Informuje o obliczaniu statystyk GPA w utworzonych grupach.
print("Statystyki GPA w grupach nauki:")


# Grupuje dane według kolumny „grupa_nauki”.
# Następnie wybiera kolumnę „gpa” i oblicza wskazane statystyki.
print(
    df.groupby("grupa_nauki")["gpa"].agg(
        [
            # Oblicza liczbę niebrakujących obserwacji w każdej grupie.
            "count",

            # Oblicza średnią wartość GPA w każdej grupie.
            "mean",

            # Oblicza medianę GPA w każdej grupie.
            "median",

            # Oblicza odchylenie standardowe GPA w każdej grupie.
            "std"
        ]
    )
)


# Wybiera wartości GPA studentów należących do grupy „malo”.
gpa_malo = df.loc[
    df["grupa_nauki"] == "malo",
    "gpa"
]


# Wybiera wartości GPA studentów należących do grupy „duzo”.
gpa_duzo = df.loc[
    df["grupa_nauki"] == "duzo",
    "gpa"
]


# Wyświetla pustą linię i komunikat o tworzeniu wykresu pudełkowego.
# Znak \n oznacza przejście do nowego wiersza.
print("\nTworzenie wykresu pudełkowego GPA w grupach...")


# Rozpoczyna tworzenie wykresu pudełkowego.
plt.boxplot(

    # Przekazuje dwie serie danych:
    # GPA studentów uczących się mało oraz GPA studentów uczących się dużo.
    [gpa_malo, gpa_duzo],

    # Ustawia etykiety odpowiadające obu grupom.
    tick_labels=["Mało nauki", "Dużo nauki"]
)


# Ustawia podpis pionowej osi Y.
plt.ylabel("GPA")

# Ustawia tytuł wykresu pudełkowego.
plt.title("GPA w grupach według liczby godzin nauki")


# Wyświetla utworzony wykres pudełkowy.
plt.show()


# Informuje o rozpoczęciu testu t-Studenta.
print("Wykonanie testu t-Studenta dla GPA w dwóch grupach")


# Wykonuje test t dla dwóch niezależnych grup.
# Pierwszą grupą są osoby uczące się mało.
# Drugą grupą są osoby uczące się dużo.
# equal_var=False oznacza użycie testu t Welcha.
# Test Welcha nie zakłada równych wariancji w grupach.
stat, p_value = ttest_ind(
    gpa_malo,
    gpa_duzo,
    equal_var=False
)


# Wyświetla wartość statystyki t.
print("Statystyka t:", stat)

# Wyświetla wartość p-value.
print("p-value:", p_value)


# Ustala poziom istotności statystycznej na 0,05.
alpha = 0.05


# Informuje o rozpoczęciu interpretacji testu.
print("Interpretacja testu t-Studenta:")

# Sprawdza, czy wartość p-value jest mniejsza od poziomu istotności.
if p_value < alpha:

    # Jeżeli p-value jest mniejsze od 0,05, odrzuca hipotezę zerową.
    # Hipoteza zerowa zakłada brak różnicy między średnimi GPA.
    print("Odrzucamy H0. Średni GPA różni się istotnie statystycznie.")

# Wykonuje ten fragment, gdy p-value jest większe lub równe 0,05.
else:

    # Informuje o braku podstaw do odrzucenia hipotezy zerowej.
    print(
        "Brak podstaw do odrzucenia H0. "
        "Nie wykazano istotnej różnicy średnich."
    )


# Wyświetla nagłówek sekcji dotyczącej regresji liniowej.
print("=== Regresja liniowa na całym zbiorze ===")


# Informuje o przygotowaniu zmiennych do modelu.
print("Przygotowanie zmiennej objaśniającej X i zmiennej objaśnianej y")


# Tworzy zmienną objaśniającą X.
# Zawiera ona liczbę godzin nauki.
# Podwójne nawiasy zachowują dwuwymiarową strukturę wymaganą przez scikit-learn.
X = df[["study_hours"]]


# Tworzy zmienną objaśnianą y.
# Zawiera ona wartości GPA, które model będzie próbował przewidywać.
y = df["gpa"]


# Informuje o rozpoczęciu tworzenia i trenowania modelu.
print("Tworzenie i trenowanie modelu regresji liniowej")


# Tworzy pusty model regresji liniowej.
model = LinearRegression()


# Dopasowuje model do danych.
# Model uczy się zależności między godzinami nauki a GPA.
model.fit(X, y)


# Wyświetla współczynnik kierunkowy regresji.
# Informuje on, o ile przeciętnie zmienia się GPA po zwiększeniu czasu nauki o jedną jednostkę.
print("Współczynnik:", model.coef_[0])


# Wyświetla wyraz wolny modelu.
# Jest to przewidywane GPA przy liczbie godzin nauki równej zero.
print("Wyraz wolny:", model.intercept_)


# Informuje o przygotowaniu wartości potrzebnych do narysowania linii regresji.
print("Tworzenie linii regresji do wykresu")


# Tworzy 100 równomiernie rozmieszczonych wartości.
# Zakres rozpoczyna się od minimalnej liczby godzin nauki.
# Zakres kończy się na maksymalnej liczbie godzin nauki.
x_range = np.linspace(
    df["study_hours"].min(),
    df["study_hours"].max(),
    100
)


# Tworzy DataFrame z wartościami x_range.
# Następnie model oblicza przewidywane GPA dla każdej wartości godzin nauki.
y_pred_line = model.predict(
    pd.DataFrame(
        {
            # Nazwa kolumny musi być zgodna z nazwą używaną podczas trenowania modelu.
            "study_hours": x_range
        }
    )
)


# Informuje o rozpoczęciu tworzenia wykresu regresji.
print("Tworzenie wykresu regresji liniowej")


# Tworzy wykres punktowy rzeczywistych obserwacji.
plt.scatter(df["study_hours"], df["gpa"])


# Rysuje linię regresji.
# x_range zawiera wartości godzin nauki.
# y_pred_line zawiera przewidywane przez model wartości GPA.
plt.plot(x_range, y_pred_line)


# Ustawia podpis poziomej osi X.
plt.xlabel("Liczba godzin nauki")

# Ustawia podpis pionowej osi Y.
plt.ylabel("GPA")

# Ustawia tytuł wykresu regresji.
plt.title("Regresja liniowa: GPA ~ LICZBA GODZIN NAUKI")


# Wyświetla wykres punktowy wraz z linią regresji.
plt.show()


# Informuje o rozpoczęciu przewidywania GPA dla nowych danych.
print("Przewidywanie GPA dla nowych wartości liczby godzin nauki")


# Tworzy nowy DataFrame zawierający przykładowe liczby godzin nauki.
nowe_dane = pd.DataFrame(
    {
        # Tworzy kolumnę z czterema nowymi wartościami godzin nauki.
        "study_hours": [5, 10, 15, 20]
    }
)


# Używa wytrenowanego modelu do przewidywania GPA.
# Wyniki zapisuje w nowej kolumnie „przewidywane_gpa”.
nowe_dane["przewidywane_gpa"] = model.predict(nowe_dane)


# Informuje o wyświetleniu nowych danych i prognoz.
print("Nowe dane z przewidywanym GPA:")

# Wyświetla DataFrame z liczbą godzin nauki oraz przewidywanym GPA.
print(nowe_dane)


# Wyświetla nagłówek sekcji dotyczącej podziału danych.
print("=== Podział na zbiór treningowy i testowy ===")


# Ponownie tworzy zmienną objaśniającą X.
# Zawiera ona liczbę godzin nauki.
X = df[["study_hours"]]

# Ponownie tworzy zmienną objaśnianą y.
# Zawiera ona wartości GPA.
y = df["gpa"]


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
    # Dzięki temu podział danych będzie taki sam przy każdym uruchomieniu programu.
    random_state=42
)


# Wyświetla liczbę obserwacji w zbiorze treningowym.
print("Liczba obserwacji w zbiorze treningowym:", len(X_train))

# Wyświetla liczbę obserwacji w zbiorze testowym.
print("Liczba obserwacji w zbiorze testowym:", len(X_test))


# Informuje o rozpoczęciu trenowania modelu na zbiorze treningowym.
print("Trenowanie modelu na zbiorze treningowym")


# Tworzy nowy model regresji liniowej.
# Poprzedni model zostaje zastąpiony nowym obiektem.
model = LinearRegression()

# Trenuje model wyłącznie na danych treningowych.
model.fit(X_train, y_train)


# Informuje o rozpoczęciu przewidywania wartości dla zbioru testowego.
print("Przewidywanie GPA dla zbioru testowego")


# Oblicza przewidywane wartości GPA dla obserwacji ze zbioru testowego.
y_pred = model.predict(X_test)


# Informuje o rozpoczęciu oceny jakości modelu.
print("Ocena jakości modelu:")

# Oblicza i wyświetla współczynnik determinacji R².
# R² informuje, jaka część zmienności GPA jest wyjaśniana przez model.
print("R2:", r2_score(y_test, y_pred))

# Oblicza i wyświetla średni błąd bezwzględny.
# MAE określa przeciętną bezwzględną różnicę między wynikiem rzeczywistym a prognozą.
print("MAE:", mean_absolute_error(y_test, y_pred))

# Oblicza i wyświetla średni błąd kwadratowy.
# MSE silniej obciąża duże błędy, ponieważ różnice są podnoszone do kwadratu.
print("MSE:", mean_squared_error(y_test, y_pred))


# Informuje o rozpoczęciu tworzenia tabeli z wynikami predykcji.
print("Tworzenie tabeli z wynikami rzeczywistymi i przewidywanymi")


# Tworzy DataFrame zawierający wyniki modelu.
wyniki = pd.DataFrame(
    {
        # Dodaje liczbę godzin nauki ze zbioru testowego.
        "study_hours": X_test["study_hours"],

        # Dodaje rzeczywiste wartości GPA.
        "gpa_rzeczywisty": y_test,

        # Dodaje wartości GPA przewidziane przez model.
        "gpa_przewidywany": y_pred
    }
)


# Oblicza błąd predykcji dla każdej obserwacji.
# Błąd jest różnicą między wartością rzeczywistą a przewidywaną.
wyniki["blad"] = (
    wyniki["gpa_rzeczywisty"]
    - wyniki["gpa_przewidywany"]
)


# Informuje o wyświetleniu pierwszych dziesięciu wyników.
print("Pierwsze 10 wyników predykcji")

# Wyświetla pierwszych dziesięć wierszy tabeli wynikowej.
print(wyniki.head(10))