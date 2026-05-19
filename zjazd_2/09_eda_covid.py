# Importujemy moduł `sys`.
# Ten moduł daje dostęp do elementów związanych z działaniem interpretera Pythona.
# W tym programie używamy go głównie po to, aby mieć dostęp do `sys.stdout`,
# czyli standardowego wyjścia programu, na które normalnie trafiają komunikaty z `print()`.
import sys

# Importujemy moduł `html`.
# Moduł ten pozwala bezpiecznie przygotować tekst do umieszczenia w pliku HTML.
# Dzięki funkcji `html.escape()` znaki specjalne, takie jak `<`, `>` czy `&`,
# nie zepsują struktury strony HTML.
import html

# Importujemy bibliotekę `pandas` i nadajemy jej skróconą nazwę `pd`.
# Pandas służy do pracy z danymi tabelarycznymi,
# czyli takimi, które mają kolumny i wiersze, podobnie jak arkusz kalkulacyjny.
# W tym programie pandas będzie używany do wczytania pliku CSV,
# czyszczenia danych, grupowania, liczenia statystyk i tworzenia tabel pod wykresy.
import pandas as pd

# Importujemy bibliotekę `numpy` i nadajemy jej skróconą nazwę `np`.
# NumPy służy do szybkich obliczeń matematycznych na liczbach i tablicach.
# W tym programie używamy go między innymi do tworzenia kolorów,
# liczenia wartości liczbowych i pracy z tablicami danych.
import numpy as np

# Importujemy moduł `pyplot` z biblioteki matplotlib jako `plt`.
# Matplotlib służy do tworzenia wykresów.
# `pyplot` daje funkcje takie jak `plt.subplots()`, `plt.close()` czy `plt.style.use()`.
import matplotlib.pyplot as plt

# Importujemy moduł `dates` z matplotlib jako `mdates`.
# Ten moduł pomaga formatować daty na osiach wykresów,
# na przykład żeby oś X z datami była czytelna i automatycznie dopasowana.
import matplotlib.dates as mdates

# Importujemy klasę `Path` z modułu `pathlib`.
# `Path` pozwala wygodnie pracować ze ścieżkami do plików i folderów.
# Jest to nowocześniejszy i czytelniejszy sposób niż zwykłe napisy ze ścieżkami.
from pathlib import Path

# Importujemy klasę `datetime`.
# Dzięki niej możemy pobrać aktualną datę i godzinę wykonania analizy.
# Ta informacja zostanie później użyta między innymi w nazwie raportu HTML.
from datetime import datetime

# Importujemy funkcję `fill` z modułu `textwrap`.
# Funkcja ta służy do zawijania długich tekstów do określonej szerokości.
# W tym programie pomaga skracać i zawijać etykiety na wykresach.
from textwrap import fill

# Importujemy `StringIO` i `BytesIO`.
# `StringIO` działa jak plik tekstowy w pamięci,
# a `BytesIO` działa jak plik binarny w pamięci.
# Dzięki temu można przechowywać tekst raportu i obrazy wykresów bez zapisywania ich od razu na dysk.
from io import StringIO, BytesIO

# Importujemy moduł `base64`.
# Base64 pozwala zamienić obraz na tekstowy zapis,
# który można później bezpośrednio wstawić do pliku HTML.
# Dzięki temu wykresy mogą być osadzone w raporcie HTML bez osobnych plików PNG.
import base64

# Importujemy `redirect_stdout` z modułu `contextlib`.
# To narzędzie pozwala przechwytywać tekst wypisywany przez `print()`.
# W tym programie komunikaty z konsoli będą jednocześnie zapisywane do raportu.
from contextlib import redirect_stdout


# Tworzymy ścieżkę do pliku wejściowego CSV.
# `Path(...)` oznacza, że pracujemy ze ścieżką jako specjalnym obiektem,
# a nie zwykłym tekstem.
# Program będzie próbował wczytać dane właśnie z tego pliku.
INPUT_PATH = Path("ewp_dsh_zakazenia_po_szczepieniu_202203020921.csv")


# Tworzymy ścieżkę do folderu, w którym zostanie zapisany wynik analizy.
# Folder będzie miał nazwę `eda_output`.
# Skrót EDA oznacza Exploratory Data Analysis,
# czyli eksploracyjną analizę danych.
OUTPUT_DIR = Path("eda_output")


# Tworzymy folder wynikowy, jeśli jeszcze nie istnieje.
# `mkdir()` służy do tworzenia katalogu.
# Parametr `exist_ok=True` oznacza, że jeśli folder już istnieje,
# program nie zgłosi błędu.
OUTPUT_DIR.mkdir(exist_ok=True)


# Pobieramy aktualną datę i godzinę wykonania analizy.
# `datetime.now()` zwraca moment uruchomienia programu.
# Zapisujemy go do zmiennej `ANALYSIS_TIME`,
# żeby później użyć tej samej wartości w kilku miejscach raportu.
ANALYSIS_TIME = datetime.now()


# Tworzymy tekstowy znacznik czasu na podstawie aktualnej daty i godziny.
# `strftime()` formatuje datę do postaci tekstowej.
# Tutaj format to: rok-miesiąc-dzień-godzina-minuta-sekunda.
# Taki zapis przydaje się w nazwie pliku,
# bo każdy raport może mieć unikalną nazwę.
STAMP = ANALYSIS_TIME.strftime("%Y-%m-%d-%H-%M-%S")


# Tworzymy pełną ścieżkę do pliku raportu HTML.
# Raport zostanie zapisany w folderze `eda_output`.
# Nazwa pliku będzie zawierać datę i godzinę,
# żeby nie nadpisywać poprzednich raportów.
REPORT_HTML = OUTPUT_DIR / f"EDA_report_{STAMP}.html"


# Tworzymy zmienną `W`, która przechowuje nazwę kolumny z liczbą zakażeń.
# Dzięki temu nie trzeba za każdym razem pisać długiej nazwy kolumny.
# Jeśli nazwa kolumny pojawia się wiele razy, wygodniej trzymać ją w jednej zmiennej.
W = "liczba_zaraportowanych_zakazonych"


# Ustawiamy styl wykresów matplotlib.
# Styl `seaborn-v0_8-whitegrid` sprawia,
# że wykresy mają jasne tło i siatkę,
# co poprawia ich czytelność.
plt.style.use("seaborn-v0_8-whitegrid")


# Tworzymy zestaw pastelowych kolorów.
# `plt.cm.Pastel1(...)` pobiera kolory z gotowej palety matplotlib.
# `np.linspace(0, 1, 9)` tworzy 9 równomiernie rozmieszczonych wartości od 0 do 1,
# dzięki czemu pobieramy 9 kolorów z palety.
PASTEL = plt.cm.Pastel1(np.linspace(0, 1, 9))


