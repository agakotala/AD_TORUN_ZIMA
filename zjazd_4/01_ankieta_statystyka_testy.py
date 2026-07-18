# Importuje bibliotekę pandas i nadaje jej standardowy skrót „pd”.
# Pandas służy do wczytywania, przetwarzania i analizowania danych tabelarycznych.
import pandas as pd

# Importuje bibliotekę NumPy i nadaje jej standardowy skrót „np”.
# NumPy służy przede wszystkim do wykonywania obliczeń numerycznych.
# W obecnej wersji programu biblioteka ta nie jest bezpośrednio używana.
import numpy as np

# Importuje moduł pyplot z biblioteki Matplotlib i nadaje mu skrót „plt”.
# Moduł ten służy do tworzenia wykresów.
import matplotlib.pyplot as plt

# Importuje funkcję chi2_contingency.
# Funkcja wykonuje test niezależności chi-kwadrat dla tabeli krzyżowej.
from scipy.stats import chi2_contingency

# Importuje funkcję ttest_ind.
# Funkcja wykonuje test t-Studenta dla dwóch niezależnych grup.
from scipy.stats import ttest_ind

# Importuje funkcję shapiro.
# Funkcja wykonuje test Shapiro-Wilka sprawdzający normalność rozkładu.
# W obecnej wersji programu funkcja nie jest używana.
from scipy.stats import shapiro

# Importuje funkcję pearsonr.
# Funkcja oblicza współczynnik korelacji liniowej Pearsona oraz jego p-value.
# W obecnej wersji programu funkcja nie jest używana.
from scipy.stats import pearsonr


# Ustawia maksymalną liczbę kolumn wyświetlanych przez pandas na 120.
# Dzięki temu pandas nie będzie zbyt szybko ukrywać kolumn podczas wyświetlania tabel.
pd.set_option("display.max_columns", 120)

# Ustawia sposób wyświetlania liczb zmiennoprzecinkowych.
# Każda taka liczba będzie wyświetlana z dokładnością do trzech miejsc po przecinku.
pd.set_option("display.float_format", lambda x: f"{x:.3f}")


# Wyświetla komunikat informujący o rozpoczęciu analizy danych ankietowych.
print("=== Start analizy danych ankietowych ===")

# Wyświetla komunikat informujący o rozpoczęciu wczytywania danych.
print("Wczytywanie danych...")

# Zapisuje w zmiennej „url” adres internetowy pliku CSV zawierającego dane ankietowe.
url = "https://vincentarelbundock.github.io/Rdatasets/csv/MASS/survey.csv"


# Wczytuje dane z pliku CSV znajdującego się pod podanym adresem internetowym.
# Wynik zostaje zapisany jako DataFrame w zmiennej „df”.
df = pd.read_csv(url)


# Wyświetla komunikat potwierdzający poprawne wczytanie danych.
print("Dane zostały wczytane")


# Wyświetla informację, że za chwilę pokazanych zostanie pierwszych pięć wierszy.
print("Pierwsze 5 wierszy danych:")

# Wyświetla pierwszych pięć wierszy DataFrame.
# Metoda head() domyślnie zwraca właśnie pięć pierwszych rekordów.
print(df.head())


# Wyświetla komunikat o rozpoczęciu sprawdzania technicznych kolumn indeksowych.
print("Sprawdzanie i usuwanie technicznych kolumn indeksowych...")


# Tworzy listę kolumn, które powinny zostać usunięte.
# Sprawdzane są kolumny „rownames” oraz „Unnamed: 0”.
# Kolumna zostaje dodana do listy tylko wtedy, gdy rzeczywiście istnieje w DataFrame.
kolumny_do_usuniecia = [
    c
    for c in ["rownames", "Unnamed: 0"]
    if c in df.columns
]


# Sprawdza, czy lista kolumn przeznaczonych do usunięcia nie jest pusta.
if kolumny_do_usuniecia:

    # Wyświetla nazwy znalezionych kolumn technicznych, które zostaną usunięte.
    print("Usunięte kolumny:", kolumny_do_usuniecia)

# Wykonuje ten fragment, jeżeli lista kolumn do usunięcia jest pusta.
else:

    # Informuje, że w zbiorze nie znaleziono technicznych kolumn indeksowych.
    print("Nie znaleziono technicznych kolumn do usunięcia.")


# Usuwa z DataFrame wszystkie kolumny znajdujące się na liście.
# Wynik operacji zostaje ponownie przypisany do zmiennej „df”.
# Jeżeli lista jest pusta, DataFrame pozostaje bez zmian.
df = df.drop(columns=kolumny_do_usuniecia)


