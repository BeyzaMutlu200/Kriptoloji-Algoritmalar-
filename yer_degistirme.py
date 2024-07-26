#Düzeltildi güncel 



#ENCRYPTION 

import math as m
import numpy as np 

anahtar = int(input("Anahtarı giriniz: " )) # Aynı zamanda sütuna eşit
metin = input("Şifrelenecek kelimeyi giriniz: ").strip().lower().replace(' ', '')

satir = m.ceil(len(metin) / anahtar)
sutun = anahtar

if len(metin) % anahtar != 0:
    dolgu_harf = anahtar - (len(metin) % anahtar)
    metin += "q" * dolgu_harf  # Eksik kalan harflere dolgu yapıldı


matris = [[None for _ in range(sutun)] for _ in range(satir)]

index = 0

for i in range(satir):
    for j in range(sutun):
        matris[i][j] = metin[index]
        index += 1
   

print("kelimenin matris hali : \n ")

# Matrisi yazdırma

for i in range(satir):
    for j in range(sutun):
        print(matris[i][j], end=" ")
    print()

 
print("kelimenin şifrelenmiş hali : \n ")

transpose=""

#Metin şifrelenir 

for j in range(sutun):
    for i in range(satir):
        
        transpose += matris[i][j]

print(transpose)
 
#DECRYPTION  

print("\nÇözülmüş Metin:")

cozulmus_metin = ""
for i in range(satir):
    for j in range(sutun):
        if matris[i][j] != 'q':  # Dolgu harfi değilse ekle
            cozulmus_metin += matris[i][j]

print(cozulmus_metin)



  

         
