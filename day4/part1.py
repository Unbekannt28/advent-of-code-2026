def matches(pattern, string) -> bool:
    for i, char in enumerate(string):
        if char != '?' and char != pattern[i % len(pattern)]:
            return False
    return True

def get_alph(string):
    alph = set()
    for char in string:
        if char != '?' and char not in alph:
            alph.add(char)
    return alph

def get_permutations(alph, length):
    permutations = []
    previous = [""]

    for i in range(length):
        current = []
        for word in previous:
            for char in alph:
                current.append(word + char)
        permutations += current
        previous = current

    return permutations

total_length = 0

with open("input.txt", "r") as f:
    barcodes = f.readlines()
    
    for barcode in barcodes:
        barcode = barcode.strip('\n')
        alph = get_alph(barcode)

        # barcodes, that only consist of ?
        if len(alph) == 0:
            total_length += 1
            continue

        gefunden = False
        # all other barcodes
        for p in get_permutations(alph, len(barcode)):
            if matches(p, barcode):
                total_length += len(p)
                gefunden = True
                break
        if not gefunden:
            print(barcode, "nichts gefunden")

print(total_length)