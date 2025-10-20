def get_middle_char(word: str) -> str:
    length = len(word)
    mid = length // 2
    return word[mid - (length+1)%2 : mid + 1]
