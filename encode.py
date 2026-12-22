def text_to_dna(text):
    mapping = {'00': 'A', '01': 'C', '10': 'G', '11': 'T'}
    binary = ''.join(format(ord(c), '08b') for c in text)
    dna = ''.join(mapping[binary[i:i+2]] for i in range(0, len(binary), 2))
    return dna

word = "Naomi"
dna = text_to_dna(word)
print("Original:", word)
print("DNA:", dna)

def dna_to_text(dna):
    reverse = {'A': '00', 'C': '01', 'G': '10', 'T': '11'}
    binary = ''.join(reverse[c] for c in dna)
    text = ''.join(chr(int(binary[i:i+8], 2)) for i in range(0, len(binary), 8))
    return text

print("Decoded:", dna_to_text(dna))

# Day 2- DNA Storage with Error Correction

def text_to_dna(text):
    binary = ''.join(format(ord(c), '08b') for c in text)
    mapping = {'00': 'A', '01': 'C', '10': 'G', '11': 'T'}
    return ''.join(mapping[binary[i:i+2]] for i in range(0, len(binary), 2))

def dna_to_text(dna):
    reverse = {'A': '00', 'C': '01', 'G': '10', 'T': '11'}
    binary = ''.join(reverse[base] for base in dna)
    return ''.join(chr(int(binary[i:i+8], 2)) for i in range(0, len(binary), 8))

def gc_content(dna):
    gc = dna.count('G') + dna.count('C')
    return (gc / len(dna)) * 100

def has_homopolymer(dna, max_run=3):
    count = 1
    for i in range(1, len(dna)):
        if dna[i] == dna[i-1]:
            count += 1
            if count > max_run:
                return True
        else:
            count = 1
    return False

def add_error_correction(dna):
    # Repeat each base 3 times: A -> AAA
    return ''.join(base * 3 for base in dna)

def correct_errors(dna):
    #Majority vote every 3 bases: AAT -> A
    corrected = ""
    for i in range(0, len(dna), 3):
        chunk = dna[i:i+3]
        corrected += max(set(chunk), key=chunk.count)
    return corrected

# --- TEST ---
original = "Naomi"
dna = text_to_dna(original)
safe_dna = add_error_correction(dna)

print(f"Original: {original}")
print(f"DNA: {dna}")
print(f"GC Content: {gc_content(dna):.1f}")
print(f"Has Homopolymer: {has_homopolymer(dna)}")
print(f"With Error Correction: {safe_dna}")

# Simulate 1 error: change one base
corrupted = safe_dna[:5] + 'A' + safe_dna[6:]
print(f"Corrupted: {corrupted}")
fixed = correct_errors(corrupted)
print(f"Fixed: {fixed}")
print(f"Decoded: {dna_to_text(fixed)}")



