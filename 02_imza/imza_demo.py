from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import ed25519, padding, rsa

mesaj = b"Transfer 100 TL to Ali"
sahte = b"Transfer 900 TL to Ali"

# --- Anahtar uretimi ---
rsa_gizli = rsa.generate_private_key(public_exponent=65537, key_size=2048)
ed_gizli = ed25519.Ed25519PrivateKey.generate()

pss = padding.PSS(mgf=padding.MGF1(hashes.SHA256()),
                  salt_length=padding.PSS.MAX_LENGTH)

def rsa_imzala(m):
    return rsa_gizli.sign(m, pss, hashes.SHA256())

def rsa_dogrula(s, m):
    rsa_gizli.public_key().verify(s, m, pss, hashes.SHA256())

def ed_imzala(m):
    return ed_gizli.sign(m)

def ed_dogrula(s, m):
    ed_gizli.public_key().verify(s, m)

def kontrol(dogrula, imza, m):
    try:
        dogrula(imza, m)
        return "GECERLI"
    except InvalidSignature:
        return "GECERSIZ"

def bozuk(imza):
    b = bytearray(imza)
    b[0] ^= 1          # imzanin tek bir bitini cevir
    return bytes(b)

for isim, imzala, dogrula in [("RSA-2048", rsa_imzala, rsa_dogrula),
                              ("Ed25519", ed_imzala, ed_dogrula)]:
    imza = imzala(mesaj)
    print(f"\n=== {isim} ===")
    print("Imza boyutu          :", len(imza), "bayt")
    print("Orijinal mesaj       :", kontrol(dogrula, imza, mesaj))
    print("Mesaj degistirildi   :", kontrol(dogrula, imza, sahte))
    print("Imza bozuldu         :", kontrol(dogrula, bozuk(imza), mesaj))

print("\nAcik anahtar boyutu: RSA n =", rsa_gizli.public_key().public_numbers().n.bit_length(),
      "bit | Ed25519 =", len(ed_gizli.public_key().public_bytes_raw()) * 8, "bit")