# Tworzymy drugi zestaw kolorów, bardziej wyrazistych.
# Paleta `tab10` często jest używana do wykresów z kilkoma kategoriami.
# Będzie przydatna na przykład przy wykresach liniowych z kilkoma seriami.
BRIGHT = plt.cm.tab10(np.linspace(0, 1, 10))


# Definiujemy klasę `Tee`.
# Jej zadaniem jest przekierowanie jednego tekstu do kilku miejsc naraz.
# Działa podobnie jak rozgałęźnik: jeden komunikat z `print()`
# może trafić jednocześnie do konsoli oraz do bufora tekstowego raportu.
class Tee:

    # Metoda `__init__` uruchamia się w momencie tworzenia obiektu klasy `Tee`.
    # Przyjmuje dowolną liczbę strumieni, czyli miejsc,
    # do których będzie później zapisywany tekst.
    def __init__(self, *streams):

        # Zapisujemy przekazane strumienie w obiekcie.
        # `self.streams` będzie listą miejsc,
        # do których metoda `write()` będzie wysyłać dane.
        self.streams = streams


    # Metoda `write()` odpowiada za zapis tekstu.
    # Będzie wywoływana wtedy, gdy coś zostanie wypisane przez `print()`.
    def write(self, data):

        # Przechodzimy po wszystkich strumieniach zapisanych w `self.streams`.
        # Każdy strumień to jedno miejsce, do którego chcemy wysłać tekst.
        for s in self.streams:

            # Zapisujemy ten sam tekst do aktualnego strumienia.
            # Dzięki temu tekst może jednocześnie trafić na ekran i do raportu.
            s.write(data)


    # Metoda `flush()` wymusza opróżnienie bufora zapisu.
    # Niektóre strumienie przechowują tekst chwilowo w pamięci,
    # zanim faktycznie go pokażą albo zapiszą.
    def flush(self):

        # Przechodzimy przez wszystkie strumienie.
        for s in self.streams:

            # Wymuszamy zapisanie wszystkiego,
            # co mogło czekać w buforze danego strumienia.
            s.flush()


# Definiujemy funkcję `shorten_labels`.
# Jej zadaniem jest skracanie zbyt długich etykiet,
# żeby nie psuły wyglądu wykresów.
def shorten_labels(labels, maxlen=26):

    # Tworzymy pustą listę,
    # do której będziemy dodawać skrócone albo oryginalne etykiety.
    out = []

    # Przechodzimy przez każdą etykietę z przekazanej listy `labels`.
    for x in labels:

        # Zamieniamy etykietę na tekst.
        # Dzięki temu funkcja zadziała nawet wtedy,
        # gdy etykieta była liczbą albo innym typem danych.
        s = str(x)

        # Sprawdzamy, czy długość tekstu jest mniejsza lub równa limitowi.
        # Jeśli tak, nie trzeba jej skracać.
        if len(s) <= maxlen:

            # Dodajemy oryginalną etykietę do listy wynikowej.
            out.append(s)

        # Ten blok wykona się, jeśli etykieta jest dłuższa niż dopuszczalny limit.
        else:

            # Skracamy tekst do określonej długości.
            # Odejmujemy 3 znaki, bo na końcu dodajemy `"..."`.
            # Trzy kropki informują, że tekst został ucięty.
            out.append(s[:maxlen - 3] + "...")

    # Zwracamy listę gotowych etykiet.
    # Będą one później używane na wykresach.
    return out


# Definiujemy funkcję `wrap_labels`.
# Jej zadaniem jest zawijanie długich etykiet do kilku linii.
# Dzięki temu etykiety na wykresach są bardziej czytelne.
def wrap_labels(labels, width=18):

    # Dla każdej etykiety zamieniamy ją na tekst,
    # a następnie zawijamy ją do szerokości określonej parametrem `width`.
    # Funkcja zwraca nową listę zawiniętych etykiet.
    return [fill(str(x), width=width) for x in labels]


# Definiujemy funkcję `format_date_axis`.
# Jej zadaniem jest ustawienie czytelnego formatowania dat na osi X wykresu.
# Funkcja przyjmuje obiekt osi wykresu, czyli `ax`.
def format_date_axis(ax):

    # Tworzymy lokalizator dat.
    # `AutoDateLocator` automatycznie wybiera sensowne odstępy między datami na osi.
    # `minticks=6` oznacza minimalną liczbę oznaczeń,
    # a `maxticks=10` maksymalną liczbę oznaczeń na osi.
    locator = mdates.AutoDateLocator(minticks=6, maxticks=10)

    # Przypisujemy lokalizator do osi X.
    # Dzięki temu matplotlib wie, gdzie umieszczać oznaczenia dat.
    ax.xaxis.set_major_locator(locator)

    # Ustawiamy formatter dat.
    # `ConciseDateFormatter` pokazuje daty w skróconej, czytelnej formie,
    # bez powtarzania niepotrzebnych elementów.
    ax.xaxis.set_major_formatter(mdates.ConciseDateFormatter(locator))


# Definiujemy funkcję `fig_to_base64`.
# Jej zadaniem jest zamiana wykresu matplotlib na tekst w formacie base64.
# Dzięki temu wykres można później osadzić bezpośrednio w pliku HTML.
def fig_to_base64(fig):

    # Tworzymy binarny bufor w pamięci.
    # Będzie on działał jak tymczasowy plik,
    # do którego zapiszemy obraz wykresu.
    buf = BytesIO()

    # Zapisujemy wykres do bufora jako obraz PNG.
    # `dpi=150` określa jakość obrazu.
    # `bbox_inches="tight"` przycina zbędne marginesy wokół wykresu.
    fig.savefig(buf, format="png", dpi=150, bbox_inches="tight")

    # Zamykamy wykres, żeby zwolnić pamięć.
    # To ważne, gdy program tworzy wiele wykresów.
    plt.close(fig)

    # Pobieramy bajty obrazu z bufora,
    # kodujemy je do base64,
    # a następnie zamieniamy wynik na zwykły tekst UTF-8.
    return base64.b64encode(buf.getvalue()).decode("utf-8")


