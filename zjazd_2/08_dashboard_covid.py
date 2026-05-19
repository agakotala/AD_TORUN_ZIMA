# Importujemy `Any` z modułu `typing`.
# `Any` oznacza "dowolny typ danych".
# Używa się go głównie przy podpowiedziach typów,
# kiedy funkcja może przyjąć albo zwrócić różne rodzaje wartości.
from typing import Any


# Importujemy bibliotekę `pandas` i nadajemy jej skróconą nazwę `pd`.
# Pandas służy do pracy z danymi tabelarycznymi,
# czyli takimi, które mają kolumny i wiersze, podobnie jak arkusz Excel.
# W tym programie pandas odpowiada za wczytanie CSV, czyszczenie danych,
# filtrowanie, grupowanie i przygotowanie danych do wykresów.
import pandas as pd

# Importujemy bibliotekę `numpy` i nadajemy jej skróconą nazwę `np`.
# NumPy służy do obliczeń numerycznych.
# Tutaj używamy go między innymi do obsługi wartości pustych,
# na przykład `np.nan`, czyli specjalnej wartości oznaczającej brak liczby.
import numpy as np

# Importujemy bibliotekę `streamlit` i nadajemy jej skróconą nazwę `st`.
# Streamlit służy do tworzenia interaktywnych aplikacji webowych w Pythonie.
# Dzięki niej możemy zrobić dashboard z przyciskami, filtrami, wykresami i tabelami,
# bez ręcznego pisania HTML, CSS i JavaScriptu.
import streamlit as st

# Importujemy moduł `express` z biblioteki Plotly jako `px`.
# Plotly Express pozwala szybko tworzyć interaktywne wykresy,
# na przykład wykresy liniowe, słupkowe, kołowe, heatmapy i treemapy.
# Wykresy Plotly można przesuwać, przybliżać i sprawdzać wartości po najechaniu myszką.
import plotly.express as px

# Importujemy klasę `Path` z modułu `pathlib`.
# `Path` pozwala wygodnie pracować ze ścieżkami do plików.
# Dzięki temu możemy sprawdzać, czy plik istnieje,
# oraz odczytywać pliki z dysku w czytelny sposób.
from pathlib import Path

# Importujemy `BytesIO` z modułu `io`.
# `BytesIO` pozwala traktować dane zapisane w pamięci jako plik binarny.
# Jest to przydatne, gdy użytkownik wgrywa plik przez Streamlit,
# bo taki plik może być odczytany z pamięci, a nie tylko z dysku.
from io import BytesIO


# ============================================================
# KONFIGURACJA STRONY
# ============================================================

# Funkcja `st.set_page_config()` ustawia podstawową konfigurację strony Streamlit.
# To powinno być wykonane na początku aplikacji,
# zanim zaczniemy wyświetlać tytuły, wykresy, filtry i inne elementy.
st.set_page_config(

    # `page_title` ustawia tytuł strony.
    # Ten tytuł może pojawić się na karcie przeglądarki.
    page_title="EDA COVID Dashboard",

    # `page_icon` ustawia ikonę strony.
    # Tutaj użyto emoji wirusa, ponieważ dashboard dotyczy danych COVID.
    page_icon="🦠",

    # `layout="wide"` oznacza szeroki układ strony.
    # Dzięki temu dashboard lepiej wykorzystuje miejsce na ekranie,
    # szczególnie przy wykresach i tabelach.
    layout="wide",

    # `initial_sidebar_state="expanded"` oznacza,
    # że panel boczny po lewej stronie będzie domyślnie rozwinięty.
    initial_sidebar_state="expanded"
)


# ============================================================
# STAŁE
# ============================================================

# Tworzymy stałą `DOMYSLNY_PLIK`.
# Stała przechowuje nazwę pliku CSV,
# który aplikacja spróbuje wczytać automatycznie,
# jeśli użytkownik nie wgra własnego pliku przez panel boczny.
DOMYSLNY_PLIK = "ewp_dsh_zakazenia_po_szczepieniu_202203020921.csv"


# Tworzymy stałą `KOLUMNA_WAGI`.
# Przechowuje ona nazwę kolumny,
# która zawiera liczbę zaraportowanych zakażonych.
# W tym projekcie ta kolumna jest traktowana jako "waga",
# czyli wyników nie liczymy samą liczbą wierszy,
# tylko sumą wartości z tej kolumny.
KOLUMNA_WAGI = "liczba_zaraportowanych_zakazonych"

# Tworzymy stałą `KOLUMNA_DATY`.
# Przechowuje ona nazwę kolumny z datą raportowania zakażenia.
# Dzięki tej stałej nie trzeba wiele razy wpisywać tej samej długiej nazwy kolumny.
KOLUMNA_DATY = "data_rap_zakazenia"


# Tworzymy słownik `WOJ_MAP`.
# Słownik mapuje kody TERYT województw na ich nazwy.
# Kluczami są liczby, na przykład `2`, `4`, `6`,
# a wartościami są tekstowe nazwy województw.
# Dzięki temu później można zamienić kod województwa na czytelną nazwę.
WOJ_MAP = {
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
    32: "zachodniopomorskie",
}


# ============================================================
# FUNKCJE POMOCNICZE
# ============================================================

