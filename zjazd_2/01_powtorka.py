# Pętla `for` służy do powtarzania wybranego fragmentu kodu określoną liczbę razy.
# Zmienna `i` będzie po kolei przyjmować wartości wygenerowane przez funkcję `range(1, 11)`.
# Funkcja `range(1, 11)` tworzy zakres liczb od 1 do 10.
# Ważne: druga liczba, czyli `11`, nie jest wliczana do zakresu.
# Oznacza to, że pętla wykona się dla wartości: 1, 2, 3, 4, 5, 6, 7, 8, 9 oraz 10.
# W tym programie pętla służy do wypisania tabliczki mnożenia przez 5.
for i in range(1, 11):

    # W tej linijce obliczany jest wynik mnożenia liczby 5 przez aktualną wartość zmiennej `i`.
    # Za każdym obrotem pętli zmienna `i` ma inną wartość.
    # Na przykład przy pierwszym obrocie pętli `i` wynosi 1, więc `wynik` będzie równy 5 * 1.
    # Przy drugim obrocie `i` wynosi 2, więc `wynik` będzie równy 5 * 2.
    # Obliczona wartość zostaje zapisana do zmiennej `wynik`.
    wynik = 5 * i

    # Funkcja `print()` wypisuje tekst na ekranie.
    # Litera `f` przed cudzysłowem oznacza tak zwany f-string,
    # czyli specjalny zapis tekstu, do którego można wstawiać wartości zmiennych.
    # Fragment `{i}` zostanie zastąpiony aktualną wartością zmiennej `i`.
    # Fragment `{wynik}` zostanie zastąpiony aktualną wartością zmiennej `wynik`.
    # Dzięki temu program wypisze działanie mnożenia w czytelnej formie,
    # na przykład: `5 x 1 = 5`, potem `5 x 2 = 10`, aż do `5 x 10 = 50`.
    print(f"5 x {i} = {wynik}")