# Wyświetla komunikat informujący o pokazaniu danych po usunięciu kolumn.
print("Dane po usunięciu kolumn:")

# Wyświetla pierwszych pięć wierszy danych po wykonaniu operacji usuwania kolumn.
print(df.head())


# Wyświetla nagłówek sekcji dotyczącej podstawowych informacji o zbiorze danych.
print("=== Podstawowe informacje o zbiorze ===")

# Wyświetla wymiary DataFrame jako parę: liczba wierszy i liczba kolumn.
print("Liczba wierszy i kolumn:", df.shape)

# Wyświetla informację o typach danych i brakujących wartościach.
print("Informacje o typach danych i brakach:")

# Wyświetla szczegółowe informacje o DataFrame.
# Obejmują one nazwy kolumn, liczbę niepustych wartości, typy danych i zużycie pamięci.
df.info()

# Wyświetla opis kolejnego zestawienia brakujących danych.
print("Liczba braków danych w poszczególnych kolumnach:")

# Sprawdza w każdej komórce, czy znajduje się tam brak danych.
# Następnie sumuje braki w każdej kolumnie i sortuje wyniki malejąco.
print(df.isna().sum().sort_values(ascending=False))

# Wyświetla informację o statystykach opisowych dla zmiennych liczbowych.
print("Podstawowe statystyki opisowe dla wszystkich kolumn liczbowych:")

# Oblicza podstawowe statystyki opisowe dla wszystkich kolumn liczbowych.
# Wynik zawiera m.in. liczebność, średnią, odchylenie standardowe, minimum i kwartyle.
print(df.describe())


# Wyświetla nagłówek sekcji dotyczącej wybranych zmiennych ilościowych.
print("=== Statystyki dla wybranych zmiennych ilościowych ===")

# Tworzy listę nazw analizowanych zmiennych liczbowych.
# Pulse oznacza puls, Height oznacza wzrost, a Age oznacza wiek.
kolumny_ilosciowe = ["Pulse", "Height", "Age"]

# Wyświetla listę kolumn wybranych do analizy ilościowej.
print("Analizowane kolumny ilościowe:", kolumny_ilosciowe)

# Wybiera trzy wskazane kolumny i oblicza dla nich zestaw statystyk.
# count oznacza liczbę niebrakujących obserwacji.
# mean oznacza średnią arytmetyczną.
# std oznacza odchylenie standardowe.
# median oznacza medianę.
# min oznacza wartość minimalną.
# max oznacza wartość maksymalną.
print(
    df[kolumny_ilosciowe].agg(
        ["count", "mean", "std", "median", "min", "max"]
    )
)


# Wyświetla komunikat o rozpoczęciu tworzenia histogramu wieku.
print("Tworzenie histogramu wieku respondentów")


# Usuwa braki danych z kolumny „Age”, a następnie tworzy histogram.
# Parametr bins=15 dzieli zakres wieku na 15 przedziałów.
plt.hist(df["Age"].dropna(), bins=15)

# Ustawia podpis poziomej osi X jako „Wiek”.
plt.xlabel("Wiek")

# Ustawia podpis pionowej osi Y jako „Liczba osób”.
plt.ylabel("Liczba osób")

# Ustawia tytuł histogramu wieku respondentów.
plt.title("Rozkład wieku respondentów")

# Wyświetla utworzony histogram.
plt.show()


# Wyświetla komunikat o rozpoczęciu tworzenia histogramu wzrostu.
print("Tworzenie histogramu wzrostu respondentów")

# Usuwa braki danych z kolumny „Height”, a następnie tworzy histogram.
# Zakres wzrostu zostaje podzielony na 15 przedziałów.
plt.hist(df["Height"].dropna(), bins=15)

# Ustawia podpis poziomej osi X jako „Wzrost”.
plt.xlabel("Wzrost")

# Ustawia podpis pionowej osi Y jako „Liczba osób”.
plt.ylabel("Liczba osób")

# Ustawia tytuł histogramu wzrostu respondentów.
plt.title("Rozkład wzrostu respondentów")

# Wyświetla utworzony histogram.
plt.show()


# Wyświetla komunikat o rozpoczęciu tworzenia wykresu pudełkowego wzrostu.
print("Tworzenie wykresu pudełkowego wzrostu")

# Usuwa brakujące wartości z kolumny „Height”.
# Następnie tworzy poziomy wykres pudełkowy dzięki ustawieniu vert=False.
plt.boxplot(df["Height"].dropna(), vert=False)

# Ustawia podpis poziomej osi X jako „Wzrost”.
plt.xlabel("Wzrost")