# Definiujemy funkcję `czytaj_csv_auto`.
# Jej zadaniem jest wczytanie pliku CSV,
# ale w bardziej odporny sposób niż zwykłe `pd.read_csv()`.
# Funkcja próbuje różnych kodowań znaków oraz różnych separatorów.
# Dzięki temu zwiększamy szansę, że plik zostanie poprawnie odczytany.
def czytaj_csv_auto(zrodlo):
    """
    Wczytuje plik CSV z automatyczną próbą kodowania i separatora.
    Działa zarówno dla pliku z dysku, jak i pliku wrzuconego przez Streamlit.
    """

    # Sprawdzamy, czy obiekt `zrodlo` ma metodę `getvalue`.
    # Plik wgrany przez Streamlit zwykle działa jak obiekt w pamięci
    # i posiada metodę `getvalue()`.
    # Jeśli taka metoda istnieje, oznacza to, że dane pobieramy z pliku wgranego w aplikacji.
    if hasattr(zrodlo, "getvalue"):

        # Pobieramy bajty pliku z obiektu przesłanego przez użytkownika.
        # Bajty to surowa zawartość pliku przed zamianą na tabelę pandas.
        dane = zrodlo.getvalue()

    # Ten blok wykona się wtedy, gdy `zrodlo` nie jest plikiem wgranym przez Streamlit.
    # Wtedy zakładamy, że `zrodlo` to ścieżka do pliku na dysku.
    else:

        # Zamieniamy `zrodlo` na obiekt `Path`,
        # a następnie odczytujemy zawartość pliku jako bajty.
        dane = Path(zrodlo).read_bytes()


    # Tworzymy listę kodowań znaków, które program będzie testował.
    # Kodowanie określa, jak bajty z pliku mają zostać zamienione na tekst.
    # `cp1250` jest często spotykane w polskich plikach z Windowsa.
    # `utf-8` i `utf-8-sig` są bardzo popularne w nowoczesnych plikach CSV.
    kodowania = ["cp1250", "utf-8", "utf-8-sig"]

    # Tworzymy listę separatorów, które program będzie testował.
    # CSV może być rozdzielony przecinkami albo średnikami.
    # W polskich plikach CSV często używa się średnika,
    # ponieważ przecinek bywa separatorem dziesiętnym.
    separatory = [",", ";"]


    # Tworzymy zmienną `ostatni_blad`.
    # Będziemy w niej zapisywać ostatni błąd,
    # który pojawił się przy próbie wczytania pliku.
    # Jeśli żadna próba się nie uda, ten błąd pokażemy użytkownikowi.
    ostatni_blad = None


    # Pierwsza pętla przechodzi przez wszystkie możliwe kodowania.
    # Program spróbuje odczytać plik po kolei każdym kodowaniem z listy.
    for encoding in kodowania:

        # Druga pętla przechodzi przez możliwe separatory.
        # Dla każdego kodowania testujemy zarówno przecinek, jak i średnik.
        for sep in separatory:

            # Blok `try` oznacza:
            # spróbuj wykonać kod, który może zakończyć się błędem.
            try:

                # Próbujemy wczytać dane do DataFrame.
                # `BytesIO(dane)` pozwala traktować bajty pliku jak plik w pamięci.
                # `encoding=encoding` używa aktualnie testowanego kodowania.
                # `sep=sep` używa aktualnie testowanego separatora.
                # `low_memory=False` zmniejsza ryzyko problemów z typami danych
                # przy większych plikach CSV.
                df = pd.read_csv(
                    BytesIO(dane),
                    encoding=encoding,
                    sep=sep,
                    low_memory=False
                )


                # Sprawdzamy liczbę kolumn po wczytaniu pliku.
                # Jeśli plik wczytał się jako jedna kolumna,
                # to bardzo często oznacza, że użyto złego separatora.
                # Przykład: plik jest rozdzielony średnikiem,
                # ale program próbował czytać go przecinkiem.
                if df.shape[1] > 1:

                    # Jeśli tabela ma więcej niż jedną kolumnę,
                    # uznajemy, że kodowanie i separator prawdopodobnie są poprawne.
                    # Zwracamy trzy rzeczy:
                    # - wczytany DataFrame,
                    # - użyte kodowanie,
                    # - użyty separator.
                    return df, encoding, sep


            # Ten blok wykona się, jeśli przy próbie wczytania pliku wystąpi błąd.
            except Exception as e:

                # Zapamiętujemy ostatni błąd.
                # Dzięki temu, jeśli żadna kombinacja kodowania i separatora nie zadziała,
                # będzie można pokazać bardziej konkretną informację o problemie.
                ostatni_blad = e


    # Jeśli program dotarł do tego miejsca,
    # oznacza to, że żadna kombinacja kodowania i separatora nie zadziałała.
    # Wtedy zgłaszamy błąd `ValueError` z informacją o ostatnim napotkanym błędzie.
    raise ValueError(f"Nie udało się wczytać pliku CSV. Ostatni błąd: {ostatni_blad}")