# Definiujemy funkcję `barh_top`.
# Funkcja tworzy poziomy wykres słupkowy dla największych wartości z serii danych.
# Przydaje się do pokazywania rankingów, na przykład TOP województw albo TOP producentów.
def barh_top(series, n=15, title="", xlabel="", color=None):

    # Usuwamy brakujące wartości z serii.
    # Potem sortujemy dane malejąco,
    # wybieramy pierwsze `n` największych wartości,
    # a na końcu sortujemy je rosnąco,
    # żeby największy słupek znalazł się na wykresie w czytelnej pozycji.
    s = series.dropna().sort_values(ascending=False).head(n).sort_values()

    # Sprawdzamy, czy po czyszczeniu zostały jakiekolwiek dane.
    # Jeśli seria jest pusta, nie ma sensu tworzyć wykresu.
    if len(s) == 0:

        # Zwracamy `None`, czyli informację,
        # że wykres nie został utworzony.
        return None


    # Skracamy etykiety indeksu,
    # żeby bardzo długie nazwy nie rozciągały wykresu.
    labels = shorten_labels(s.index, 30)

    # Obliczamy wysokość wykresu.
    # Im więcej elementów na wykresie, tym większa wysokość.
    # `max(4, ...)` pilnuje, żeby wykres nie był niższy niż 4 cale.
    fig_h = max(4, 0.35 * len(s) + 1)

    # Tworzymy figurę i oś wykresu.
    # `fig` to cały wykres,
    # a `ax` to konkretne pole, na którym rysujemy dane.
    fig, ax = plt.subplots(figsize=(10, fig_h))

    # Tworzymy poziomy wykres słupkowy.
    # `labels` to podpisy kategorii,
    # `s.values` to wartości liczbowe,
    # a `color` pozwala ustawić kolor słupków.
    ax.barh(labels, s.values, color=color)

    # Ustawiamy tytuł wykresu.
    ax.set_title(title)

    # Ustawiamy podpis osi X.
    # Na osi X znajdują się wartości liczbowe.
    ax.set_xlabel(xlabel)

    # Automatycznie dopasowujemy układ wykresu,
    # żeby etykiety, tytuły i osie nie nachodziły na siebie.
    fig.tight_layout()

    # Zwracamy gotowy wykres.
    # Później zostanie on zamieniony na base64 i dodany do raportu HTML.
    return fig


# Definiujemy funkcję `pie_with_legend`.
# Funkcja tworzy wykres kołowy albo donut,
# czyli wykres kołowy z pustym środkiem.
# Przydaje się do pokazywania udziałów procentowych kategorii.
def pie_with_legend(series, top_n=6, title="", donut=True, colors=None):

    # Usuwamy braki danych i sortujemy wartości malejąco.
    # Dzięki temu największe kategorie będą pokazane jako pierwsze.
    s = series.dropna().sort_values(ascending=False)

    # Jeśli seria jest pusta, nie tworzymy wykresu.
    if len(s) == 0:

        # Zwracamy `None`, bo nie ma danych do pokazania.
        return None

    # Wybieramy największe `top_n` kategorii.
    # `.copy()` tworzy kopię, żeby można było bezpiecznie dodać kategorię "Inne".
    head = s.head(top_n).copy()

    # Sumujemy wszystkie pozostałe kategorie,
    # które nie zmieściły się w pierwszych `top_n`.
    rest = s.iloc[top_n:].sum()

    # Jeśli suma pozostałych kategorii jest większa od zera,
    # dodajemy je jako jedną zbiorczą kategorię "Inne".
    if rest > 0:

        # Dodajemy kategorię "Inne" do serii danych.
        head.loc["Inne"] = rest


    # Skracamy etykiety,
    # a następnie zawijamy je do kilku linii,
    # żeby legenda wykresu była bardziej czytelna.
    labels = wrap_labels(shorten_labels(head.index, 22), width=18)

    # Tworzymy figurę i oś wykresu.
    fig, ax = plt.subplots(figsize=(9, 6))


    # Definiujemy funkcję pomocniczą `autopact_hide_small`.
    # Ta funkcja decyduje, czy pokazać procent na kawałku wykresu.
    # Jeśli udział jest mniejszy niż 3%, napis zostanie ukryty,
    # żeby wykres nie był przeładowany małymi opisami.
    def autopact_hide_small(pct):

        # Zwracamy tekst z procentem tylko wtedy,
        # gdy udział kategorii wynosi co najmniej 3%.
        return f"{pct:.1f}%" if pct >= 3 else ""


    # Sprawdzamy, czy wykres ma być typu donut.
    # Donut to wykres kołowy z dziurą w środku.
    if donut:

        # Ustawiamy parametry kawałków wykresu.
        # `width=0.38` tworzy pusty środek,
        # a `edgecolor="white"` dodaje białe granice między fragmentami.
        wedgeprops = dict(width=0.38, edgecolor="white")

    # Jeśli `donut` jest fałszywe,
    # robimy zwykły wykres kołowy.
    else:

        # Ustawiamy tylko białe krawędzie między fragmentami wykresu.
        wedgeprops = dict(edgecolor="white")


    # Tworzymy wykres kołowy.
    # `head.values` to wartości liczbowe kategorii.
    # `autopct` określa, jak mają być pokazywane procenty.
    # `startangle=90` obraca wykres,
    # żeby zaczynał się od góry.
    # `colors` pozwala użyć własnej palety kolorów.
    # `pctdistance=0.78` ustawia odległość procentów od środka wykresu.
    # `wedgeprops` określa wygląd kawałków wykresu.
    wedges, _, autotexts = ax.pie(
        head.values,
        autopct=autopact_hide_small,
        startangle=90,
        colors=colors,
        pctdistance=0.78,
        wedgeprops=wedgeprops
    )


    # Przechodzimy po wszystkich tekstach procentowych na wykresie.
    for text in autotexts:

        # Ustawiamy rozmiar tekstu procentowego.
        text.set_fontsize(10)

        # Ustawiamy kolor tekstu procentowego na czarny,
        # żeby był czytelny na jasnych kolorach wykresu.
        text.set_color("black")


    # Dodajemy legendę do wykresu.
    # Legenda pokazuje, który kolor odpowiada której kategorii.
    ax.legend(
        wedges,
        labels,
        loc="center left",
        bbox_to_anchor=(1.0, 0.5),
        frameon=False
    )


    # Ustawiamy tytuł wykresu.
    ax.set_title(title)

    # Dopasowujemy układ wykresu,
    # żeby legenda i tytuł nie nachodziły na siebie.
    fig.tight_layout()

    # Zwracamy gotowy wykres.
    return fig


