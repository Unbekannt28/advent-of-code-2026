# Solution only works with infinite time :(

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

total_length = 0

with open("input.txt", "r") as f:
    barcodes = f.readlines()

    big_barcode = ""
    
    for barcode in barcodes:
        barcode = barcode.strip('\n')
        big_barcode += barcode

    alph = get_alph(big_barcode)

    # barcodes, that only consist of ?
    if len(alph) == 0:
        total_length = 1

    # all other barcodes
    permutations = []
    previous = [""]

    for i in range(len(big_barcode)):
        current = []
        print(i)
        for word in previous:
            for char in alph:
                current.append(word + char)
                if matches(current[-1], big_barcode):
                    total_length = len(current[-1])
                    print(total_length)
                    exit()
        permutations += current
        previous = current

print(total_length)