# Definiujemy funkcję `przygotuj_dane`.
# Jej zadaniem jest oczyszczenie danych i dodanie pomocniczych kolumn.
# Funkcja przyjmuje DataFrame i zwraca:
# - oczyszczony DataFrame,
# - nazwę kolumny, która ma być używana jako liczba przypadków.
def przygotuj_dane(df: object) -> tuple[Any, str]:
    """
    Czyści i przygotowuje dane COVID do analizy.
    """

    # Tworzymy kopię DataFrame.
    # Dzięki temu nie modyfikujemy oryginalnych danych `df_raw`.
    # To bezpieczniejsze, bo zawsze można wrócić do danych źródłowych.
    df = df.copy()


    # Czyścimy nazwy kolumn.
    # Czasami nazwy kolumn w CSV mają niewidoczne znaki,
    # spacje na początku lub końcu albo znak BOM.
    # Takie drobiazgi mogą powodować błędy,
    # bo `"wiek"` i `" wiek "` dla Pythona to inne nazwy.
    df.columns = (

        # Zamieniamy kolumny na obiekt Index pandas.
        # Pozwala to wygodnie wykonać operacje tekstowe na nazwach kolumn.
        pd.Index(df.columns)

        # Zamieniamy wszystkie nazwy kolumn na tekst.
        # To zabezpiecza sytuację, gdy jakaś nazwa nie byłaby typu string.
        .astype(str)

        # Usuwamy znak BOM, czyli niewidoczny znak,
        # który czasami pojawia się na początku pliku tekstowego.
        .str.replace("\ufeff", "", regex=False)

        # Usuwamy spacje i inne białe znaki z początku oraz końca nazw kolumn.
        .str.strip()
    )


    # Sprawdzamy, czy w danych istnieje kolumna z datą raportowania.
    # Jeśli tak, przygotujemy ją do analiz czasowych.
    if KOLUMNA_DATY in df.columns:

        # Zamieniamy kolumnę z datą na typ daty pandas.
        # `errors="coerce"` oznacza, że błędne daty zostaną zamienione na `NaT`,
        # czyli specjalny brak daty.
        df[KOLUMNA_DATY] = pd.to_datetime(df[KOLUMNA_DATY], errors="coerce")

        # Tworzymy nową kolumnę `miesiac`.
        # Najpierw `.dt.to_period("M")` zamienia datę na okres miesięczny,
        # a potem `.dt.to_timestamp()` zamienia ten okres na datę początku miesiąca.
        # Dzięki temu łatwo będzie grupować dane miesiącami.
        df["miesiac"] = df[KOLUMNA_DATY].dt.to_period("M").dt.to_timestamp()


    # Sprawdzamy, czy w danych istnieje kolumna z liczbą zakażonych.
    # Jeśli istnieje, będzie ona używana jako główna miara przypadków.
    if KOLUMNA_WAGI in df.columns:

        # Zamieniamy kolumnę liczby przypadków na dane liczbowe.
        # Jeśli jakaś wartość nie da się zamienić na liczbę,
        # zostanie zamieniona na `NaN`.
        # Następnie `.fillna(0)` zamienia braki danych na zero.
        df[KOLUMNA_WAGI] = pd.to_numeric(df[KOLUMNA_WAGI], errors="coerce").fillna(0)

        # Zapisujemy nazwę kolumny używanej jako waga/przypadki.
        # Będzie ona później używana w grupowaniach i KPI.
        kolumna_wagi = KOLUMNA_WAGI

    # Ten blok wykona się, jeśli w danych nie ma kolumny `KOLUMNA_WAGI`.
    else:

        # Awaryjnie tworzymy kolumnę `_liczba_rekordow`.
        # Każdy wiersz dostaje wartość 1,
        # czyli każdy rekord będzie liczony jako jeden przypadek.
        df["_liczba_rekordow"] = 1

        # Ustawiamy tę awaryjną kolumnę jako kolumnę używaną do liczenia przypadków.
        kolumna_wagi = "_liczba_rekordow"


    # Sprawdzamy, czy istnieje kolumna `producent`.
    # Jeśli tak, przygotujemy jej oczyszczoną wersję do filtrowania i wykresów.
    if "producent" in df.columns:

        # Tworzymy kolumnę `producent2`.
        # Braki danych zamieniamy na tekst `"brak informacji"`.
        # `.astype(str)` pilnuje, żeby wszystkie wartości były tekstem.
        df["producent2"] = df["producent"].fillna("brak informacji").astype(str)


    # Sprawdzamy, czy istnieje kolumna `dawka_ost`,
    # czyli informacja o ostatniej dawce.
    if "dawka_ost" in df.columns:

        # Tworzymy kolumnę `dawka2`.
        # Brakujące wartości zamieniamy na `"brak informacji"`,
        # żeby też były widoczne na wykresach i w filtrach.
        df["dawka2"] = df["dawka_ost"].fillna("brak informacji").astype(str)


    # Sprawdzamy, czy istnieje kolumna `plec`.
    if "plec" in df.columns:

        # Tworzymy kolumnę `plec2`.
        # Jeśli płeć jest pusta, wpisujemy `"nieznana"`.
        # Dzięki temu braki danych nie znikają z analizy,
        # tylko są pokazywane jako osobna kategoria.
        df["plec2"] = df["plec"].fillna("nieznana").astype(str)


    # Sprawdzamy, czy istnieje kolumna `teryt_woj`.
    # Jest to kod województwa, który później można zamienić na nazwę.
    if "teryt_woj" in df.columns:

        # Zamieniamy kody województw na liczby.
        # `errors="coerce"` zamieni błędne wartości na braki danych.
        # Typ `"Int64"` to specjalny typ całkowity pandas,
        # który potrafi przechowywać także brakujące wartości.
        df["woj"] = pd.to_numeric(df["teryt_woj"], errors="coerce").astype("Int64")

        # Tworzymy kolumnę `woj_nazwa`.
        # `.map(WOJ_MAP)` zamienia kod województwa na nazwę z przygotowanego słownika.
        # Jeśli kodu nie ma w słowniku albo jest pusty,
        # `.fillna("brak informacji")` wpisze tekst `"brak informacji"`.
        df["woj_nazwa"] = df["woj"].map(WOJ_MAP).fillna("brak informacji")


    # Sprawdzamy, czy istnieje kolumna `wiek`.
    # Jeśli tak, przygotujemy jej liczbową wersję.
    if "wiek" in df.columns:

        # Tworzymy kolumnę `wiek_num`.
        # Zamieniamy wartości wieku na liczby.
        # Jeśli jakaś wartość jest błędna, na przykład tekst,
        # zostanie zamieniona na `NaN`.
        df["wiek_num"] = pd.to_numeric(df["wiek"], errors="coerce")


    # Zwracamy przygotowany DataFrame oraz nazwę kolumny z liczbą przypadków.
    return df, kolumna_wagi


# Definiujemy funkcję `agreguj_top`.
# Jej zadaniem jest policzenie TOP kategorii według sumy przypadków.
# Przykład: TOP 10 województw albo TOP 10 producentów.
def agreguj_top(df, kolumna, kolumna_wagi, n=10):
    """
    Zwraca TOP n kategorii według sumy przypadków.
    """

    # Sprawdzamy, czy podana kolumna istnieje w DataFrame.
    # Jeśli jej nie ma, nie możemy wykonać grupowania.
    if kolumna not in df.columns:

        # Zwracamy pusty DataFrame z odpowiednimi nazwami kolumn.
        # Dzięki temu dalszy kod nie musi od razu się wywalić błędem.
        return pd.DataFrame(columns=[kolumna, "liczba"])


    # Tworzymy tabelę wynikową `wynik`.
    # Dane zostaną pogrupowane według wybranej kolumny,
    # a następnie zsumowane według kolumny z liczbą przypadków.
    wynik = (

        # Grupujemy dane według wskazanej kolumny.
        # `dropna=False` oznacza, że brakujące wartości też mogą być osobną grupą.
        df.groupby(kolumna, dropna=False)[kolumna_wagi]

        # Sumujemy liczbę przypadków w każdej grupie.
        .sum()

        # Sortujemy wynik malejąco,
        # czyli największe wartości będą na początku.
        .sort_values(ascending=False)

        # Wybieramy pierwsze `n` największych kategorii.
        .head(n)

        # Zamieniamy Series na DataFrame.
        # Dzięki temu wynik będzie miał normalne kolumny,
        # a nie indeks z kategoriami.
        .reset_index()

        # Zmieniamy nazwę kolumny z sumą przypadków na prostszą nazwę `liczba`.
        .rename(columns={kolumna_wagi: "liczba"})
    )


    # Zwracamy gotową tabelę TOP kategorii.
    return wynik