# Definiujemy główną funkcję `run_eda`.
# To w niej wykonywana jest właściwa analiza danych:
# wczytanie CSV, czyszczenie, statystyki, wykresy i przygotowanie wyników.
def run_eda():

    # Tworzymy bufor tekstowy w pamięci.
    # Będziemy do niego zapisywać komunikaty wypisywane przez `print()`,
    # żeby później umieścić je w raporcie HTML.
    text_buffer = StringIO()

    # Tworzymy pustą listę na obrazy wykresów.
    # Każdy element tej listy będzie zawierał tytuł wykresu
    # oraz obraz wykresu zakodowany jako base64.
    images = []


    # Przekierowujemy standardowe wyjście programu.
    # Dzięki `Tee(sys.stdout, text_buffer)` wszystko, co wypisze `print()`,
    # trafi jednocześnie na ekran oraz do bufora tekstowego.
    with redirect_stdout(Tee(sys.stdout, text_buffer)):

        # Wypisujemy linię oddzielającą początek raportu.
        print("=" * 80)

        # Wypisujemy główny tytuł raportu.
        print("RAPORT EDA -COVID: ZAKAŻENIA PO SZCZEPIENIU")

        # Wypisujemy pełną ścieżkę do pliku wejściowego.
        # `.resolve()` pokazuje bezwzględną ścieżkę do pliku.
        print("Plik wejściowy:", INPUT_PATH.resolve())


        # Wypisujemy datę i godzinę wykonania analizy.
        # Używamy wcześniej zapisanej zmiennej `ANALYSIS_TIME`.
        print("Data i godzina wykonania analizy:", ANALYSIS_TIME.strftime("%Y-%m-%d-%H-%M-%S"))

        # Wypisujemy kolejną linię oddzielającą.
        print("=" * 80)


        # Rozpoczynamy blok `try`.
        # Program najpierw spróbuje wczytać plik w kodowaniu `cp1250`,
        # które często występuje w polskich plikach CSV z systemów Windows.
        try:

            # Wczytujemy plik CSV do DataFrame.
            # `encoding="cp1250"` oznacza kodowanie znaków.
            # `low_memory=False` zmniejsza ryzyko problemów z mieszanymi typami danych
            # podczas wczytywania dużych plików.
            df = pd.read_csv(INPUT_PATH, encoding="cp1250", low_memory=False)

            # Zapisujemy informację, jakie kodowanie zostało użyte.
            used_encoding = "cp1250"

        # Ten blok wykona się, jeśli pliku nie da się odczytać w kodowaniu `cp1250`.
        except UnicodeDecodeError:

            # Wtedy próbujemy wczytać plik ponownie,
            # tym razem w kodowaniu `utf-8`.
            df = pd.read_csv(INPUT_PATH, encoding="utf-8", low_memory=False)

            # Zapisujemy informację, że użyte zostało kodowanie UTF-8.
            used_encoding = "utf-8"


        # Wypisujemy nagłówek sekcji dotyczącej wczytania danych.
        print("\n=== WCZYTANIE ===")

        # Pokazujemy, które kodowanie zadziałało przy wczytywaniu pliku.
        print("Użyte kodowanie:", used_encoding)

        # Pokazujemy rozmiar tabeli.
        # `df.shape` zwraca krotkę: liczba wierszy i liczba kolumn.
        print("Rozmiar (wiersz, kolumny): ", df.shape)

        # Pokazujemy listę nazw kolumn w pliku.
        # `.tolist()` zamienia indeks kolumn pandas na zwykłą listę Pythona.
        print("Kolumny:", df.columns.tolist())

        # Pokazujemy pierwsze 5 wierszy danych.
        # `df.head()` pozwala szybko zobaczyć, jak wygląda początek tabeli.
        print("\nPierwsze 5 wierszy:\n", df.head())


        # Sprawdzamy, czy w danych istnieje kolumna `data_rap_zakazenia`.
        # Jeśli tak, będziemy mogli analizować dane w czasie.
        if "data_rap_zakazenia" in df.columns:

            # Zamieniamy kolumnę z datą na typ daty pandas.
            # `errors="coerce"` oznacza, że błędne daty zostaną zamienione na `NaT`,
            # czyli brak daty.
            df["data_rap_zakazenia"] = pd.to_datetime(df["data_rap_zakazenia"], errors="coerce")

            # Tworzymy nową kolumnę `miesiac`.
            # Najpierw zamieniamy datę na okres miesięczny przez `.dt.to_period("M")`,
            # a potem z powrotem na timestamp, czyli datę reprezentującą początek miesiąca.
            # Dzięki temu można później grupować dane miesiącami.
            df["miesiac"] = df["data_rap_zakazenia"].dt.to_period("M").dt.to_timestamp()


        # Sprawdzamy, czy istnieje kolumna przechowywana w zmiennej `W`.
        # Jest to kolumna z liczbą zaraportowanych zakażonych.
        if W in df.columns:

            # Zamieniamy tę kolumnę na dane liczbowe.
            # Błędne wartości zamieniamy na `NaN`,
            # a potem `.fillna(0)` zastępuje braki zerem.
            df[W] = pd.to_numeric(df[W], errors="coerce").fillna(0)

            # Liczymy łączną liczbę zakażeń jako sumę wartości w tej kolumnie.
            # `float(...)` zamienia wynik na liczbę zmiennoprzecinkową.
            total_cases = float(df[W].sum())

        # Jeśli kolumna `W` nie istnieje,
        # używamy liczby wierszy jako awaryjnego odpowiednika liczby przypadków.
        else:

            # `len(df)` zwraca liczbę rekordów w tabeli.
            total_cases = float(len(df))


        # Jeśli istnieje kolumna `producent`,
        # tworzymy jej oczyszczoną wersję `producent2`.
        if "producent" in df.columns:

            # Braki danych w kolumnie producent zastępujemy tekstem `"brak informacji"`.
            # Dzięki temu brakujące wartości też będą widoczne w grupowaniu.
            df["producent2"] = df["producent"].fillna("brak informacji")


        # Jeśli istnieje kolumna `dawka_ost`,
        # tworzymy nową kolumnę `dawka2`.
        if "dawka_ost" in df.columns:

            # Braki danych o dawce zastępujemy tekstem `"brak informacji"`.
            df["dawka2"] = df["dawka_ost"].fillna("brak informacji")


        # Jeśli istnieje kolumna `plec`,
        # tworzymy nową kolumnę `plec2`.
        if "plec" in df.columns:

            # Braki danych w kolumnie płci zastępujemy tekstem `"nieznana"`.
            df["plec2"] = df["plec"].fillna("nieznana")


        # Tworzymy słownik mapujący kody TERYT województw na ich nazwy.
        # Kluczem jest kod liczbowy województwa,
        # a wartością jest nazwa województwa.
        woj_map = {
            2: "dolnośląskie",
            4: "kujawsko-pomorskie",
            6: "lubelskie",
            8: "lubuskie",
            10: "łódzkie",
            12: "małopolskie",
            14: "mazowieckie",
            16: "opolskie",
            18: "podkarpackie",
            20: "podlaskie",
            22: "pomorskie",
            24: "śląskie",
            26: "świętokrzyskie",
            28: "warmińsko-mazurskie",
            30: "wielkopolskie",
            32: "zachodniopomorskie"
        }


        # Sprawdzamy, czy w danych istnieje kolumna z kodem województwa.
        if "teryt_woj" in df.columns:

            # Zamieniamy kolumnę `teryt_woj` na liczby.
            # Błędne wartości zamieniamy na braki danych.
            # Typ `"Int64"` to specjalny typ całkowity pandas,
            # który potrafi obsługiwać również brakujące wartości.
            df["woj"] = pd.to_numeric(df["teryt_woj"], errors="coerce").astype("Int64")

            # Tworzymy kolumnę `woj_nazwa`,
            # w której kody województw zostają zamienione na nazwy.
            # `.map(woj_map)` używa wcześniej przygotowanego słownika.
            df["woj_nazwa"] = df["woj"].map(woj_map)


        # Wypisujemy nagłówek sekcji z podstawowymi informacjami.
        print("\n=== PODSTAWOWE INFO ===")

        # Wypisujemy łączną liczbę zakażeń.
        # `int(total_cases)` pokazuje wynik bez części dziesiętnej.
        print("Łączna liczba zakażeń (suma wag):", int(total_cases))


        # Jeśli istnieje kolumna daty,
        # pokazujemy zakres dat w danych.
        if "data_rap_zakazenia" in df.columns:

            # `.min()` znajduje najwcześniejszą datę,
            # a `.max()` najpóźniejszą datę w kolumnie.
            print("Zakres dat:", df["data_rap_zakazenia"].min(), "->", df["data_rap_zakazenia"].max())


        # Liczymy liczbę braków danych w każdej kolumnie.
        # `df.isna()` tworzy tabelę True/False,
        # gdzie True oznacza brak danych.
        # `.sum()` zlicza wartości True w każdej kolumnie.
        missing = df.isna().sum()


        # Liczymy procent braków danych w każdej kolumnie.
        # Dzielimy liczbę braków przez liczbę wszystkich wierszy
        # i mnożymy przez 100.
        # `.round(2)` zaokrągla wynik do dwóch miejsc po przecinku.
        missing_pct = (missing / len(df) * 100).round(2)


        # Tworzymy tabelę z liczbą braków i procentem braków.
        # Następnie sortujemy ją malejąco według liczby braków.
        missing_table = (
            pd.DataFrame({"braki": missing, "braki_%": missing_pct})
            .sort_values("braki", ascending=False)
        )


        # Wypisujemy nagłówek sekcji braków danych.
        print("\n=== BRAKI DANYCH (TOP 20) ===")

        # Pokazujemy 20 kolumn z największą liczbą braków.
        print(missing_table.head(20))


        # Przygotowujemy dane do wykresu braków danych.
        # Bierzemy TOP 20 kolumn,
        # a potem odwracamy kolejność przez `.iloc[::-1]`,
        # żeby wykres poziomy był czytelniejszy.
        top = missing_table.head(20).iloc[::-1]


        # Tworzymy figurę i oś dla wykresu braków danych.
        fig, ax = plt.subplots(figsize=(10, 6))


        # Tworzymy poziomy wykres słupkowy z procentem braków danych.
        # Etykiety kolumn są skracane do maksymalnie 32 znaków.
        ax.barh(shorten_labels(top.index, 32), top["braki_%"].values, color=PASTEL[0])


        # Ustawiamy tytuł wykresu.
        ax.set_title("TOP 20 kolumn wg % braków")

        # Ustawiamy podpis osi X.
        ax.set_xlabel("% braków")

        # Dopasowujemy elementy wykresu.
        fig.tight_layout()

        # Zamieniamy wykres na base64 i dodajemy go do listy obrazów raportu.
        images.append(("TOP 20 kolumn wg % braków", fig_to_base64(fig)))


        # Sprawdzamy, czy mamy jednocześnie kolumnę daty i kolumnę liczby zakażeń.
        # Jeśli tak, możemy zrobić analizę dzienną.
        if "data_rap_zakazenia" in df.columns and W in df.columns:


            # Grupujemy dane według daty raportowania zakażenia.
            # Dla każdej daty sumujemy liczbę zakażeń.
            # `.sort_index()` ustawia daty w kolejności chronologicznej.
            daily = df.groupby("data_rap_zakazenia")[W].sum().sort_index()


            # Liczymy 7-dniową średnią kroczącą.
            # `.rolling(7)` bierze okno 7 kolejnych dni,
            # a `.mean()` liczy średnią dla tego okna.
            # Średnia krocząca wygładza dzienne wahania.
            roll7 = daily.rolling(7).mean()


            # Wypisujemy nagłówek sekcji dotyczącej szczytu dziennego.
            print("\n=== SZCZYT DZIENNY ===")

            # `daily.idxmax()` zwraca datę z największą liczbą zakażeń.
            # `daily.max()` zwraca największą dzienną liczbę zakażeń.
            print("Data szczytu:", daily.idxmax(), "| Liczba:", int(daily.max()))


            # Tworzymy wykres dziennych zakażeń.
            fig, ax = plt.subplots(figsize=(12, 5))


            # Rysujemy linię z dziennymi wartościami zakażeń.
            # `linewidth=1.0` ustawia grubość linii,
            # `color=BRIGHT[3]` wybiera kolor,
            # a `label="Dziennie"` ustawia opis serii do legendy.
            ax.plot(daily.index, daily.values, linewidth=1.0, color=BRIGHT[3], label="Dziennie")


            # Rysujemy drugą linię: 7-dniową średnią kroczącą.
            # Grubsza linia pomaga odróżnić średnią od wartości dziennych.
            ax.plot(roll7.index, roll7.values, linewidth=2.5, color=BRIGHT[0], label="Średnia 7d")


            # Formatujemy oś X z datami,
            # żeby daty były pokazane w czytelnej formie.
            format_date_axis(ax)


            # Ustawiamy tytuł wykresu.
            ax.set_title("Zakażenia dzienne + 7-dniowa średnia")

            # Ustawiamy podpis osi X.
            ax.set_xlabel("Data")

            # Ustawiamy podpis osi Y.
            ax.set_ylabel("Liczba zakażeń")


            # Dodajemy legendę bez ramki.
            ax.legend(frameon=False)


            # Dopasowujemy wykres.
            fig.tight_layout()

            # Dodajemy wykres do listy obrazów raportu.
            images.append(("Zakażenia dzienne + 7-dniowa średnia", fig_to_base64(fig)))


        # Sprawdzamy, czy istnieje kolumna miesiąca i kolumna liczby zakażeń.
        # Jeśli tak, możemy wykonać analizę miesięczną.
        if "miesiac" in df.columns and W in df.columns:

            # Grupujemy dane według miesiąca
            # i sumujemy liczbę zakażeń w każdym miesiącu.
            monthly = df.groupby("miesiac")[W].sum().sort_index()


            # Wypisujemy nagłówek sekcji miesięcznej.
            print("\n=== MIESIĘCZNA SUMY (TOP 10) ===")

            # Pokazujemy 10 miesięcy z największą liczbą zakażeń.
            print(monthly.sort_values(ascending=False).head(10))


            # Tworzymy wykres miesięcznej liczby zakażeń.
            fig, ax = plt.subplots(figsize=(12, 5))

            # Rysujemy linię trendu miesięcznego.
            ax.plot(monthly.index, monthly.values, linewidth=3.0, color=PASTEL[1])

            # Formatujemy oś dat.
            format_date_axis(ax)

            # Ustawiamy tytuł wykresu.
            ax.set_title("Zakażenia miesięczne")

            # Ustawiamy podpis osi Y.
            ax.set_ylabel("Liczba zakażeń")

            # Ustawiamy podpis osi X.
            ax.set_xlabel("Miesiąc")


            # Dopasowujemy elementy wykresu.
            fig.tight_layout()

            # Dodajemy wykres do raportu.
            images.append(("Zakażenia miesięczne", fig_to_base64(fig)))


        # Sprawdzamy, czy istnieje oczyszczona kolumna płci
        # oraz kolumna z liczbą zakażeń.
        if "plec2" in df.columns and W in df.columns:


            # Grupujemy dane według płci.
            # Dla każdej płci sumujemy liczbę zakażeń.
            # Wyniki sortujemy malejąco.
            sex = df.groupby("plec2")[W].sum().sort_values(ascending=False)


            # Wypisujemy nagłówek sekcji płci.
            print("\n=== PŁEĆ (udział %) ===")

            # Liczymy procentowy udział każdej płci w ogólnej liczbie zakażeń.
            # Dzielimy wartości przez `total_cases`,
            # mnożymy przez 100 i zaokrąglamy do dwóch miejsc.
            print((sex / total_cases * 100).round(2).rename("procent_%"))


            # Tworzymy wykres donut pokazujący zakażenia według płci.
            fig = pie_with_legend(
                sex,
                top_n=5,
                title="zakażenia wg płci (donut)",
                donut=True,
                colors=BRIGHT[:7]
                )


            # Sprawdzamy, czy wykres został faktycznie utworzony.
            if fig is not None:

                # Jeśli wykres istnieje, zamieniamy go na base64
                # i dodajemy do listy obrazów raportu.
                images.append(("Zakażenia wg płci (donut)", fig_to_base64(fig)))


        # Sprawdzamy, czy istnieje kolumna kategorii wieku
        # oraz kolumna z liczbą zakażeń.
        if "kat_wiek" in df.columns and W in df.columns:


            # Grupujemy dane według kategorii wieku.
            # Dla każdej kategorii sumujemy liczbę zakażeń.
            # Wyniki sortujemy od największej wartości.
            age_cat = df.groupby("kat_wiek")[W].sum().sort_values(ascending=False)


            # Wypisujemy nagłówek sekcji kategorii wieku.
            print("\n=== KATEGORIA WIEKU (TOP 10) ===")

            # Pokazujemy 10 kategorii wieku z największą liczbą zakażeń.
            # `.astype(int)` pokazuje wartości bez części dziesiętnej.
            print(age_cat.head(10).astype(int))


            # Tworzymy poziomy wykres słupkowy TOP 15 kategorii wieku.
            fig = barh_top(
                age_cat,
                n=15,
                title="Zakażenia wg kategorii wieku (TOP 15)",
                xlabel="Liczba zakażeń",
                color=PASTEL[2]
            )


            # Jeśli wykres został utworzony,
            # dodajemy go do raportu.
            if fig is not None:

                images.append(("Zakażenia wg kategorii wieku (TOP 15)", fig_to_base64(fig)))


        # Sprawdzamy, czy istnieje kolumna `wiek`.
        # Jeśli tak, możemy policzyć statystyki wieku i zrobić wykresy.
        if "wiek" in df.columns:

            # Zamieniamy kolumnę `wiek` na wartości liczbowe.
            # Błędne wartości zamieniamy na braki danych,
            # a potem `.dropna()` usuwa te braki.
            age_num = pd.to_numeric(df["wiek"], errors="coerce").dropna()


            # Wypisujemy nagłówek sekcji wieku.
            print("\n=== WIEK (statystyki) ===")

            # Sprawdzamy, czy po czyszczeniu zostały jakiekolwiek wartości wieku.
            if len(age_num) > 0:

                # `.describe()` pokazuje podstawowe statystyki:
                # liczbę wartości, średnią, odchylenie standardowe,
                # minimum, kwartyle i maksimum.
                print(age_num.describe())

                # Liczymy, ile wartości wieku jest podejrzanych,
                # czyli mniejszych niż 0 albo większych niż 110.
                print("Ile <0 lub >110:", int(((age_num < 0) | (age_num > 110)).sum()))


                # Tworzymy histogram wieku.
                fig, ax = plt.subplots(figsize=(10, 5))


                # Rysujemy histogram.
                # `bins=40` oznacza podział danych na 40 przedziałów.
                # `edgecolor="black"` dodaje czarne krawędzie słupków.
                # `alpha=0.9` ustawia lekką przezroczystość.
                ax.hist(age_num, bins=40, edgecolor="black", alpha=0.9, color=PASTEL[3])

                # Ustawiamy tytuł histogramu.
                ax.set_title("Histogram wieku")

                # Ustawiamy podpis osi X.
                ax.set_xlabel("Wiek")

                # Ustawiamy podpis osi Y.
                ax.set_ylabel("Liczba rekordów")

                # Dopasowujemy układ wykresu.
                fig.tight_layout()

                # Dodajemy histogram do raportu.
                images.append(("Histogram wieku", fig_to_base64(fig)))


                # Tworzymy drugi wykres dla wieku, tym razem boxplot.
                fig, ax = plt.subplots(figsize=(6, 4))

                # Boxplot pokazuje rozkład danych:
                # medianę, kwartyle oraz wartości odstające.
                # `patch_artist=True` pozwala kolorować pudełko wykresu.
                bp = ax.boxplot(age_num.values, vert=True, patch_artist=True)


                # Przechodzimy przez elementy pudełka boxplotu.
                for box in bp["boxes"]:

                    # Ustawiamy kolor wypełnienia pudełka.
                    box.set_facecolor(PASTEL[4])


                # Ustawiamy tytuł wykresu.
                ax.set_title("Boxplot wieku")

                # Ustawiamy podpis osi Y.
                ax.set_ylabel("Wiek")

                # Dopasowujemy układ wykresu.
                fig.tight_layout()

                # Dodajemy boxplot wieku do raportu.
                images.append(("Boxplot wieku", fig_to_base64(fig)))


            # Ten blok wykona się, jeśli po czyszczeniu nie ma żadnych danych wieku.
            else:

                # Wypisujemy informację, że analiza wieku została pominięta.
                print("[POMINIĘTO] brak danych w 'wiek'")


        # Sprawdzamy, czy mamy oczyszczoną kolumnę producenta
        # oraz kolumnę z liczbą zakażeń.
        if "producent2" in df.columns and W in df.columns:

            # Grupujemy dane według producenta szczepionki.
            # Dla każdego producenta sumujemy liczbę zakażeń.
            prod = df.groupby("producent2")[W].sum().sort_values(ascending=False)


            # Usuwamy kategorię `"brak informacji"` z analizy znanych producentów.
            # `errors="ignore"` oznacza, że jeśli tej kategorii nie ma,
            # pandas nie zgłosi błędu.
            prod_known = prod.drop(index=["brak informacji"], errors="ignore")


            # Wypisujemy nagłówek sekcji producentów.
            print("\n=== PRODUCENT (ZNANI) TOP 10 ===")

            # Pokazujemy 10 producentów z największą liczbą zakażeń.
            print(prod_known.head(10))


            # Tworzymy wykres słupkowy dla producentów.
            fig = barh_top(
                prod_known,
                n=10,
                title="Zakażenia wg producenta (bez brak informacji)",
                xlabel="Liczba zakażeń",
                color=PASTEL[2]
            )


            # Jeśli wykres powstał,
            # dodajemy go do raportu.
            if fig is not None:

                images.append(("Zakażenia wg producenta (bez brak informacji)", fig_to_base64(fig)))


        # Sprawdzamy, czy mamy oczyszczoną kolumnę dawki
        # oraz kolumnę z liczbą zakażeń.
        if "dawka2" in df.columns and W in df.columns:


            # Grupujemy dane według ostatniej dawki.
            # Dla każdej kategorii dawki sumujemy liczbę zakażeń.
            dose = df.groupby("dawka2")[W].sum().sort_values(ascending=False)

            # Wypisujemy nagłówek sekcji dawki.
            print("\n=== DAWKA (udział %) ===")


            # Liczymy procentowy udział każdej kategorii dawki.
            print((dose / total_cases * 100).round(2).rename("procent_%"))


            # Tworzymy wykres donut dla zakażeń według dawki.
            # Uwaga: w tytule jest literówka `"dount"`,
            # ale nie wpływa ona na działanie programu.
            fig = pie_with_legend(
                dose,
                top_n=6,
                title="Zakażenia wg dawki (dount)",
                donut=True,
                colors=BRIGHT[:7]
            )

            # Jeśli wykres został utworzony,
            # dodajemy go do raportu.
            if fig is not None:

                images.append(("Zakażenia wg dawki (dount)", fig_to_base64(fig)))


        # Sprawdzamy, czy mamy nazwę województwa
        # oraz kolumnę z liczbą zakażeń.
        if "woj_nazwa" in df.columns and W in df.columns:

            # Grupujemy dane według województwa.
            # Dla każdego województwa sumujemy liczbę zakażeń.
            woj = df.groupby("woj_nazwa")[W].sum().sort_values(ascending=False)

            # Wypisujemy nagłówek sekcji województw.
            print("\n=== WOJEWÓDZTWA TOP 10 ===")

            # Pokazujemy 10 województw z największą liczbą zakażeń.
            print(woj.head(10))


            # Tworzymy poziomy wykres słupkowy TOP 10 województw.
            fig = barh_top(
                woj,
                n=10,
                title="Top 10 województw wg zakażeń",
                xlabel="Liczba zakażeń",
                color=PASTEL[3]
            )


            # Jeśli wykres został poprawnie utworzony,
            # dodajemy go do raportu.
            if fig is not None:

                images.append(("Top 10 województw wg zakażeń", fig_to_base64(fig)))


        # Sprawdzamy, czy mamy dane potrzebne do trendu miesięcznego województw:
        # nazwę województwa, miesiąc oraz liczbę zakażeń.
        if "woj_nazwa" in df.columns and "miesiac" in df.columns and W in df.columns:


            # Liczymy łączną liczbę zakażeń dla każdego województwa.
            woj_total = df.groupby("woj_nazwa")[W].sum().sort_values(ascending=False)

            # Wybieramy nazwy 5 województw z największą liczbą zakażeń.
            top5 = woj_total.head(5).index.tolist()


            # Tworzymy tabelę przestawną dla trendu miesięcznego.
            # Najpierw zostawiamy tylko województwa z TOP 5.
            # Potem grupujemy dane według miesiąca i województwa.
            # Następnie sumujemy liczbę zakażeń.
            # `.unstack(fill_value=0)` zamienia województwa na osobne kolumny.
            # Brakujące wartości wypełniamy zerem.
            # `.sort_index()` sortuje miesiące chronologicznie.
            pivot = (
                df[df["woj_nazwa"].isin(top5)]
                .groupby(["miesiac", "woj_nazwa"])[W]
                .sum()
                .unstack(fill_value=0)
                .sort_index()
            )


            # Tworzymy wykres liniowy dla trendów wojewódzkich.
            fig, ax = plt.subplots(figsize=(12, 6))


            # Przechodzimy po kolumnach tabeli przestawnej.
            # Każda kolumna to jedno województwo.
            for i, col in enumerate(pivot.columns):

                # Rysujemy linię trendu miesięcznego dla danego województwa.
                # Kolor wybieramy z palety `BRIGHT`,
                # używając reszty z dzielenia, żeby nie wyjść poza listę kolorów.
                ax.plot(
                    pivot.index,
                    pivot[col].values,
                    linewidth=2.5,
                    label=str(col),
                    color=BRIGHT[i % len(BRIGHT)]
                )


            # Formatujemy oś X z datami.
            format_date_axis(ax)

            # Dodajemy legendę w lewym górnym rogu.
            ax.legend(loc="upper left", frameon=False)

            # Ustawiamy tytuł wykresu.
            ax.set_title("Top 5 województw - trend miesięczny")

            # Ustawiamy podpis osi X.
            ax.set_xlabel("Miesiąc")

            # Ustawiamy podpis osi Y.
            ax.set_ylabel("Liczba zakażeń")


            # Dopasowujemy układ wykresu.
            fig.tight_layout()

            # Dodajemy wykres do listy obrazów raportu.
            images.append(("Top 5 województw - trend miesięczny", fig_to_base64(fig)))


        # Wypisujemy linię oddzielającą końcowe podsumowanie.
        print("\n" + "=" * 80)

        # Wypisujemy nagłówek podsumowania.
        print("PODSUMOWANIE KLUCZOWYCH ELEMENTÓW")

        # Informujemy, że wyniki są liczone jako suma kolumny wagowej,
        # a nie jako sama liczba wierszy.
        print("1. Waga danych:", W, "-> wyniki liczymy jako sumę tej kolumny, nie liczbę wierszy")

        # Informujemy, że dużym ograniczeniem analizy są braki danych.
        print("2. Największe ograniczenie Braki danych")

        # Wyjaśniamy sens trendu dziennego i średniej 7-dniowej.
        # Średnia krocząca pomaga zmniejszyć szum dzienny w raportowaniu.
        print("3. Trend dzienny + 7 dniowa średnia krocząca ma pokazać fale i redukować szum raporotwania")

        # Wypisujemy główne obszary analizy rozkładów.
        print("4. Rozkłady: płeć, wiek, dawki, geografia")

        # Wypisujemy końcową linię oddzielającą.
        print("=" * 80)


    # Funkcja zwraca dwie rzeczy:
    # tekst raportu zapisany w buforze `text_buffer`
    # oraz listę wykresów zakodowanych jako base64.
    return text_buffer.getvalue(), images


