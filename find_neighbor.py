def count_svikare_i_grannskap(grid, rad, kol):
    if not grid or not grid[0]:
        raise ValueError("grid får inte vara tomt")

    n_rader = len(grid)
    n_kol = len(grid[0])

    if not (0 <= rad < n_rader) or not (0 <= kol < n_kol):
        raise IndexError(f"cellen ({rad}, {kol}) ligger utanför rutnätet")

    antal = 0
    for dr in (-1, 0, 1):
        for dk in (-1, 0, 1):
            if dr == 0 and dk == 0:
                continue
            r, k = rad + dr, kol + dk
            if 0 <= r < n_rader and 0 <= k < n_kol:
                varde = grid[r][k]
                if varde not in (0, 1):
                    raise ValueError(f"ogiltigt värde {varde!r} i grid[{r}][{k}], måste vara 0 eller 1")
                if varde == 1:
                    antal += 1
    return antal
