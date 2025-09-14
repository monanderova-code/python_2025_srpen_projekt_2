import random
import time

# funkce pro vygenerování hledaného čísla pro jednotlivou hru


def generuj_cislo() -> str:
    """
    Generuje náhodné 4-místné číslo s unikátními číslicemi,
    a první číslice není nula.
    """
    cisla = list("0123456789")
    prvni_cislo = random.choice(cisla[1:])  # první číslo nesmí být 0
    zbytek = cisla.copy()
    zbytek.remove(prvni_cislo)
    dalsi_tri_cisla = random.sample(zbytek, 3)  # vybere 3 různé číslice
    return prvni_cislo + "".join(dalsi_tri_cisla)


# funkce pro validaci čísla hádaného hráčem


def validuj_vstup(vstup: str) -> bool:
    """
    Kontroluje, zda vstup hráče splňuje podmínky:
    4 číslice, unikátní číslice, nezačíná nulou.
    """
    if not vstup.isdigit():
        print("Enter a 4-digit number. Try again.")
        return False
    if len(vstup) != 4:
        print("Enter a 4-digit number. Try again.")
        return False
    if vstup[0] == "0":
        print("Number cannot start with 0. Try again.")
        return False
    if len(set(vstup)) != 4:
        print("Numbers have to be unique. Try again.")
        return False
    return True


# funkce pro vyhodnocení pokusu


def vyhodnot_pokus(hledane: str, pokus: str) -> tuple[int, int]:
    """
    Porovná hledané číslo s pokusem hráče.
    Vrací počet bulls (správné číslo na správné pozici)
    a cows (správné číslo na špatné pozici).
    """
    bulls = sum(h == p for h, p in zip(hledane, pokus))
    cows = sum((p in hledane) for p in pokus) - bulls
    return bulls, cows


def play_game() -> None:
    """
    Spustí hru Bulls and Cows.
    """
    hledane_cislo = generuj_cislo()
    print(hledane_cislo)
    start_time = time.time()  # spouští stopování času v sekundách
    pocet_pokusu = 0

    print(
        "Hi there!\n"
        "-----------------------------------------------\n"
        "I've generated a random 4 digit number for you.\n"
        "Let's play a bulls and cows game.\n"
        "-----------------------------------------------"
    )

    while True:
        pokus = input("Enter a number: ")
        if not validuj_vstup(pokus):
            continue  # neplatný vstup, zadej číslo znovu
        pocet_pokusu += 1
        bulls, cows = vyhodnot_pokus(hledane_cislo, pokus)

        # pokud hráč uhodne celé číslo

        if bulls == 4:
            end_time = time.time()  # zastavuje stopování času v sekundách
            elapsed = end_time - start_time
            minutes = int(elapsed // 60)
            seconds = int(elapsed % 60)
            print(
                f">>> {pokus}\n"
                f"Correct! You've guessed the right number {hledane_cislo} "
                f"in {pocet_pokusu} {'guess' if pocet_pokusu == 1 else 'guesses'}.\n"
                f"Time taken: {minutes} min {seconds} sec.\n"
                "That's amazing!"
            )
            break
        else:
            # nesprávný pokus, zobrazí bulls a cows a další pokus

            bulls_text = f"{bulls} bull" + ("s" if bulls != 1 else "")
            cows_text = f"{cows} cow" + ("s" if cows != 1 else "")
            print(f">>> {pokus}\n{bulls_text}, {cows_text}")


def main() -> None:
    """
    Hlavní smyčka hry s možností opakování hry.
    """
    while True:
        play_game()
        again = input("Do you want to play again? (yes/no): ").lower()
        if again != "yes":
            print("Thanks for playing! Goodbye!")
            break


if __name__ == "__main__":
    main()
