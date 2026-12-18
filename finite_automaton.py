transitions = {
    0: {"a": 1, "b": 0},
    1: {"a": 1, "b": 2},
    2: {"a": 3, "b": 0},
    3: {"a": 3, "b": 3}
}


def contains_aba(word):
    state = 0

    for letter in word:
        if letter not in transitions[state]:
            return False
        state = transitions[state][letter]

    return state == 3


for word in ["aababa", "abbab", "aba"]:
    print(word, "->", contains_aba(word))