# Ustawia tytuł wykresu pudełkowego.
plt.title("Wykres pudełkowy wzrostu")

# Wyświetla wykres pudełkowy.
plt.show()


# Wyświetla nagłówek sekcji dotyczącej zmiennych jakościowych.
print("=== Analiza zmiennych jakościowych ===")


# Tworzy listę nazw analizowanych zmiennych jakościowych.
# Sex oznacza płeć.
# Smoke oznacza częstotliwość palenia.
# Exer oznacza częstotliwość ćwiczeń.
# W.Hnd oznacza rękę używaną do pisania.
# Fold oznacza sposób składania rąk.
# Clap oznacza sposób klaskania.
# M.I oznacza preferowane ułożenie wskazówki w pytaniu ankietowym.
kolumny_jakosciowe = [
    "Sex",
    "Smoke",
    "Exer",
    "W.Hnd",
    "Fold",
    "Clap",
    "M.I"
]


# Wyświetla listę kolumn wybranych do analizy jakościowej.
print("Analizowane kolumny jakościowe:", kolumny_jakosciowe)


# Rozpoczyna pętlę przechodzącą kolejno przez każdą kolumnę jakościową.
for kolumna in kolumny_jakosciowe:

    # Wyświetla nagłówek zawierający nazwę aktualnie analizowanej kolumny.
    # Litera „f” przed tekstem umożliwia wstawienie wartości zmiennej do napisu.
    print(f"--- Rozkład wartości dla kolumny: {kolumna} ---")

    # Liczy wystąpienia każdej wartości w aktualnie analizowanej kolumnie.
    # Parametr dropna=False powoduje uwzględnienie również braków danych.
    print(df[kolumna].value_counts(dropna=False))


# Wyświetla informację o procentowym rozkładzie płci.
print("Procentowy rozkład płci:")

# Oblicza udział poszczególnych kategorii płci.
# normalize=True zwraca proporcje zamiast liczebności.
# Pomnożenie wyniku przez 100 zamienia proporcje na wartości procentowe.
# Braki danych są tutaj domyślnie pomijane.
print(df["Sex"].value_counts(normalize=True) * 100)


# Wyświetla informację o procentowym rozkładzie odpowiedzi dotyczących palenia.
print("Procentowy rozkład palenia:")

# Oblicza procentowy udział każdej kategorii palenia.
# Parametr dropna=False powoduje uwzględnienie brakujących wartości jako osobnej kategorii.
print(
    df["Smoke"].value_counts(
        normalize=True,
        dropna=False
    ) * 100
)


# Wyświetla nagłówek sekcji testu niezależności chi-kwadrat.
print("=== Test CHI-KWADRAT: PŁEĆ A PALENIE ===")

# Informuje, że zostanie utworzona tabela krzyżowa płci i palenia.
print("Tabela krzyżowa: płeć a palenie")

# Tworzy tabelę kontyngencji dla zmiennych „Sex” i „Smoke”.
# Wiersze reprezentują płeć, a kolumny kategorie palenia.
# Domyślnie obserwacje z brakami danych są pomijane.
tabela_sex_smoke = pd.crosstab(df["Sex"], df["Smoke"])


# Wyświetla utworzoną tabelę krzyżową.
print(tabela_sex_smoke)


# Informuje, że zostanie wyświetlona tabela procentowa.
print("Tabela procentowa w wierszach:")

# Tworzy tabelę krzyżową z wartościami znormalizowanymi w obrębie każdego wiersza.
# normalize="index" sprawia, że wartości w każdym wierszu sumują się do 1.
# Pomnożenie przez 100 przedstawia wyniki w procentach.
print(
    pd.crosstab(
        df["Sex"],
        df["Smoke"],
        normalize="index"
    ) * 100
)


# Wykonuje test niezależności chi-kwadrat na podstawie tabeli kontyngencji.
# Funkcja zwraca cztery elementy:
# chi2 – wartość statystyki chi-kwadrat,
# p_value – poziom istotności statystycznej wyniku,
# dof – liczbę stopni swobody,
# expected – tabelę liczebności oczekiwanych przy założeniu niezależności zmiennych.
chi2, p_value, dof, expected = chi2_contingency(tabela_sex_smoke)


# Wyświetla nagłówek wyników testu chi-kwadrat.
print("Wyniki testu chi-kwadrat:")


# Wyświetla obliczoną wartość statystyki chi-kwadrat.
print("Statystyka chi2:", chi2)

# Wyświetla wartość p-value dla testu chi-kwadrat.
print("p-value:", p_value)

# Wyświetla liczbę stopni swobody testu.
print("Stopnie swobody:", dof)