# Uruchamiamy funkcję `run_eda`.
# Wynik tekstowy zapisujemy do zmiennej `text`,
# a listę obrazów wykresów do zmiennej `images`.
text, images = run_eda()


# Tworzymy pustą listę `html_parts`.
# Będziemy do niej dodawać kolejne fragmenty kodu HTML.
# Na końcu wszystkie fragmenty zostaną połączone w jeden plik HTML.
html_parts = []


# Dodajemy początek dokumentu HTML.
html_parts.append("<html>")

# Dodajemy sekcję `<head>`,
# która zawiera informacje techniczne o stronie.
html_parts.append("<head>")

# Ustawiamy kodowanie znaków na UTF-8.
# Dzięki temu polskie znaki powinny wyświetlać się poprawnie.
html_parts.append("<meta charset='utf-8'>")

# Ustawiamy tytuł strony HTML.
# Ten tytuł może być widoczny na karcie przeglądarki.
html_parts.append("<title>EDA report</title>")


# Dodajemy style CSS do raportu HTML.
# CSS odpowiada za wygląd strony:
# czcionki, marginesy, kolory, obramowania i odstępy.
html_parts.append("""
<style>
body {
    font-family: Arial, sans-serif;
    margin: 30px;
    line-height: 1.45;
}
pre {
    white-space: pre-wrap;
    font-family: Consolas, monospace;
    background: #f7f7f7;
    border: 1px solid #ddd;
    padding: 14px;
    border-radius: 8px;
}
img {
    max-width: 100%;
    height: auto;
    border: 1px solid #ddd;
    margin-bottom: 24px;
}
h1, h2, h3 {
    color: #222;
}
hr {
    margin: 28px 0;
}
</style>
""")


