#Düzeltildi güncel kod

# Encrypted

import random as rd

a = int(input("Anahtar için bir sayı giriniz: "))
al_indeks = input("İndeksleri sıralayınız (boşluk bırakarak): ")  # Anahtarların dizimi 
al_kelime = input("Şifrelenecek kelimeyi giriniz: ").strip().lower().replace(' ', '') 

al_indeks_list = al_indeks.split()
al_indeks_list = [int(sira) for sira in al_indeks_list]

u = [al_kelime[i:i+a] for i in range(0, len(al_kelime), a)]  # Kelimeyi parçalara bölmek

if len(al_kelime) % a != 0:
   dolgu_sayi = a - (len(al_kelime) % a)
   u[-1] += "a" * dolgu_sayi  # Girilen anahtara uygun olarak eksik kalan harflere dolgu yapıldı

sifre_kelime = ""
for i in range(len(u)):
   s = [u[i][j] for j in al_indeks_list]  # Her parçadan belirli indislerdeki harfleri al0
   sifre_kelime += "".join(s)  # Her parçadaki harfleri birleştirerek şifreli kelimeyi oluştur

print("Şifrelenmiş Kelime: ", sifre_kelime)

# Decrypted

parcalar = [sifre_kelime[i:i + a] for i in range(0, len(sifre_kelime), a)]
cozulmus_kelime = ""

for parca in parcalar:
    cozulmus_parca = [None] * len(parca)
    for i, j in enumerate(al_indeks_list):
        cozulmus_parca[j] = parca[i]
    cozulmus_kelime += "".join(cozulmus_parca)  # Çözülmüş parçaları birleştirerek orijinal kelimeyi oluştur

print("Orijinal Metin:", cozulmus_kelime)
