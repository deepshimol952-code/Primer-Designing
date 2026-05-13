
#PRIMER DESIGN TOOL

sequence = input("Enter DNA Sequence: ").upper()
sequence = sequence.replace(" ", "").replace("\n", "")
PRIMER_LENGTH = 20
forward_primer = sequence[:PRIMER_LENGTH]
def reverse_complement(seq):
    complement = {
        'A': 'T',
        'T': 'A',
        'G': 'C',
        'C': 'G'
    }

    reversed_seq = seq[::-1]

    return ''.join(complement[base] for base in reversed_seq)
reverse_part = sequence[-PRIMER_LENGTH:]
reverse_primer = reverse_complement(reverse_part)
def gc_content(seq):
    g = seq.count('G')
    c = seq.count('C')

    gc_percent = ((g + c) / len(seq)) * 100

    return round(gc_percent, 2)
def melting_temp(seq):
    a = seq.count('A')
    t = seq.count('T')
    g = seq.count('G')
    c = seq.count('C')

    tm = 2 * (a + t) + 4 * (g + c)

    return tm
def check_length(seq):
    length = len(seq)

    if 18 <= length <= 24:
        return "Good Primer Length"
    else:
        return "Bad Primer Length"
def gc_clamp(seq):
    if seq[-1] in ['G', 'C']:
        return "Good GC Clamp"
    else:
        return "No GC Clamp"
def repeated_bases(seq):

    bad_patterns = [
        'AAAA',
        'TTTT',
        'GGGG',
        'CCCC'
    ]

    for pattern in bad_patterns:
        if pattern in seq:
            return "Repeated Bases Found"

    return "No Repeated Bases"

def hairpin_check(seq):

    reverse_seq = reverse_complement(seq)

    for i in range(4):
        small_part = seq[i:i+4]

        if small_part in reverse_seq:
            return "Possible Hairpin Risk"

    return "Low Hairpin Risk"

def self_dimer(seq):

    reverse_seq = reverse_complement(seq)

    matches = 0

    for base in seq:
        if base in reverse_seq:
            matches += 1

    if matches > len(seq) / 2:
        return "Possible Self-Dimer"
    else:
        return "Low Self-Dimer Risk"

def primer_score(seq):

    score = 0

    gc = gc_content(seq)

    tm = melting_temp(seq)

    if 40 <= gc <= 60:
        score += 2

    if 50 <= tm <= 65:
        score += 2

    if check_length(seq) == "Good Primer Length":
        score += 2

    if gc_clamp(seq) == "Good GC Clamp":
        score += 2

    if repeated_bases(seq) == "No Repeated Bases":
        score += 1

    if hairpin_check(seq) == "Low Hairpin Risk":
        score += 1

    return score

def show_results(name, primer):

    print("\n============================")
    print(name)
    print("============================")

    print("Primer Sequence :", primer)
    print("Length          :", len(primer))
    print("GC %            :", gc_content(primer))
    print("Tm              :", melting_temp(primer), "°C")
    print("Length Check    :", check_length(primer))
    print("GC Clamp        :", gc_clamp(primer))
    print("Repeated Bases  :", repeated_bases(primer))
    print("Hairpin Check   :", hairpin_check(primer))
    print("Self-Dimer      :", self_dimer(primer))
    print("Primer Score    :", primer_score(primer), "/ 10")

print("\nPRIMER DESIGN RESULTS")

show_results("FORWARD PRIMER", forward_primer)
show_results("REVERSE PRIMER", reverse_primer)