# Zamykamy sekcję `<head>`.
html_parts.append("</head>")

# Otwieramy sekcję `<body>`,
# czyli właściwą widoczną treść strony.
html_parts.append("<body>")


# Dodajemy główny nagłówek raportu.
html_parts.append("<h1>EDA report</h1>")

# Dodajemy akapit z datą i godziną wykonania analizy.
# Używamy f-stringa, żeby wstawić sformatowaną datę do tekstu HTML.
html_parts.append(f"<p><b>Data i godzina:</b> {ANALYSIS_TIME.strftime('%Y-%m-%d %H:%M:%S')}</p>")

# Dodajemy akapit z pełną ścieżką do analizowanego pliku.
# `html.escape()` zabezpiecza tekst,
# żeby przypadkowe znaki specjalne nie popsuły HTML-a.
html_parts.append(f"<p><b>Plik:</b> {html.escape(str(INPUT_PATH.resolve()))}</p>")


# Dodajemy poziomą linię oddzielającą sekcje raportu.
html_parts.append("<hr>")


# Dodajemy nagłówek sekcji tekstowej.
html_parts.append("<h2>Wyniki tekstowe</h2>")

# Otwieramy znacznik `<pre>`.
# `<pre>` zachowuje układ tekstu, spacje i nowe linie,
# dzięki czemu wyniki z konsoli wyglądają w raporcie podobnie jak w terminalu.
html_parts.append("<pre>")

