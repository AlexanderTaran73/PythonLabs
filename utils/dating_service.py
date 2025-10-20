def make_pairs(boys: list[str], girls: list[str]):
    if len(boys) != len(girls):
        return "Внимание, кто-то может остаться без пары."
    return list(zip(sorted(boys), sorted(girls)))
