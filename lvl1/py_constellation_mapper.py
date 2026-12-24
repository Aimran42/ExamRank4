def constellation_mapper(stars: list[tuple[int, int]], dim: int) -> list[str]:
    out = []
    for i in range(dim):
        s = ""
        for j in range(dim):
            if (i, j) in stars:
                s += '*'
            else:
                s += '.'
        out.append(s)
    return out
