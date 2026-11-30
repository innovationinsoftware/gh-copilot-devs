def parse_int_list(s: str, result: list[int] = []) -> list[int]:
    for x in s.split(","):
        if x.strip():
            result.append(int(float(x)))
    return result