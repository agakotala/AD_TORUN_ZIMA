# Pętla `while True` tworzy pętlę nieskończoną.
# Oznacza to, że kod znajdujący się wewnątrz tej pętli będzie wykonywał się ciągle,
# dopóki program nie natrafi na instrukcję `break`, która ręcznie przerwie pętlę.
# W tym programie pętla służy do tego, aby pytać użytkownika o wiek tak długo,
# aż poda wartość, którą uznamy za poprawną.
while True:

    # Funkcja `input("Podaj swój wiek: ")` wyświetla użytkownikowi komunikat
    # i czeka, aż użytkownik wpisze jakąś wartość z klawiatury.
    # Dane pobrane przez `input()` zawsze są tekstem, czyli mają typ `str`,
    # nawet jeśli użytkownik wpisze same cyfry.
    # Funkcja `int(...)` próbuje zamienić ten tekst na liczbę całkowitą.
    # Po zamianie liczba zostaje zapisana do zmiennej `wiek`.
    wiek = int(input("Podaj swój wiek: "))

    # Instrukcja warunkowa `if` sprawdza, czy podany wiek jest mniejszy od zera.
    # Operator `<` oznacza "mniejsze niż".
    # Wiek ujemny, na przykład -5, nie ma sensu w rzeczywistości,
    # dlatego traktujemy taką wartość jako błędne dane.
    if wiek < 0:

        # Ta linijka wykona się tylko wtedy, gdy warunek `wiek < 0` będzie prawdziwy.
        # Funkcja `print()` wypisuje komunikat na ekranie.
        # Program informuje użytkownika, że podał błędny wiek.
        # Ponieważ nie ma tutaj instrukcji `break`, pętla zacznie się od początku
        # i użytkownik ponownie zostanie poproszony o podanie wieku.
        print("Błędny wiek, wprowadź poprawny wiek")

    # Blok `else` wykona się wtedy, gdy warunek z `if` nie zostanie spełniony.
    # Czyli tutaj `else` oznacza sytuację, w której wiek nie jest mniejszy od zera.
    # Innymi słowy: użytkownik podał liczbę równą 0 albo większą od 0.
    else:

        # Instrukcja `break` przerywa działanie najbliższej pętli.
        # W tym przypadku kończy pętlę `while True`.
        # Program wychodzi z pętli, ponieważ podany wiek został uznany za poprawny.
        break


# Ten warunek wykonuje się dopiero po zakończeniu pętli.
# Oznacza to, że w tym miejscu program ma już poprawną wartość w zmiennej `wiek`.
# Instrukcja `if wiek < 15` sprawdza, czy użytkownik ma mniej niż 15 lat.
# Jeśli warunek jest prawdziwy, użytkownik zostanie zaliczony do kategorii dziecka.
if wiek < 15:

    # Ta linijka wypisuje komunikat dla osoby, której wiek jest mniejszy niż 15.
    # Przykładowo zadziała dla wieku 0, 7, 10 albo 14.
    print("Jesteś dzieckiem")


# Instrukcja `elif` oznacza "w przeciwnym razie, jeśli".
# Ten warunek sprawdzany jest tylko wtedy, gdy wcześniejszy warunek `wiek < 15`
# okazał się fałszywy.
# Tutaj program sprawdza, czy wiek jest mniejszy niż 18.
# Ponieważ osoby poniżej 15 lat zostały już obsłużone wcześniej,
# ten fragment dotyczy w praktyce wieku od 15 do 17 lat.
elif wiek < 18:

    # Ta linijka wypisuje komunikat dla osoby, która ma mniej niż 18 lat,
    # ale jednocześnie ma co najmniej 15 lat.
    # Czyli w tym programie chodzi o osoby w wieku 15, 16 albo 17 lat.
    print("Jesteś niepełnoletni")


# Ten warunek sprawdza, czy wartość zmiennej `wiek` jest dokładnie równa 18.
# Operator `==` służy do porównywania dwóch wartości.
# Nie należy go mylić z pojedynczym znakiem `=`,
# który służy do przypisywania wartości do zmiennej.
elif wiek == 18:

    # Ta linijka wykona się tylko wtedy, gdy użytkownik poda dokładnie liczbę 18.
    # Program wypisuje osobny komunikat dla tego konkretnego przypadku.
    print("Masz dokładnie 18 lat")


# Ten warunek sprawdza, czy wiek jest mniejszy lub równy 60.
# Operator `<=` oznacza "mniejsze lub równe".
# Ponieważ wcześniejsze warunki obsłużyły już osoby poniżej 18 lat
# oraz osoby mające dokładnie 18 lat,
# ten fragment w praktyce dotyczy osób w wieku od 19 do 60 lat włącznie.
elif wiek <= 60:

    # Ta linijka wypisuje komunikat dla osoby dorosłej.
    # W tym programie za dorosłą uznajemy osobę, która ma od 19 do 60 lat.
    print("Jesteś dorosły")


# Blok `else` wykonuje się wtedy, gdy żaden wcześniejszy warunek nie był prawdziwy.
# Skoro wiek nie był mniejszy niż 15,
# nie był mniejszy niż 18,
# nie był równy 18
# i nie był mniejszy lub równy 60,
# to oznacza, że musi być większy niż 60.
else:

    # Ta linijka wypisuje komunikat dla osoby, która ma więcej niż 60 lat.
    # Przykładowo zadziała dla wieku 61, 70, 85 albo 100.
    print("Jesteś seniorem")