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