
letters = ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L", "M", "N", "O", "P", "Q", "R", "S", "T", "U", "V", "W", "X", "Y", "Z"]
points = [1, 3, 3, 2, 1, 4, 2, 4, 1, 8, 5, 1, 3, 1, 1, 3, 10, 1, 1, 1, 1, 4, 4, 8, 4, 10]


# 1) Create a dictionary mapping letters -> points
letter_to_points = {letter: point for letter, point in zip(letters, points)}

# 2) Add blank tile
letter_to_points[" "] = 0


# 3-6) Score a word
def score_word(word):
    point_total = 0

    # make it handle lowercase too
    word = word.upper()

    for char in word:
        point_total += letter_to_points.get(char, 0)

    return point_total


# 7-8) Test score_word with "BROWNIE"
brownie_points = score_word("BROWNIE")
print("BROWNIE points:", brownie_points)  # expected 15


# 9) Create player_to_words
player_to_words = {
    "player1": ["BLUE", "TENNIS", "EXIT"],
    "wordNerd": ["EARTH", "EYES", "MACHINE"],
    "Lexi Con": ["ERASER", "BELLY", "HUSKY"],
    "Prof Reader": ["ZAP", "COMA", "PERIOD"]
}

# 10) Create empty player_to_points
player_to_points = {}


# 15) update_point_totals(): recalculate all scores
def update_point_totals():
    for player, words in player_to_words.items():
        total = 0
        for word in words:
            total += score_word(word)
        player_to_points[player] = total


# 15) play_word(): add a word to a player's list and update totals
def play_word(player, word):
    # if player not found, create a new entry
    if player not in player_to_words:
        player_to_words[player] = []

    player_to_words[player].append(word)
    update_point_totals()


# 11-14) Calculate initial standings and print
update_point_totals()

print("\nCurrent Standings:")
print(player_to_points)


print("\n--- After playing new words ---")
play_word("player1", "APPLE")
play_word("Lexi Con", "quiz")  
play_word("newPlayer", "HELLO")

print("Updated Standings:")
print(player_to_points)

print("\nWords played:")
print(player_to_words)