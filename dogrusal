
#DOĞRUSAL ŞIFRELEM ALGORITMASI (AFFINE)

#ENCRYPTION

from enum import Enum

def moduler_hesap(anahtar,mod):
    return anahtar%mod


kelime = input("Lütfen bir kelime giriniz: ").strip().lower()
a_kullanici = int(input("Lütfen 'a' değerini giriniz: "))
b_kullanici = int(input("Lütfen 'b' değerini giriniz: "))

#fonk çağırarak mod hesabı yapıldı.

a = moduler_hesap(a_kullanici, 29) 
b = moduler_hesap(b_kullanici, 29)

print(end='\n\n')

class Alfabe(Enum):
    a, b, c, ç, d, e, f, g, ğ, h, ı, i, j, k, l, m, n, o, ö, p, r, s, ş, t, u, ü, v, y, z = range(29)


h_sırası = {harf.name: harf.value for harf in Alfabe}



sifreli_kelime = ""
for harf in kelime:
    if harf in h_sırası:
        h_sıraları = h_sırası[harf]
        sifre_h_no = (a * h_sıraları + b) % 29

        sifreli_harf = next(sifreli_harf for sifreli_harf,numara in Alfabe.__members__.items() if numara.value == sifre_h_no)
        sifreli_kelime += sifreli_harf

print("Şifreli kelime:", sifreli_kelime)

#DECRYPTION 

# DECRYPTION 
de_kelime = ""

# a'nın modular tersini bulma fonksiyonu
def modular_ters(a, m):
    for i in range(m):
        if (a * i) % m == 1:
            return i

a_ters = modular_ters(a, 29)

for harf in sifreli_kelime:
    if harf in h_sırası:
        h_sıraları = h_sırası[harf]
        
        de_sifre = (a_ters * (h_sıraları - b)) % 29  

        de_harf = next(de_harf for de_harf, numara in Alfabe.__members__.items() if numara.value == de_sifre)
        de_kelime += de_harf

print("Şifre çözülmüş kelime:", de_kelime)

