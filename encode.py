# Day 3: Error correction WITHOUT homopolymers

BASES = ['A', 'C', 'G', 'T']

def text_to_dna(text):
    """Text -> DNA, simple 2 bits per base"""
    dna = ""
    for char in text:
        bits = format(ord(char), '08b')
        for i in range(0, 8, 2):
            pair = bits[i:i+2]
            dna += BASES[int(pair, 2)]
    return dna

def dna_to_text(dna):
    """DNA ->Text"""
    text = ""
    for i in range(0, len(dna), 4):
        chunk = dna[i:i+4]
        if len(chunk) <4:
            break
        bits = ""
        for base in chunk:
            bits += format(BASES.index(base), '02b')
        text += chr(int(bits, 2))
    return text

def shift_base(base, shift):
    """Shift base forward: A->C->G->T"""
    return BASES[(BASES.index(base) + shift) % 4]

def unshift_base(base, shift):
    """Reverse the shift"""
    return BASES[(BASES.index(base) - shift) % 4]

def encode_with_correction(dna):
    """
    For each base, emit 3 bases with different shifts.
    Example: A -> A (shift 0) + C (shift 1) + G (shift 2) = ACG
    No two neighbours are ever the same!
    """
    encoded = ""
    for base in dna:
        encoded += shift_base(base, 0)
        encoded += shift_base(base, 1)
        encoded += shift_base(base, 2)
    return encoded

def correct_errors(encoded):
    """Majority vote after un-shifting each copy"""
    fixed = ""
    for i in range(0, len(encoded), 3):
        triple = encoded[i:i+3]
        if len(triple) < 3:
            break
        # Un-shift each copy back to original
        votes = [
            unshift_base(triple[0], 0),
            unshift_base(triple[1], 1),
            unshift_base(triple[2], 2),
        ]
        # Majority vote
        fixed += max(set(votes), key=votes.count)
    return fixed

def check_homopolymers(dna):
    """Return True if NO homopolymers (no AA, CC, GG, TT)"""
    for i in range(len(dna)-1):
        if dna[i] == dna[i+1]:
            return False, f"Homopolymer found: {dna[i]}{dna[i+1]} at position {i}"
    return True, "No homopolymers - perfect!"

def check_gc(dna):
    gc = (dna.count('G') + dna.count('C')) / len(dna) * 100
    return gc

# --- TEST ---
if __name__ == "__main__":
    original = "Naomi"
    dna = text_to_dna(original)
print(f"original DNA: {dna}")

encoded = encode_with_correction(dna)
print(f"Encoded (with correction): {encoded}")
print(f"Length: {len(encoded)} bases")

ok, msg = check_homopolymers(encoded)
print(f"Homopolymer check: {msg}")
print(f"GC content: {check_gc(encoded):.1f}%")

# Simulate 1 error: corrupt position 5
corrupted = list(encoded)
pos = 5
old = corrupted[pos]
corrupted[pos] = 'A' if old != 'A' else 'C'
corrupted = "".join(corrupted)
print(f"\nCorrupted at pos {pos}: {corrupted}")

fixed = correct_errors(corrupted)
print(f"Fixed: {fixed}")
print(f"Decoded: {dna_to_text(fixed)}")

if dna_to_text(fixed) == original:
    print("SUCCESS! Error corrected, no homopolymers")
else:
    print("Failed - still has errors")









