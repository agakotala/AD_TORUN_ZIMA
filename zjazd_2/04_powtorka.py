# Importujemy moduł `random`, czyli gotowy moduł dostępny w Pythonie.
# Moduł `random` służy do losowania różnych wartości,
# na przykład liczb całkowitych, liczb zmiennoprzecinkowych
# albo losowych elementów z listy.
# W tym programie będzie potrzebny do wylosowania tajnej liczby,
# którą użytkownik będzie próbował zgadnąć.
import random


# Tworzymy zmienną `tajna`, w której zapisujemy losową liczbę całkowitą.
# Funkcja `random.randint(1, 100)` losuje liczbę z zakresu od 1 do 100.
# Ważne: w funkcji `randint()` obie granice są wliczane,
# czyli komputer może wylosować zarówno 1, jak i 100.
# Użytkownik nie widzi tej liczby,
# ponieważ jego zadaniem jest jej odgadnięcie.
tajna = random.randint(1, 100)


# Pętla `while True` tworzy pętlę nieskończoną.
# Oznacza to, że kod znajdujący się wewnątrz pętli
# będzie wykonywał się cały czas,
# dopóki program nie trafi na instrukcję `break`.
# W tym programie pętla jest potrzebna,
# ponieważ użytkownik powinien mieć możliwość zgadywania wiele razy,
# aż w końcu poda poprawną liczbę.
while True:

    # Blok `try` służy do uruchomienia kodu,
    # w którym może pojawić się błąd.
    # Tutaj błędem może być sytuacja,
    # w której użytkownik zamiast liczby wpisze tekst,
    # na przykład "abc" albo "kot".
    # Dzięki `try` program nie zakończy się od razu błędem,
    # tylko będzie mógł ten problem obsłużyć.
    try:

        # Funkcja `input("Zgadnij liczbę od 1 do 100: ")`
        # wyświetla użytkownikowi komunikat
        # i czeka, aż wpisze on coś z klawiatury.
        # Dane zwrócone przez `input()` zawsze są tekstem,
        # czyli mają typ `str`, nawet jeśli użytkownik wpisze cyfry.
        # Funkcja `int(...)` próbuje zamienić wpisany tekst
        # na liczbę całkowitą.
        # Jeśli użytkownik wpisze poprawną liczbę, na przykład `25`,
        # zostanie ona zapisana do zmiennej `proba`.
        proba = int(input("Zgadnij liczbę od 1 do 100: "))

    # Blok `except ValueError` wykona się wtedy,
    # gdy w bloku `try` pojawi się błąd typu `ValueError`.
    # W tym programie taki błąd wystąpi,
    # gdy `int(...)` nie będzie w stanie zamienić tekstu na liczbę.
    # Przykład: `int("abc")` spowoduje błąd,
    # bo tekst `"abc"` nie jest poprawną liczbą całkowitą.
    except ValueError:

        # Wyświetlamy użytkownikowi komunikat,
        # że powinien wpisać liczbę, a nie zwykły tekst.
        # Dzięki temu użytkownik wie, co zrobił źle
        # i jak powinien poprawić swoją odpowiedź.
        print("Wpisz liczbę, nie tekst")

        # Instrukcja `continue` pomija resztę aktualnego obrotu pętli
        # i wraca na sam początek pętli `while`.
        # Oznacza to, że jeśli użytkownik wpisał tekst zamiast liczby,
        # program nie będzie porównywał tej wartości z tajną liczbą,
        # tylko od razu zapyta użytkownika ponownie.
        continue


    # Ten warunek sprawdza, czy liczba wpisana przez użytkownika
    # jest mniejsza od liczby wylosowanej przez komputer.
    # Operator `<` oznacza "mniejsze niż".
    # Jeśli ten warunek jest prawdziwy,
    # oznacza to, że użytkownik podał za małą liczbę.
    if proba < tajna:

        # Program informuje użytkownika,
        # że jego liczba była za mała.
        # Ponieważ po tej linijce nie ma instrukcji `break`,
        # pętla wykona się ponownie
        # i użytkownik będzie mógł podać kolejną próbę.
        print("Za mała! Spróbuj jeszcze raz")


    # Instrukcja `elif` oznacza "w przeciwnym razie, jeśli".
    # Ten warunek zostanie sprawdzony tylko wtedy,
    # gdy poprzedni warunek `proba < tajna` był fałszywy.
    # Tutaj program sprawdza, czy liczba wpisana przez użytkownika
    # jest większa od liczby wylosowanej przez komputer.
    # Operator `>` oznacza "większe niż".
    elif proba > tajna:

        # Program informuje użytkownika,
        # że jego liczba była za duża.
        # Tak samo jak wcześniej, nie ma tutaj instrukcji `break`,
        # więc gra trwa dalej i użytkownik może zgadywać ponownie.
        print("Za duża! Spróbuj jeszcze raz")


    # Blok `else` wykona się wtedy,
    # gdy żaden z wcześniejszych warunków nie był prawdziwy.
    # Skoro liczba nie jest mniejsza od tajnej
    # i nie jest większa od tajnej,
    # to oznacza, że musi być jej równa.
    # Czyli użytkownik odgadł poprawną liczbę.
    else:

        # Wyświetlamy komunikat gratulacyjny,
        # ponieważ użytkownik podał dokładnie tę samą liczbę,
        # którą wcześniej wylosował komputer.
        print("Brawo! Zgadłeś")

        # Instrukcja `break` kończy działanie najbliższej pętli.
        # W tym przypadku przerywa pętlę `while True`,
        # ponieważ gra została zakończona sukcesem
        # i nie trzeba już pytać użytkownika o kolejne liczby.
        break