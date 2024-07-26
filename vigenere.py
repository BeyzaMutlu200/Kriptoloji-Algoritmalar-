#Düzleltildi güncel kod



#ENCRYPT

alfabe_list = ["a", "b", "c", "ç", "d", "e", "f", "g",
               "ğ", "h", "ı", "i", "j", "k", "l",
               "m", "n", "o", "ö", "p", "r", "s", "ş",
               "t", "u", "ü", "v", "y", "z"]



anahtar = input("Anahtar kelimeyi giriniz: ").strip().lower().replace(' ', '')  # Küçük harfe çevrildi
metin = input("Şifrelenecek metni giriniz: ").strip().lower().replace(' ', '')  # Küçük harfe çevrildi
anahtar_uzun = len(anahtar)


u_anah = [anahtar[i % anahtar_uzun] for i in range(len(metin))]

if len(metin) % anahtar_uzun != 0 :
   dolgu_sayi= anahtar_uzun-(len(metin)%anahtar_uzun)
   metin += "q" *dolgu_sayi #girilen anahtara uygun olarak eksik kalan harflere dolgu yapıldı

metin_uzun = len(metin)


sifre_kelime = ""
for i in range(metin_uzun):
    if metin[i] in alfabe_list:
        anahtar_indeks = alfabe_list.index(u_anah[i])
        metin_indeks = alfabe_list.index(metin[i])
        sifre_kelime += alfabe_list[(metin_indeks + anahtar_indeks) % len(alfabe_list)]
    else:
        sifre_kelime += metin[i]  # Harf alfabe listesinde yoksa olduğu gibi eklenir

print("Şifrelenmiş Metin:", sifre_kelime)


#DECRYPT

cozulmus_metin = ""
for i in range(metin_uzun):
    if sifre_kelime[i] in alfabe_list:
        anahtar_indeks = alfabe_list.index(u_anah[i])
        sifre_indeks = alfabe_list.index(sifre_kelime[i])
        cozulmus_metin += alfabe_list[(sifre_indeks - anahtar_indeks) % len(alfabe_list)]

        
cozulmus_sifre2 = metin.replace('q', '')
print("Çözülmüş Metin:", cozulmus_sifre2)
