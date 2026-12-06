import hashlib

def sha256(text):
    return hashlib.sha256(text.encode()).hexdigest()

def farkli_bit(x, y):
    return bin(int(x, 16) ^ int(y, 16)).count("1")

a = "Transfer 100 TL to Ali"
b = "Transfer 900 TL to Ali"   # tek karakter degisti: 1 -> 9
ha, hb = sha256(a), sha256(b)

print("A:", a)
print("   ", ha)
print("B:", b)
print("   ", hb)
print(f"Farkli bit sayisi: {farkli_bit(ha, hb)} / 256")