# Dodajemy tekst raportu.
# Używamy `html.escape(text)`,
# żeby bezpiecznie umieścić tekst w HTML-u.
html_parts.append(html.escape(text))

# Zamykamy znacznik `<pre>`.
html_parts.append("</pre>")


# Dodajemy kolejną linię oddzielającą.
html_parts.append("<hr>")


# Dodajemy nagłówek sekcji z wykresami.
html_parts.append("<h2>Wykresy</h2>")


# Przechodzimy przez wszystkie wykresy zapisane w liście `images`.
# Każdy element listy zawiera tytuł wykresu oraz obraz zakodowany jako base64.
for title, b64 in images:

    # Dodajemy nagłówek z tytułem konkretnego wykresu.
    # `html.escape(title)` zabezpiecza tytuł przed problemami w HTML.
    html_parts.append(f"<h3>{html.escape(title)}</h3>")

    # Dodajemy obraz wykresu bezpośrednio do HTML-a.
    # `src='data:image/png;base64,...'` oznacza,
    # że obraz nie jest osobnym plikiem,
    # tylko został wstawiony do HTML jako tekst base64.
    # `alt` to tekst alternatywny obrazka.
    html_parts.append(
        f"<img src='data:image/png;base64,{b64}' alt='{html.escape(title)}'>"
    )


# Zamykamy sekcję `<body>`.
html_parts.append("</body></html>")


# Zapisujemy gotowy raport HTML do pliku.
# `"\n".join(html_parts)` łączy wszystkie fragmenty HTML-a w jeden tekst,
# dodając między nimi znaki nowej linii.
# `encoding="utf-8"` zapewnia poprawny zapis polskich znaków.
REPORT_HTML.write_text("\n".join(html_parts), encoding="utf-8")


# Wypisujemy końcowy komunikat informujący,
# że raport został zapisany.
# `.resolve()` pokazuje pełną ścieżkę do utworzonego pliku HTML.
print(f"\nGotowe - plik z ANALIZĄ EDA COVID zapisany: {REPORT_HTML.resolve()}")