# Definiujemy funkcję `ustaw_layout`.
# Jej zadaniem jest ustawienie wspólnego wyglądu dla wykresów Plotly.
# Dzięki temu wszystkie wykresy w dashboardzie mają podobny styl.
def ustaw_layout(fig, wysokosc=450):
    """
    Nadaje wykresom wspólny, nowoczesny wygląd.
    """

    # `fig.update_layout()` zmienia ustawienia wyglądu wykresu.
    # Nie tworzy nowego wykresu,
    # tylko modyfikuje wykres przekazany w parametrze `fig`.
    fig.update_layout(

        # Ustawiamy ciemny motyw wykresu.
        template="plotly_dark",

        # Ustawiamy wysokość wykresu w pikselach.
        height=wysokosc,

        # Ustawiamy marginesy wykresu.
        # `l`, `r`, `t`, `b` oznaczają kolejno:
        # lewy, prawy, górny i dolny margines.
        margin=dict(l=20, r=20, t=60, b=20),

        # Ustawiamy przezroczyste tło całego wykresu.
        paper_bgcolor="rgba(0,0,0,0)",

        # Ustawiamy przezroczyste tło obszaru rysowania danych.
        plot_bgcolor="rgba(0,0,0,0)",

        # Ustawiamy rozmiar czcionki na wykresie.
        font=dict(size=13),

        # Ustawiamy rozmiar czcionki tytułu.
        title_font=dict(size=20),

        # Usuwamy tytuł legendy.
        # Dzięki temu legenda jest prostsza wizualnie.
        legend_title_text=""
    )


    # Zwracamy zmodyfikowany wykres.
    return fig


# ============================================================
# WCZYTANIE DANYCH
# ============================================================

# Wyświetlamy główny tytuł aplikacji Streamlit.
# `st.title()` tworzy duży nagłówek na stronie.
st.title("🦠 EDA COVID — interaktywny dashboard")

# Wyświetlamy krótki opis pod tytułem.
# `st.caption()` pokazuje tekst mniejszą, delikatniejszą czcionką.
st.caption("Dashboard do analizy zakażeń po szczepieniu: trendy, struktura, wiek, płeć, dawki, województwa i producenci.")


# Tworzymy elementy w panelu bocznym.
# `with st.sidebar:` oznacza, że wszystko wewnątrz tego bloku
# pojawi się po lewej stronie aplikacji.
with st.sidebar:

    # Wyświetlamy nagłówek ustawień w panelu bocznym.
    st.header("⚙️ Ustawienia")


    # Tworzymy pole do wgrywania pliku.
    # Użytkownik może tutaj wrzucić plik CSV z dysku.
    uploaded_file = st.file_uploader(

        # Tekst widoczny przy polu przesyłania pliku.
        "Wgraj plik CSV",

        # Ograniczamy dozwolony typ pliku do CSV.
        type=["csv"]
    )


    # Wyświetlamy informację pomocniczą dla użytkownika.
    # Informuje ona, że dane można wgrać ręcznie
    # albo trzymać plik CSV w tym samym folderze co aplikacja.
    st.info(
        "Możesz wgrać plik ręcznie albo trzymać CSV w tym samym folderze co dashboard."
    )


# Rozpoczynamy blok `try`,
# ponieważ wczytywanie pliku może zakończyć się błędem.
# Przykładowo plik może nie istnieć albo mieć zły format.
try:

    # Sprawdzamy, czy użytkownik wgrał plik przez Streamlit.
    if uploaded_file is not None:

        # Jeśli plik został wgrany,
        # wczytujemy go funkcją `czytaj_csv_auto`.
        # Funkcja zwróci DataFrame, użyte kodowanie i użyty separator.
        df_raw, used_encoding, used_sep = czytaj_csv_auto(uploaded_file)

        # Zapisujemy nazwę wgranego pliku.
        # Będzie później pokazana w panelu bocznym.
        nazwa_pliku = uploaded_file.name

    # Ten blok wykona się, jeśli użytkownik nie wgrał pliku.
    else:

        # Sprawdzamy, czy domyślny plik istnieje w folderze aplikacji.
        if not Path(DOMYSLNY_PLIK).exists():

            # Jeśli pliku nie ma, pokazujemy błąd w aplikacji.
            st.error(
                f"Nie znaleziono pliku `{DOMYSLNY_PLIK}`. "
                f"Wgraj CSV przez panel po lewej albo umieść plik w folderze dashboardu."
            )

            # `st.stop()` zatrzymuje dalsze wykonywanie aplikacji.
            # Nie ma sensu kontynuować, jeśli nie ma danych.
            st.stop()


        # Jeśli domyślny plik istnieje,
        # wczytujemy go z dysku.
        df_raw, used_encoding, used_sep = czytaj_csv_auto(DOMYSLNY_PLIK)

        # Jako nazwę pliku zapisujemy nazwę pliku domyślnego.
        nazwa_pliku = DOMYSLNY_PLIK


# Ten blok wykona się, jeśli podczas wczytywania danych wystąpi dowolny błąd.
except Exception as e:

    # Pokazujemy komunikat błędu w aplikacji Streamlit.
    # F-string wstawia konkretną treść błędu do komunikatu.
    st.error(f"Błąd wczytywania danych: {e}")

    # Zatrzymujemy aplikację,
    # bo bez poprawnie wczytanych danych nie można budować dashboardu.
    st.stop()


