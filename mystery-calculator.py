CARD_0 = [
    [1, 3, 5, 7, 9, 11, 13, 15],
    [17, 19, 21, 23, 25, 27, 29, 31],
    [33, 35, 37, 39, 41, 43, 45, 47],
    [49, 51, 53, 55, 57, 59, 61, 63],
]

CARD_1 = [
    [2, 3, 6, 7, 10, 11, 14, 15],
    [18, 19, 22, 23, 26, 27, 30, 31],
    [34, 35, 38, 39, 42, 43, 46, 47],
    [50, 51, 54, 55, 58, 59, 62, 63],
]

CARD_2 = [
    [4, 5, 6, 7, 12, 13, 14, 15],
    [20, 21, 22, 23, 28, 29, 30, 31],
    [36, 37, 38, 39, 44, 45, 46, 47],
    [52, 53, 54, 55, 60, 61, 62, 63],
]

CARD_3 = [
    [8, 9, 10, 11, 12, 13, 14, 15],
    [24, 25, 26, 27, 28, 29, 30, 31],
    [40, 41, 42, 43, 44, 45, 46, 47],
    [56, 57, 58, 59, 60, 61, 62, 63],
]

CARD_4 = [
    [16, 17, 18, 19, 20, 21, 22, 23],
    [24, 25, 26, 27, 28, 29, 30, 31],
    [48, 49, 50, 51, 52, 53, 54, 55],
    [56, 57, 58, 59, 60, 61, 62, 63],
]

CARD_5 = [
    [32, 33, 34, 35, 36, 37, 38, 39],
    [40, 41, 42, 43, 44, 45, 46, 47],
    [48, 49, 50, 51, 52, 53, 54, 55],
    [56, 57, 58, 59, 60, 61, 62, 63],
]

DECK = [CARD_0, CARD_1, CARD_2, CARD_3, CARD_4, CARD_5]


def select_number(deck: list[list[list[int]]]) -> int:
    card_num = 1
    print("Select one number from any one card")
    for card in deck:
        print(f"\nCard: {card_num}")
        for row in card:
            print(row)
        card_num += 1

    while True:
        try:
            player_card = int(
                input("\nPlease Enter the number of the card your number is on: ")
            )
            if player_card not in range(1, 7):
                print("\nSelect a card between one and six")
                continue
            return player_card - 1
        except ValueError:
            print("\nThat is not a number")


def cards_with_number(deck: list[list[list[int]]], player_card: int) -> list[bool]:
    has_number = []
    for index, card in enumerate(deck):
        if index == player_card:
            has_number.append(True)
            continue
        for row in card:
            print(row)
        while True:
            num_in_card = input("\nIs your number on this card? (Y/N): ").lower()
            if num_in_card in ["y", "yes"]:
                has_number.append(True)
                break
            elif num_in_card in ["n", "no"]:
                has_number.append(False)
                break
            else:
                continue
    return has_number


def calculate_number(deck: list[list[list[int]]], has_number: list[bool]) -> int:
    mystery_number = 0
    for index, card in enumerate(deck):
        if has_number[index]:
            mystery_number += card[0][0]
    return mystery_number


def main():
    player_chose_card = select_number(DECK)
    has_number = cards_with_number(DECK, player_chose_card)
    print(f"\nYour number is: {calculate_number(DECK, has_number)}")


if __name__ == "__main__":
    main()
