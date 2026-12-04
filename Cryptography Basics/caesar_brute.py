ciphertext = "XRPCTCRGNEI"

for shift in range(1, 26):
    decrypted = ""
    for char in ciphertext:
        pos = ord(char) - ord('A')
        new_pos = (pos - shift) % 26
        decrypted += chr(new_pos + ord('A'))
    print(f"Shift {shift:2d}: {decrypted}")