# Przygotowujemy dane do analizy.
# Funkcja `przygotuj_dane()` czyści nazwy kolumn,
# przygotowuje daty, liczby, województwa i kategorie tekstowe.
# Zwraca oczyszczony DataFrame oraz nazwę kolumny z liczbą przypadków.
df, kolumna_wagi = przygotuj_dane(df_raw)


# ============================================================
# SIDEBAR — FILTRY
# ============================================================

# Ponownie przechodzimy do panelu bocznego.
# Tym razem dodajemy filtry,
# dzięki którym użytkownik może ograniczyć analizowane dane.
with st.sidebar:

    # Wyświetlamy nagłówek sekcji filtrów.
    st.header("🔎 Filtry")


    # Pokazujemy nazwę aktualnie używanego pliku.
    # Markdown `**Plik:**` pogrubia etykietę.
    # Backticki wokół nazwy pliku pokazują ją jako kod/tekst techniczny.
    st.write(f"**Plik:** `{nazwa_pliku}`")

    # Pokazujemy kodowanie, którego udało się użyć przy wczytywaniu.
    st.write(f"**Kodowanie:** `{used_encoding}`")

    # Pokazujemy separator CSV, którego użyto przy wczytywaniu.
    st.write(f"**Separator:** `{used_sep}`")


    # Tworzymy kopię danych do filtrowania.
    # Dzięki temu oryginalne oczyszczone dane `df` zostają nienaruszone.
    df_filt = df.copy()


    # Sprawdzamy, czy w danych istnieje kolumna daty.
    # Jeśli tak, dodamy filtr zakresu dat.
    if KOLUMNA_DATY in df_filt.columns:

        # Pobieramy najwcześniejszą datę w danych.
        min_date = df_filt[KOLUMNA_DATY].min()

        # Pobieramy najpóźniejszą datę w danych.
        max_date = df_filt[KOLUMNA_DATY].max()


        # Sprawdzamy, czy obie daty są poprawne.
        # `pd.notna()` oznacza, że wartość nie jest brakiem danych.
        if pd.notna(min_date) and pd.notna(max_date):

            # Tworzymy filtr dat w panelu bocznym.
            # Użytkownik może wybrać zakres od daty początkowej do końcowej.
            zakres_dat = st.date_input(

                # Etykieta filtra.
                "Zakres dat",

                # Domyślnie ustawiamy pełny zakres dostępny w danych.
                value=(min_date.date(), max_date.date()),

                # Minimalna możliwa data w filtrze.
                min_value=min_date.date(),

                # Maksymalna możliwa data w filtrze.
                max_value=max_date.date()
            )


            # Sprawdzamy, czy użytkownik wybrał poprawny zakres dat,
            # czyli krotkę z dwiema datami.
            if isinstance(zakres_dat, tuple) and len(zakres_dat) == 2:

                # Rozpakowujemy zakres na datę początkową i końcową.
                start_date, end_date = zakres_dat


                # Filtrujemy DataFrame.
                # Zostawiamy tylko te rekordy,
                # których data mieści się między datą początkową i końcową.
                df_filt = df_filt[
                    (df_filt[KOLUMNA_DATY] >= pd.to_datetime(start_date)) &
                    (df_filt[KOLUMNA_DATY] <= pd.to_datetime(end_date))
                ]


    # Sprawdzamy, czy istnieje kolumna z nazwą województwa.
    # Jeśli tak, dodamy filtr województw.
    if "woj_nazwa" in df_filt.columns:

        # Tworzymy listę dostępnych województw.
        # Usuwamy braki danych, pobieramy unikalne wartości i sortujemy alfabetycznie.
        woj_options = sorted(df_filt["woj_nazwa"].dropna().unique())

        # Tworzymy filtr wielokrotnego wyboru.
        # Użytkownik może zaznaczyć jedno, kilka albo wszystkie województwa.
        woj_selected = st.multiselect(

            # Etykieta filtra.
            "Województwa",

            # Lista dostępnych opcji.
            options=woj_options,

            # Domyślnie zaznaczamy wszystkie województwa.
            default=woj_options
        )

        # Filtrujemy dane,
        # zostawiając tylko rekordy z wybranych województw.
        df_filt = df_filt[df_filt["woj_nazwa"].isin(woj_selected)]


    # Sprawdzamy, czy istnieje kolumna z nazwą producenta.
    # Jeśli tak, dodamy filtr producentów.
    if "producent2" in df_filt.columns:

        # Tworzymy listę dostępnych producentów.
        prod_options = sorted(df_filt["producent2"].dropna().unique())

        # Tworzymy filtr wielokrotnego wyboru producentów.
        prod_selected = st.multiselect(

            # Etykieta filtra.
            "Producenci",

            # Dostępne wartości producentów.
            options=prod_options,

            # Domyślnie wybieramy wszystkich producentów.
            default=prod_options
        )

        # Zostawiamy tylko rekordy z wybranych producentów.
        df_filt = df_filt[df_filt["producent2"].isin(prod_selected)]


    # Sprawdzamy, czy istnieje kolumna z płcią.
    # Jeśli tak, dodamy filtr płci.
    if "plec2" in df_filt.columns:

        # Tworzymy listę dostępnych wartości płci.
        plec_options = sorted(df_filt["plec2"].dropna().unique())

        # Tworzymy filtr wielokrotnego wyboru płci.
        plec_selected = st.multiselect(

            # Etykieta filtra.
            "Płeć",

            # Dostępne opcje.
            options=plec_options,

            # Domyślnie zaznaczamy wszystkie wartości.
            default=plec_options
        )

        # Filtrujemy dane według wybranych wartości płci.
        df_filt = df_filt[df_filt["plec2"].isin(plec_selected)]


# ============================================================
# KPI
# ============================================================

# Liczymy sumę przypadków po zastosowaniu filtrów.
# `df_filt[kolumna_wagi].sum()` sumuje wartości w kolumnie z liczbą przypadków.
# `int(...)` zamienia wynik na liczbę całkowitą,
# żeby wyświetlić go bez części dziesiętnej.
suma_przypadkow = int(df_filt[kolumna_wagi].sum())

