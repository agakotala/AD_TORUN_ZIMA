# Importujemy moduł `random`, czyli gotowy zestaw funkcji dostępny w Pythonie.
# Moduł ten służy do pracy z losowością, na przykład do losowania liczb.
# Dzięki temu nie musimy sami pisać mechanizmu losowania liczby,
# tylko korzystamy z gotowego narzędzia.
import random


# Tworzymy zmienną `tajna`, w której zapisujemy losową liczbę.
# Funkcja `random.randint(1, 10)` losuje jedną liczbę całkowitą
# z podanego zakresu.
# Pierwszy argument, czyli `1`, oznacza najmniejszą możliwą liczbę.
# Drugi argument, czyli `10`, oznacza największą możliwą liczbę.
# Ważne: w przypadku `randint()` obie granice są wliczane,
# więc program może wylosować zarówno 1, jak i 10.
# Wylosowana liczba zostaje zapisana do zmiennej `tajna`.
# Użytkownik jej nie widzi, bo ma ją odgadnąć.
tajna = random.randint(1, 10)


# Pętla `while True` tworzy pętlę nieskończoną.
# Oznacza to, że kod znajdujący się w środku będzie wykonywał się ciągle,
# dopóki sami nie przerwiemy pętli instrukcją `break`.
# W tym programie pętla jest potrzebna po to,
# aby użytkownik mógł zgadywać liczbę wiele razy,
# aż w końcu poda poprawną odpowiedź.
while True:

    # Funkcja `input("Zgadnij liczbę od 1 do 10: ")` wyświetla komunikat
    # i czeka, aż użytkownik wpisze swoją odpowiedź z klawiatury.
    # Dane zwrócone przez `input()` zawsze są tekstem, czyli typem `str`,
    # nawet jeśli użytkownik wpisze cyfrę.
    # Funkcja `int(...)` zamienia ten tekst na liczbę całkowitą,
    # aby można było porównać ją z wylosowaną liczbą.
    # Wynik zostaje zapisany do zmiennej `proba`.
    proba = int(input("Zgadnij liczbę od 1 do 10: "))

    # Instrukcja `if` sprawdza warunek logiczny.
    # Tutaj sprawdzamy, czy liczba wpisana przez użytkownika,
    # czyli `proba`, jest taka sama jak liczba wylosowana przez komputer,
    # czyli `tajna`.
    # Operator `==` oznacza porównanie dwóch wartości.
    # Nie należy go mylić z pojedynczym `=`,
    # które służy do przypisywania wartości do zmiennej.
    if proba == tajna:

        # Ta linijka wykona się tylko wtedy,
        # gdy warunek `proba == tajna` będzie prawdziwy.
        # Oznacza to, że użytkownik odgadł wylosowaną liczbę.
        # Funkcja `print()` wypisuje komunikat na ekranie.
        print("Brawo! Zgadłeś!")

        # Instrukcja `break` natychmiast przerywa działanie najbliższej pętli.
        # Tutaj kończy pętlę `while True`,
        # ponieważ użytkownik podał poprawną liczbę
        # i gra nie musi już prosić o kolejne próby.
        break

    # Blok `else` wykona się wtedy,
    # gdy warunek z instrukcji `if` nie będzie prawdziwy.
    # W tym przypadku oznacza to,
    # że użytkownik podał inną liczbę niż ta wylosowana przez komputer.
    else:

        # Program informuje użytkownika,
        # że jego odpowiedź była błędna.
        # Ponieważ w tym bloku nie ma instrukcji `break`,
        # pętla rozpocznie się od nowa
        # i użytkownik będzie mógł wpisać kolejną próbę.
        print("Spróbuj jeszcze raz")