# Informuje, że zostaną pokazane liczebności oczekiwane.
print("Liczebności oczekiwane:")


# Zamienia tablicę liczebności oczekiwanych na obiekt DataFrame.
expected_df = pd.DataFrame(

    # Przekazuje tablicę liczebności oczekiwanych obliczoną przez test.
    expected,

    # Ustawia takie same etykiety wierszy jak w oryginalnej tabeli krzyżowej.
    index=tabela_sex_smoke.index,

    # Ustawia takie same nazwy kolumn jak w oryginalnej tabeli krzyżowej.
    columns=tabela_sex_smoke.columns
)


# Wyświetla tabelę liczebności oczekiwanych.
print(expected_df)


# Ustala poziom istotności statystycznej na 0,05.
# Oznacza to akceptację maksymalnie 5-procentowego ryzyka błędu pierwszego rodzaju.
alpha = 0.05


# Wyświetla nagłówek interpretacji testu chi-kwadrat.
print("Interpretacja wyniku testu chi-kwadrat:")


# Sprawdza, czy wartość p-value jest mniejsza od przyjętego poziomu istotności.
if p_value < alpha:

    # Jeżeli p-value jest mniejsze od 0,05, odrzuca hipotezę zerową.
    # Hipoteza zerowa zakłada niezależność płci i palenia.
    print("Odrzucamy H0. Wynik sugeruje zależność między zmiennymi.")

# Wykonuje ten fragment, gdy p-value jest większe lub równe 0,05.
else:

    # Informuje, że nie ma wystarczających dowodów na odrzucenie hipotezy zerowej.
    # Nie oznacza to udowodnienia niezależności, tylko brak istotnych dowodów na zależność.
    print(
        "Brak podstaw do odrzucenia H0. "
        "Nie wykazano zależności między zmiennymi."
    )


# Wyświetla nagłówek sekcji porównującej wzrost kobiet i mężczyzn.
print("=== Porównanie wzrostu kobiet i mężczyzn ===")


# Wybiera wartości wzrostu dla obserwacji, w których płeć to „Female”.
# Metoda dropna() usuwa brakujące wartości wzrostu.
wzrost_kobiety = df.loc[
    df["Sex"] == "Female",
    "Height"
].dropna()

# Wybiera wartości wzrostu dla obserwacji, w których płeć to „Male”.
# Metoda dropna() usuwa brakujące wartości wzrostu.
wzrost_mezczyzni = df.loc[
    df["Sex"] == "Male",
    "Height"
].dropna()


# Wyświetla liczbę kobiet posiadających niebrakującą wartość wzrostu.
print("Liczba kobiet:", len(wzrost_kobiety))

# Wyświetla liczbę mężczyzn posiadających niebrakującą wartość wzrostu.
print("Liczba mężczyzn:", len(wzrost_mezczyzni))


# Oblicza i wyświetla średni wzrost kobiet.
print("Średni wzrost kobiet:", wzrost_kobiety.mean())

# Oblicza i wyświetla średni wzrost mężczyzn.
print("Średni wzrost mężczyzn:", wzrost_mezczyzni.mean())


# Informuje o rozpoczęciu tworzenia wykresu pudełkowego dla obu grup.
print("Tworzenie wykresu pudełkowego dla wzrostu kobiet i mężczyzn")


# Rozpoczyna tworzenie wykresu pudełkowego.
plt.boxplot(

    # Przekazuje listę dwóch zbiorów danych:
    # wartości wzrostu kobiet i wartości wzrostu mężczyzn.
    [wzrost_kobiety, wzrost_mezczyzni],

    # Ustawia podpisy odpowiadające dwóm pudełkom na wykresie.
    tick_labels=["Kobiety", "Mężczyźni"]
)


# Ustawia podpis pionowej osi Y jako „Wzrost”.
plt.ylabel("Wzrost")

# Ustawia tytuł wykresu porównującego obie grupy.
plt.title("Porównanie wzrostu kobiet i mężczyzn")


# Wyświetla utworzony wykres pudełkowy.
plt.show()


# Informuje o rozpoczęciu testu t-Studenta dla wzrostu kobiet i mężczyzn.
print("Wykonanie testu t-Studenta dla wzrostu kobiet i mężczyzn")


# Wykonuje test t dla dwóch niezależnych prób.
# Pierwszą próbą są wartości wzrostu kobiet.
# Drugą próbą są wartości wzrostu mężczyzn.
# equal_var=False oznacza zastosowanie testu t Welcha.
# Test Welcha nie zakłada równych wariancji w porównywanych grupach.
# Funkcja zwraca statystykę testową oraz p-value.
stat, p_value = ttest_ind(
    wzrost_kobiety,
    wzrost_mezczyzni,
    equal_var=False
)