# Liczymy liczbę wierszy po filtrowaniu.
# To pokazuje, ile rekordów zostało w aktualnym widoku dashboardu.
liczba_wierszy = len(df_filt)


# Sprawdzamy, czy istnieje przygotowana kolumna wieku liczbowego.
if "wiek_num" in df_filt.columns:

    # Liczymy średni wiek dla przefiltrowanych danych.
    sredni_wiek = df_filt["wiek_num"].mean()

# Jeśli kolumny wieku nie ma, ustawiamy brak wartości.
else:

    # `np.nan` oznacza brak liczby.
    sredni_wiek = np.nan


# Sprawdzamy, czy istnieje kolumna daty.
if KOLUMNA_DATY in df_filt.columns:

    # Pobieramy minimalną datę po filtrowaniu.
    data_min = df_filt[KOLUMNA_DATY].min()

    # Pobieramy maksymalną datę po filtrowaniu.
    data_max = df_filt[KOLUMNA_DATY].max()

# Jeśli nie ma kolumny daty, ustawiamy `None`.
else:

    # `None` oznacza brak wartości w Pythonie.
    data_min = None

    # Tutaj również ustawiamy brak wartości dla daty końcowej.
    data_max = None


# Tworzymy cztery kolumny w układzie Streamlit.
# Będą one użyte do pokazania KPI,
# czyli najważniejszych wskaźników liczbowych na górze dashboardu.
kpi1, kpi2, kpi3, kpi4 = st.columns(4)


# W pierwszej kolumnie KPI pokazujemy liczbę przypadków.
# `metric()` tworzy specjalny kafelek z nazwą i wartością.
# Formatowanie `f"{suma_przypadkow:,}"` dodaje separatory tysięcy,
# a `.replace(",", " ")` zamienia przecinki na spacje,
# co wygląda naturalniej w polskim zapisie liczb.
kpi1.metric("🧮 Liczba przypadków", f"{suma_przypadkow:,}".replace(",", " "))

# W drugiej kolumnie KPI pokazujemy liczbę rekordów.
kpi2.metric("📄 Liczba rekordów", f"{liczba_wierszy:,}".replace(",", " "))


# Sprawdzamy, czy średni wiek jest poprawną wartością,
# a nie brakiem danych.
if pd.notna(sredni_wiek):

    # Jeśli średni wiek istnieje,
    # pokazujemy go z jednym miejscem po przecinku.
    kpi3.metric("👤 Średni wiek", f"{sredni_wiek:.1f}")

# Jeśli średniego wieku nie da się policzyć,
# pokazujemy informację o braku danych.
else:

    # Komunikat dla sytuacji, gdy nie ma danych wieku.
    kpi3.metric("👤 Średni wiek", "brak danych")


# Sprawdzamy, czy mamy poprawną datę minimalną.
if data_min is not None and pd.notna(data_min):

    # Jeśli data istnieje,
    # pokazujemy zakres od daty minimalnej do maksymalnej.
    kpi4.metric("📅 Zakres", f"{data_min.date()} → {data_max.date()}")

# Jeśli nie ma danych daty,
# pokazujemy komunikat "brak dat".
else:

    # Komunikat dla sytuacji, gdy zakres dat nie jest dostępny.
    kpi4.metric("📅 Zakres", "brak dat")


# Dodajemy poziomą linię oddzielającą KPI od reszty dashboardu.
# `st.divider()` poprawia czytelność układu strony.
st.divider()


# ============================================================
# WYKRES 1 — TREND DZIENNY
# ============================================================

# Sprawdzamy, czy w danych istnieje kolumna daty.
# Bez daty nie da się narysować trendu w czasie.
if KOLUMNA_DATY in df_filt.columns:

    # Dodajemy podtytuł sekcji z trendem zakażeń.
    st.subheader("📈 Trend zakażeń w czasie")


    # Przygotowujemy dane dzienne do wykresu.
    dziennie = (

        # Usuwamy rekordy, w których brakuje daty.
        df_filt.dropna(subset=[KOLUMNA_DATY])

        # Grupujemy dane według daty.
        # Dla każdej daty zsumujemy liczbę przypadków.
        .groupby(KOLUMNA_DATY)[kolumna_wagi]

        # Sumujemy liczbę przypadków dla każdego dnia.
        .sum()

        # Sortujemy wynik po dacie,
        # żeby wykres liniowy szedł chronologicznie.
        .sort_index()

        # Zamieniamy wynik na DataFrame z normalnymi kolumnami.
        .reset_index()

        # Zmieniamy nazwę kolumny z przypadkami na `Dziennie`,
        # żeby legenda wykresu była czytelniejsza.
        .rename(columns={kolumna_wagi: "Dziennie"})
    )


    # Sprawdzamy, czy po przygotowaniu są jakiekolwiek dane dzienne.
    if len(dziennie) > 0:

        # Tworzymy kolumnę ze średnią kroczącą 7-dniową.
        # `.rolling(7).mean()` bierze okno 7 kolejnych dni
        # i liczy średnią z tych dni.
        # Taka średnia wygładza nagłe skoki i spadki.
        dziennie["Średnia 7D"] = dziennie["Dziennie"].rolling(7).mean()


        # Tworzymy wykres liniowy Plotly.
        # Na osi X znajduje się data,
        # a na osi Y pokazujemy dwie serie:
        # wartości dzienne oraz średnią 7-dniową.
        fig = px.line(
            dziennie,
            x=KOLUMNA_DATY,
            y=["Dziennie", "Średnia 7D"],
            markers=False,
            title="Zakażenia dzienne + 7-dniowa średnia krocząca"
        )


        # Ustawiamy grubość linii na wykresie.
        fig.update_traces(line=dict(width=3))

        # Stosujemy wspólny layout dashboardu do wykresu.
        fig = ustaw_layout(fig, wysokosc=520)


        # Wyświetlamy wykres w aplikacji Streamlit.
        # `use_container_width=True` sprawia,
        # że wykres dopasowuje się do szerokości dostępnego miejsca.
        st.plotly_chart(fig, use_container_width=True)

    # Jeśli nie ma danych dziennych,
    # pokazujemy ostrzeżenie zamiast pustego wykresu.
    else:

        # Komunikat ostrzegawczy dla użytkownika.
        st.warning("Brak danych do wykresu dziennego.")


