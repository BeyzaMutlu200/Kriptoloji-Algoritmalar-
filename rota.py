import math

# ENCRYPTED

# Kullanıcıdan anahtar ve şifrelenecek metni al
anahtar = int(input("Anahtarı giriniz: "))
metin = input("Şifrelemek istediğiniz kelimeyi giriniz: ").strip().lower().replace(' ', '')

# satır ve sütun değerlerini anahtar değeriyle hesapla
sutun = anahtar
satir = math.ceil(len(metin) / sutun)
matris_boyu = satir * sutun

# Matris boyutunu kontrol et
if matris_boyu < len(metin):
    print("Matris boyutunu aştınız.")
    exit()

# Eksik karakterleri 'q' ile doldur
if matris_boyu > len(metin):
    dolgu_harf_sayi = matris_boyu - len(metin)
    metin += 'q' * dolgu_harf_sayi

# Matris oluştur
matris = [[None for _ in range(sutun)] for _ in range(satir)]
index = 0

# Metni matrise yerleştir
for i in range(satir):
    for j in range(sutun):
        matris[i][j] = metin[index]
        index += 1

# Matrisi spiral olarak gezip şifreleme işlemi yap
def spiral_traverse(matris):
    if not matris:
        return []

    result = []
    top_row = 0
    bottom_row = len(matris) - 1
    left_col = 0
    right_col = len(matris[0]) - 1

    while top_row <= bottom_row and left_col <= right_col:
        # En üst satırı, soldan sağa doğru dolaş
        for col in range(left_col, right_col + 1):
            result.append(matris[top_row][col])
        top_row += 1

        # En sağ sütunu, yukarıdan aşağıya doğru dolaş
        for row in range(top_row, bottom_row + 1):
            result.append(matris[row][right_col])
        right_col -= 1

        # En alt satırı, sağdan sola doğru dolaş
        for col in range(right_col, left_col - 1, -1):
            result.append(matris[bottom_row][col])
        bottom_row -= 1

        # En sol sütunu, aşağıdan yukarıya doğru dolaş
        for row in range(bottom_row, top_row - 1, -1):
            result.append(matris[row][left_col])
        left_col += 1

    return result

# Şifrelenmiş metni elde et
result = spiral_traverse(matris)
format_sonuc = ''.join(result)
print("Şifrelenmiş Metin:", format_sonuc)

# DECRYPTED

# Spiral çözme fonksiyonu
def spiral_decrypt(ciphertext, rows, cols):
    matris = [['' for _ in range(cols)] for _ in range(rows)]
    top_row, bottom_row, left_col, right_col = 0, rows - 1, 0, cols - 1
    index = 0

    while top_row <= bottom_row and left_col <= right_col:
        # En üst satırı, soldan sağa doğru doldur
        for col in range(left_col, right_col + 1):
            matris[top_row][col] = ciphertext[index]
            index += 1
        top_row += 1

        # En sağ sütunu, yukarıdan aşağıya doğru doldur
        for row in range(top_row, bottom_row + 1):
            matris[row][right_col] = ciphertext[index]
            index += 1
        right_col -= 1

        # En alt satırı, sağdan sola doğru doldur
        for col in range(right_col, left_col - 1, -1):
            matris[bottom_row][col] = ciphertext[index]
            index += 1
        bottom_row -= 1

        # En sol sütunu, aşağıdan yukarıya doğru doldur
        for row in range(bottom_row, top_row - 1, -1):
            matris[row][left_col] = ciphertext[index]
            index += 1
        left_col += 1

    # Matrisi düzleştirerek orijinal metni elde et
    original_text = ''.join([''.join(row) for row in matris])
    return original_text

# Şifrelenmiş metni çöz
cozulmus_sifre = spiral_decrypt(format_sonuc, satir, sutun)
cozulmus_sifre2 = cozulmus_sifre.replace('q', '')

print("Çözülmüş Metin:", cozulmus_sifre2)
