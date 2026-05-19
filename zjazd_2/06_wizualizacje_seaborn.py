# Importujemy bibliotekę `pandas` i nadajemy jej skróconą nazwę `pd`.
# Pandas służy do pracy z danymi tabelarycznymi,
# czyli takimi, które mają wiersze i kolumny, podobnie jak tabela w Excelu.
# W tym programie użyjemy pandas do wczytania danych z pliku CSV
# oraz do wybrania kolumn potrzebnych do analizy korelacji.
import pandas as pd

# Importujemy bibliotekę `seaborn` i nadajemy jej skróconą nazwę `sns`.
# Seaborn służy do tworzenia wykresów statystycznych.
# Jest oparty na bibliotece matplotlib, ale często pozwala tworzyć
# ładniejsze i bardziej czytelne wykresy przy użyciu mniejszej ilości kodu.
# W tym programie użyjemy seaborn do stworzenia histogramu,
# wykresu pudełkowego oraz mapy ciepła.
import seaborn as sns

# Importujemy moduł `pyplot` z biblioteki `matplotlib`
# i nadajemy mu skróconą nazwę `plt`.
# Matplotlib służy do tworzenia i edytowania wykresów.
# Tutaj używamy jej między innymi do ustawiania tytułów,
# podpisów osi, dopasowania układu wykresu oraz wyświetlania wykresów.
import matplotlib.pyplot as plt


# Wczytujemy dane z pliku CSV o nazwie `wynagrodzenia.csv`.
# Funkcja `pd.read_csv()` odczytuje plik i zamienia go na DataFrame,
# czyli tabelę danych używaną przez pandas.
# Wynik zapisujemy do zmiennej `df`.
# Od tego momentu `df` przechowuje wszystkie dane z pliku.
df = pd.read_csv("wynagrodzenia.csv")


# Tworzymy histogram dla kolumny `dochód`.
# Histogram pokazuje, jak często występują różne zakresy wartości.
# Parametr `data=df` oznacza, że dane bierzemy z tabeli `df`.
# Parametr `x="dochód"` oznacza, że na osi X analizujemy kolumnę `dochód`.
# Parametr `bins=30` oznacza, że dane zostaną podzielone na 30 przedziałów.
# Parametr `kde=True` dodaje wygładzoną linię rozkładu,
# która pomaga zobaczyć ogólny kształt danych.
sns.histplot(data=df, x="dochód", bins=30, kde=True)

# Ustawiamy tytuł wykresu.
# Tytuł pojawi się nad wykresem i informuje,
# że wykres przedstawia rozkład dochodu.
plt.title("Rozkład dochodu")

# Ustawiamy podpis osi X.
# Oś X pokazuje wartości dochodu,
# więc podpisujemy ją jako `"Dochód"`.
plt.xlabel("Dochód")

# Ustawiamy podpis osi Y.
# Oś Y pokazuje liczbę osób,
# które znajdują się w danym zakresie dochodu.
plt.ylabel("Liczba osób")

# Funkcja `plt.tight_layout()` automatycznie dopasowuje elementy wykresu.
# Dzięki temu tytuł, podpisy osi i sam wykres nie nachodzą na siebie.
# Poprawia to czytelność wykresu.
plt.tight_layout()

# Funkcja `plt.show()` wyświetla gotowy wykres na ekranie.
# Bez tej linijki wykres może się nie pojawić,
# szczególnie gdy kod jest uruchamiany jako zwykły skrypt Python.
plt.show()


# Tworzymy wykres pudełkowy, czyli boxplot.
# Boxplot służy do porównywania rozkładu wartości liczbowych
# między różnymi kategoriami.
# Parametr `data=df` oznacza, że dane pobieramy z tabeli `df`.
# Parametr `x="płeć"` oznacza, że na osi X będą grupy według płci.
# Parametr `y="dochód"` oznacza, że na osi Y pokazujemy dochód.
# Dzięki temu możemy porównać dochody między różnymi wartościami kolumny `płeć`.
sns.boxplot(data=df, x="płeć", y="dochód")


# Ustawiamy tytuł wykresu pudełkowego.
# Tytuł informuje, że wykres przedstawia dochód w podziale na płeć.
plt.title("Dochód według płci")

# Ustawiamy podpis osi X.
# Oś X pokazuje kategorie z kolumny `płeć`,
# dlatego podpisujemy ją jako `"Płeć"`.
plt.xlabel("Płeć")

# Ustawiamy podpis osi Y.
# Oś Y pokazuje wartości z kolumny `dochód`,
# dlatego podpisujemy ją jako `"Dochód"`.
plt.ylabel("Dochód")

# Ponownie używamy `plt.tight_layout()`,
# aby automatycznie poprawić odstępy między elementami wykresu.
# Dzięki temu podpisy i tytuł nie powinny być ucięte ani nachodzić na wykres.
plt.tight_layout()

# Wyświetlamy drugi wykres na ekranie.
# Po tej linijce program pokaże wykres pudełkowy dochodu według płci.
plt.show()


# Tworzymy macierz korelacji dla kolumn `wiek` i `dochód`.
# Zapis `df[["wiek", "dochód"]]` wybiera z tabeli tylko dwie kolumny:
# `wiek` oraz `dochód`.
# Metoda `.corr()` liczy korelację między wybranymi kolumnami liczbowymi.
# Korelacja pokazuje, czy dwie wartości są ze sobą powiązane.
# Wynik bliski 1 oznacza silną dodatnią zależność,
# wynik bliski -1 oznacza silną ujemną zależność,
# a wynik bliski 0 oznacza słabą zależność liniową.
corr = df[["wiek", "dochód"]].corr()


# Tworzymy mapę ciepła, czyli heatmapę, na podstawie macierzy korelacji.
# Heatmapa pokazuje wartości w formie kolorowej tabeli.
# Parametr `corr` oznacza, że dane do wykresu pochodzą z obliczonej macierzy korelacji.
# Parametr `annot=True` sprawia, że wartości liczbowe będą pokazane w komórkach.
# Parametr `cmap="Blues"` ustawia niebieską paletę kolorów wykresu.
# Im intensywniejszy kolor, tym mocniejsza wartość w danym polu.
sns.heatmap(corr, annot=True, cmap="Blues")

# Ustawiamy tytuł mapy ciepła.
# Tytuł informuje, że wykres pokazuje macierz korelacji.
plt.title("Macierz korelacji")

# Dopasowujemy układ wykresu,
# żeby tytuł i elementy heatmapy były czytelne
# i nie nachodziły na siebie.
plt.tight_layout()

# Wyświetlamy trzeci wykres na ekranie.
# Po tej linijce program pokaże heatmapę korelacji między wiekiem a dochodem.
plt.show()