# ============================================================
# WYKRESY 2 i 3 — WOJEWÓDZTWA / PRODUCENCI
# ============================================================

# Tworzymy dwie kolumny na stronie.
# W lewej będzie wykres województw,
# a w prawej wykres producentów.
left, right = st.columns(2)


# Wszystko wewnątrz tego bloku pojawi się w lewej kolumnie.
with left:

    # Sprawdzamy, czy istnieje kolumna z nazwą województwa.
    if "woj_nazwa" in df_filt.columns:

        # Dodajemy podtytuł dla wykresu województw.
        st.subheader("🗺️ TOP województwa")


        # Liczymy TOP 10 województw według liczby przypadków.
        # Używamy wcześniej zdefiniowanej funkcji `agreguj_top`.
        top_woj = agreguj_top(df_filt, "woj_nazwa", kolumna_wagi, n=10)


        # Tworzymy poziomy wykres słupkowy.
        fig = px.bar(
            top_woj,
            x="liczba",
            y="woj_nazwa",
            orientation="h",
            title="Top 10 województw wg liczby przypadków",
            text="liczba",
            color="liczba",
            color_continuous_scale="Reds"
        )


        # Odwracamy kolejność osi Y,
        # żeby największa wartość była na górze wykresu.
        fig.update_layout(yaxis=dict(autorange="reversed"))

        # Ustawiamy format tekstu na słupkach.
        # `%{text:,.0f}` pokazuje liczbę bez miejsc po przecinku
        # i z separatorami tysięcy.
        # `textposition="outside"` umieszcza tekst poza słupkiem.
        fig.update_traces(texttemplate="%{text:,.0f}", textposition="outside")

        # Stosujemy wspólny wygląd wykresów.
        fig = ustaw_layout(fig, wysokosc=520)


        # Wyświetlamy wykres w Streamlit.
        st.plotly_chart(fig, use_container_width=True)


# Wszystko wewnątrz tego bloku pojawi się w prawej kolumnie.
with right:

    # Sprawdzamy, czy istnieje kolumna z producentem szczepionki.
    if "producent2" in df_filt.columns:

        # Dodajemy podtytuł dla wykresu producentów.
        st.subheader("💉 Producenci szczepionek")


        # Liczymy TOP 10 producentów według liczby przypadków.
        top_prod = agreguj_top(df_filt, "producent2", kolumna_wagi, n=10)


        # Tworzymy poziomy wykres słupkowy dla producentów.
        fig = px.bar(
            top_prod,
            x="liczba",
            y="producent2",
            orientation="h",
            title="Top 10 producentów wg liczby przypadków",
            text="liczba",
            color="liczba",
            color_continuous_scale="Blues"
        )


        # Odwracamy oś Y,
        # żeby największy producent był na górze.
        fig.update_layout(yaxis=dict(autorange="reversed"))

        # Ustawiamy tekst z liczbą przypadków poza słupkiem.
        fig.update_traces(texttemplate="%{text:,.0f}", textposition="outside")

        # Stosujemy wspólny layout.
        fig = ustaw_layout(fig, wysokosc=520)


        # Wyświetlamy wykres producentów.
        st.plotly_chart(fig, use_container_width=True)


# ============================================================
# WYKRESY 4 i 5 — DONUTY
# ============================================================

# Tworzymy kolejne dwie kolumny.
# W lewej będzie wykres kołowy płci,
# a w prawej wykres kołowy dawki.
left, right = st.columns(2)


# Lewa kolumna dla struktury według płci.
with left:

    # Sprawdzamy, czy istnieje kolumna `plec2`.
    if "plec2" in df_filt.columns:

        # Dodajemy podtytuł sekcji.
        st.subheader("⚧️ Struktura wg płci")


        # Grupujemy dane według płci
        # i sumujemy liczbę przypadków dla każdej kategorii.
        plec = (
            df_filt.groupby("plec2")[kolumna_wagi]
            .sum()
            .reset_index()
            .rename(columns={kolumna_wagi: "liczba"})
        )


        # Tworzymy wykres kołowy typu donut.
        # `names="plec2"` określa kategorie,
        # `values="liczba"` określa wartości,
        # a `hole=0.58` tworzy pusty środek wykresu.
        fig = px.pie(
            plec,
            names="plec2",
            values="liczba",
            hole=0.58,
            title="Udział przypadków wg płci"
        )


        # Ustawiamy tekst wewnątrz kawałków wykresu.
        # `percent+label` oznacza,
        # że pokazany będzie procent i nazwa kategorii.
        fig.update_traces(textposition="inside", textinfo="percent+label")

        # Stosujemy wspólny wygląd wykresów.
        fig = ustaw_layout(fig, wysokosc=460)


        # Wyświetlamy wykres w aplikacji.
        st.plotly_chart(fig, use_container_width=True)


# Prawa kolumna dla struktury według dawki.
with right:

    # Sprawdzamy, czy istnieje kolumna `dawka2`.
    if "dawka2" in df_filt.columns:

        # Dodajemy podtytuł sekcji dawki.
        st.subheader("💊 Struktura wg dawki")


        # Grupujemy dane według dawki
        # i sumujemy liczbę przypadków.
        dawka = (
            df_filt.groupby("dawka2")[kolumna_wagi]
            .sum()
            .reset_index()
            .rename(columns={kolumna_wagi: "liczba"})
        )


        # Tworzymy wykres kołowy typu donut dla dawki.
        fig = px.pie(
            dawka,
            names="dawka2",
            values="liczba",
            hole=0.58,
            title="Udział przypadków wg dawki"
        )


        # Pokazujemy procent i nazwę kategorii wewnątrz wykresu.
        fig.update_traces(textposition="inside", textinfo="percent+label")

        # Stosujemy wspólny layout.
        fig = ustaw_layout(fig, wysokosc=460)


        # Wyświetlamy wykres.
        st.plotly_chart(fig, use_container_width=True)


