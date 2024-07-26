from enum import Enum

def moduler_hesap(anahtar, mod):
    return anahtar % mod

anahtar_kullanici = int(input("Lütfen bir anahtar sayısı giriniz: "))

anahtar = moduler_hesap(anahtar_kullanici, 29) 

a = input("Lütfen bir kelime giriniz: ").lower().strip()
class Alfabe(Enum):
    a, b, c, ç, d, e, f, g, ğ, h, ı, i, j, k, l, m, n, o, ö, p, r, s, ş, t, u, ü, v, y, z = range(29)

h_sırası = {harf.name: harf.value for harf in Alfabe}

sifreli_kelime = ""

for harf in a:
    if harf in h_sırası:
        h_sıraları = h_sırası[harf]
        sifre_h_no = (((h_sıraları) + anahtar ) % 29)

        sifreli_harf = next(sifreli_harf for sifreli_harf,numara in Alfabe.__members__.items() if numara.value == sifre_h_no)
        sifreli_kelime += sifreli_harf

print("Şifreli kelime:", sifreli_kelime)

# DECRYPTION

de_kelime = ""

for harf in sifreli_kelime:
    if harf in h_sırası:
        h_sıraları = h_sırası[harf]
        de_sifre = (((h_sıraları - anahtar)) % 29)

        de_harf = next(de_harf for de_harf, numara in Alfabe.__members__.items() if numara.value == de_sifre)
        de_kelime += de_harf

print("Şifre çözülmüş kelime:", de_kelime)
