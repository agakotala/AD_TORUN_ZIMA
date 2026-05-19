# Tworzymy zmienną `x` i zapisujemy w niej liczbę 10.
# Zmienna to takie miejsce w pamięci programu,
# w którym możemy przechowywać jakąś wartość.
# W tym przypadku `x` będzie licznikiem,
# czyli wartością, która będzie się zmieniać w trakcie działania pętli.
x = 10


# Pętla `while` wykonuje swój kod tak długo,
# jak długo podany po niej warunek jest prawdziwy.
# Warunek `x > 0` oznacza: "wykonuj pętlę, dopóki x jest większe od zera".
# Na początku `x` wynosi 10, więc warunek jest prawdziwy
# i program wchodzi do środka pętli.
while x > 0:

    # Funkcja `print(x)` wypisuje aktualną wartość zmiennej `x` na ekranie.
    # Ponieważ ta linijka znajduje się wewnątrz pętli,
    # zostanie wykonana przy każdym jej obrocie.
    # Najpierw wypisze 10, potem 9, potem 8,
    # i tak dalej, aż do 1.
    print(x)

    # Zapis `x -= 1` oznacza skróconą wersję zapisu `x = x - 1`.
    # Czyli program bierze aktualną wartość zmiennej `x`,
    # odejmuje od niej 1,
    # a następnie zapisuje nowy wynik z powrotem do tej samej zmiennej `x`.
    # Dzięki temu licznik zmniejsza się po każdym obrocie pętli.
    # Gdy `x` spadnie do 0, warunek `x > 0` stanie się fałszywy
    # i pętla zakończy działanie.
    x -= 1