# Wyświetla wartość statystyki t.
print("Statystyka t:", stat)

# Wyświetla wartość p-value uzyskaną w teście.
print("p-value:", p_value)


# Wyświetla nagłówek interpretacji testu t.
print("Interpretacja wyniku testu t-Studenta:")


# Sprawdza, czy wartość p-value jest mniejsza od poziomu istotności 0,05.
if p_value < alpha:

    # Jeżeli p-value jest mniejsze od 0,05, odrzuca hipotezę o równości średnich.
    print("Odrzucamy H0. Średnie różnią się od siebie statystycznie.")

# Wykonuje ten fragment, jeżeli p-value jest większe lub równe 0,05.
else:

    # Informuje o braku podstaw do odrzucenia hipotezy zerowej.
    print(
        "Brak podstaw do odrzucenia H0. "
        "Nie wykazano istotnej różnicy średnich."
    )


# Wyświetla nagłówek sekcji porównującej puls w zależności od aktywności fizycznej.
print("=== Porównanie pulsu w zależności od aktywności fizycznej ===")

# Informuje, że zostanie wyświetlony rozkład odpowiedzi dotyczących ćwiczeń.
print("Rozkład odpowiedzi dla aktywności fizycznej:")

# Liczy wystąpienia każdej kategorii aktywności fizycznej.
# Parametr dropna=False uwzględnia również brakujące wartości.
print(df["Exer"].value_counts(dropna=False))


# Wybiera wartości pulsu osób, których odpowiedź w kolumnie „Exer” to „Freq”.
# „Freq” oznacza osoby ćwiczące często.
# Metoda dropna() usuwa brakujące wartości pulsu.
czesto = df.loc[
    df["Exer"] == "Freq",
    "Pulse"
].dropna()


# Sprawdza, czy wartość w kolumnie „Exer” należy do kategorii „Some” lub „None”.
# „Some” oznacza ćwiczenie od czasu do czasu, a „None” brak ćwiczeń.
# Następnie wybiera wartości pulsu tych osób i usuwa braki danych.
rzadko_lub_nigdy = df.loc[
    df["Exer"].isin(["Some", "None"]),
    "Pulse"
].dropna()


# Wyświetla liczbę osób ćwiczących często, dla których dostępny jest pomiar pulsu.
print("Liczba osób ćwiczących często:", len(czesto))

# Wyświetla liczbę osób ćwiczących rzadko lub wcale z dostępnym pomiarem pulsu.
print(
    "Liczba osób ćwiczących rzadko lub wcale:",
    len(rzadko_lub_nigdy)
)


# Oblicza i wyświetla średni puls osób ćwiczących często.
print("Średni puls – ćwiczą często:", czesto.mean())

# Oblicza i wyświetla średni puls osób ćwiczących rzadko lub wcale.
print(
    "Średni puls – ćwiczą rzadko lub wcale:",
    rzadko_lub_nigdy.mean()
)


# Informuje o rozpoczęciu testu porównującego średni puls obu grup.
print("Wykonanie testu t-Studenta dla średniego pulsu")


# Wykonuje test t dla dwóch niezależnych grup.
# Pierwszą grupę stanowią osoby ćwiczące często.
# Drugą grupę stanowią osoby ćwiczące rzadko lub wcale.
# equal_var=False oznacza użycie testu t Welcha bez założenia równych wariancji.
stat, p_value = ttest_ind(
    czesto,
    rzadko_lub_nigdy,
    equal_var=False
)


# Wyświetla wartość statystyki t dla porównania pulsu.
print("Statystyka t:", stat)

# Wyświetla wartość p-value uzyskaną w teście.
print("p-value:", p_value)


# Wyświetla nagłówek interpretacji testu t dotyczącego pulsu.
print("Interpretacja wyniku testu t-Studenta:")

# Sprawdza, czy p-value jest mniejsze od poziomu istotności 0,05.
if p_value < alpha:

    # Jeżeli warunek jest spełniony, odrzuca hipotezę o równości średniego pulsu.
    print(
        "Odrzucamy H0. "
        "Średni puls różni się istotnie statystycznie."
    )

# Wykonuje ten fragment, jeżeli p-value jest większe lub równe 0,05.
else:

    # Informuje o braku wystarczających dowodów na różnicę średniego pulsu.
    print(
        "Brak podstaw do odrzucenia H0. "
        "Nie wykazano istotnej różnicy średniego pulsu."
    )