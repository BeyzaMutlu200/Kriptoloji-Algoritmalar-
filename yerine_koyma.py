from enum import Enum
import random as rd

#ENCRYPTION

al_kelime=input("Şifrelenecek kelimeyi giriniz: ").strip().lower()#kullancı girişli kelime boşluksuz işlenir

if al_kelime != al_kelime.lower():
   print("Küçük harf giriniz")
   
    
alfabe_list=["a","b","c","ç","d","e","f","g",
"ğ","h","ı","i","j","k","l",
"m","n","o","ö","p","r","s","ş",
"t","u","ü","v","y","z"] 
   

alfabe_rand=[ "v","y","z",
             "ö","p","e",
             "f","g","ı",
             "i","j","m",
             "n" ,"t","u",
             "ü", "a","b",
             "c","ç","d",
             "k","r","l",
             "s","ş","ğ",
             "h","o" ]


sifre_kelime=""

for harf in al_kelime:
    if harf in alfabe_list:
      indeks=alfabe_list.index(harf)
      sifre_kelime += alfabe_rand[indeks]
print(sifre_kelime)
    

#DECRYPTION

sifre_coz_kelime=""

for harf in sifre_kelime:
   if harf in alfabe_list:
      indeks=alfabe_rand.index(harf)
      sifre_coz_kelime += alfabe_list[indeks]
print(sifre_coz_kelime)