# ============================================================
# WYKRES 6 — HEATMAPA
# ============================================================

# Sprawdzamy, czy mamy kolumny potrzebne do heatmapy.
# Heatmapa ma pokazać zależność między kategorią wieku a dawką.
if "kat_wiek" in df_filt.columns and "dawka2" in df_filt.columns:

    # Dodajemy podtytuł sekcji heatmapy.
    st.subheader("🔥 Heatmapa: kategoria wieku × dawka")


    # Grupujemy dane według kategorii wieku i dawki.
    # Dla każdej kombinacji liczymy sumę przypadków.
    heat = (
        df_filt.groupby(["kat_wiek", "dawka2"])[kolumna_wagi]
        .sum()
        .reset_index()
    )


    # Tworzymy tabelę przestawną.
    # Wiersze będą kategoriami wieku,
    # kolumny będą dawkami,
    # a wartościami będzie liczba przypadków.
    pivot = heat.pivot_table(
        index="kat_wiek",
        columns="dawka2",
        values=kolumna_wagi,
        aggfunc="sum",
        fill_value=0
    )


    # Tworzymy heatmapę za pomocą Plotly.
    # `px.imshow()` pokazuje tabelę liczbową jako kolorową mapę.
    # `text_auto=True` pokazuje liczby w komórkach.
    # `aspect="auto"` pozwala automatycznie dopasować proporcje.
    fig = px.imshow(
        pivot,
        text_auto=True,
        aspect="auto",
        color_continuous_scale="Turbo",
        title="Liczba przypadków według kategorii wieku i dawki"
    )


    # Stosujemy wspólny wygląd wykresów.
    fig = ustaw_layout(fig, wysokosc=600)


    # Wyświetlamy heatmapę w aplikacji.
    st.plotly_chart(fig, use_container_width=True)


# ============================================================
# WYKRES 7 — TREEMAP
# ============================================================

# Tworzymy listę kolumn, które mogą zostać użyte w treemapie.
# Treemap pokazuje hierarchiczną strukturę danych,
# więc potrzebujemy co najmniej dwóch kolumn kategorycznych.
# Z listy wybieramy tylko te kolumny,
# które faktycznie istnieją w przefiltrowanym DataFrame.
mozliwe_kolumny_treemap = [
    col for col in ["woj_nazwa", "producent2", "dawka2"]
    if col in df_filt.columns
]


# Sprawdzamy, czy mamy co najmniej dwie kolumny do treemapy.
# Jedna kolumna byłaby zbyt płaska,
# a treemap najlepiej działa jako struktura wielopoziomowa.
if len(mozliwe_kolumny_treemap) >= 2:

    # Dodajemy podtytuł sekcji treemapy.
    st.subheader("🌳 Treemap: struktura przypadków")


    # Grupujemy dane według dostępnych kolumn treemapy.
    # Na przykład może to być:
    # województwo -> producent -> dawka.
    # Następnie sumujemy liczbę przypadków dla każdej kombinacji.
    treemap_df = (
        df_filt.groupby(mozliwe_kolumny_treemap)[kolumna_wagi]
        .sum()
        .reset_index()
        .rename(columns={kolumna_wagi: "liczba"})
    )


    # Tworzymy wykres treemap.
    # `path=mozliwe_kolumny_treemap` określa hierarchię kategorii.
    # `values="liczba"` określa wielkość prostokątów.
    # `color="liczba"` oznacza, że kolor też zależy od liczby przypadków.
    fig = px.treemap(
        treemap_df,
        path=mozliwe_kolumny_treemap,
        values="liczba",
        color="liczba",
        color_continuous_scale="Viridis",
        title="Hierarchiczna struktura przypadków"
    )


    # Stosujemy wspólny wygląd wykresu.
    fig = ustaw_layout(fig, wysokosc=650)


    # Wyświetlamy treemapę.
    st.plotly_chart(fig, use_container_width=True)


# ============================================================
# TABELA DANYCH
# ============================================================

# Tworzymy rozwijaną sekcję z podglądem danych.
# `st.expander()` pozwala ukryć większą tabelę,
# żeby nie zajmowała miejsca od razu po wejściu na stronę.
with st.expander("📋 Podgląd danych po filtrach"):

    # Wyświetlamy pierwsze 500 wierszy przefiltrowanych danych.
    # `st.dataframe()` pokazuje interaktywną tabelę.
    # `use_container_width=True` dopasowuje tabelę do szerokości strony.
    st.dataframe(df_filt.head(500), use_container_width=True)


# Tworzymy drugą rozwijaną sekcję,
# tym razem z podstawowymi informacjami o kolumnach.
with st.expander("📊 Podstawowe informacje o kolumnach"):

    # Tworzymy DataFrame `opis`,
    # który opisuje kolumny w aktualnie przefiltrowanych danych.
    opis = pd.DataFrame({

        # Kolumna `kolumna` zawiera nazwy kolumn z DataFrame.
        "kolumna": df_filt.columns,

        # Kolumna `typ` zawiera typ danych każdej kolumny,
        # na przykład `int64`, `float64`, `object` albo `datetime64`.
        # Używamy `str(t)`, żeby typ był pokazany jako tekst.
        "typ": [str(t) for t in df_filt.dtypes],

        # Kolumna `braki` zawiera liczbę brakujących wartości w każdej kolumnie.
        # `df_filt.isna().sum()` zlicza braki danych kolumnami.
        "braki": df_filt.isna().sum().values,

        # Kolumna `braki_%` zawiera procent braków danych.
        # Dzielimy liczbę braków przez liczbę wierszy.
        # `max(len(df_filt), 1)` zabezpiecza przed dzieleniem przez zero,
        # gdyby po filtrach nie został żaden rekord.
        # `.round(2)` zaokrągla wynik do dwóch miejsc po przecinku.
        "braki_%": (df_filt.isna().sum().values / max(len(df_filt), 1) * 100).round(2)
    })


    # Wyświetlamy tabelę z opisem kolumn.
    # Dzięki temu użytkownik może szybko sprawdzić typy danych i braki.
    st.dataframe(opis, use_container_width=True)