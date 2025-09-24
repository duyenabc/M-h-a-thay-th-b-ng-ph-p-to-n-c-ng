def encrypt_caesar(plaintext, k):
    result = ""
    for ch in plaintext:
        if ch.isalpha():
            base = ord('A') if ch.isupper() else ord('a')
            # mã hóa theo Z26
            code = (ord(ch) - base + k) % 26
            result += chr(base + code)
        else:
            result += ch  # giữ nguyên nếu không phải chữ cái
    return result

# Test
P = "Ta Loc Duyen"
k = 29  
C = encrypt_caesar(P, k)
print("Plaintext:", P)
print("Ciphertext:", C)
