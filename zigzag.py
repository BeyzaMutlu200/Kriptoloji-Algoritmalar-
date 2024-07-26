#Düzeltildi güncel kod



def zigzag_encrypt(plaintext, num_rows):
    # Zigzag deseni oluştur
    zigzag_pattern = []
    for i in range(num_rows):
        zigzag_pattern.append([])
    row = 0
    direction = 1  # 1: aşağı, -1: yukarı

    # Metni zigzag deseni üzerine yerleştir
    for char in plaintext:
        zigzag_pattern[row].append(char)
        row += direction
        if row == num_rows - 1 or row == 0:
            direction *= -1

    # Şifreli metni birleştir
    ciphertext = ''
    for row in zigzag_pattern:
        ciphertext += ''.join(row)

    return ciphertext

def zigzag_decrypt(ciphertext, num_rows):
    # Zigzag deseni oluştur
    zigzag_pattern = []
    for i in range(num_rows):
        zigzag_pattern.append([''] * len(ciphertext))
    row = 0
    direction = 1  # 1: aşağı, -1: yukarı

    # Zigzag desenine göre metni yerleştir
    for i in range(len(ciphertext)):
        zigzag_pattern[row][i] = '*'
        row += direction
        if row == num_rows - 1 or row == 0:
            direction *= -1

    # Şifresiz metni elde et
    plaintext = ''
    index = 0
    for i in range(num_rows):
        for j in range(len(ciphertext)):
            if zigzag_pattern[i][j] == '*':
                zigzag_pattern[i][j] = ciphertext[index]
                index += 1

    # Zigzag desenine göre şifresiz metni birleştir
    row = 0
    direction = 1
    for i in range(len(ciphertext)):
        plaintext += zigzag_pattern[row][i]
        row += direction
        if row == num_rows - 1 or row == 0:
            direction *= -1

    return plaintext

# Kullanıcıdan metni ve satır sayısını al
plaintext = input("Şifrelenecek metni giriniz: ").replace(' ', '') #metin boşluksuz hale gelir 
num_rows = int(input("Satır sayısını giriniz: "))

# Metni şifrele ve çöz
encrypted_text = zigzag_encrypt(plaintext, num_rows).strip().lower().replace(' ', '') 
print("Şifreli Metin:", encrypted_text)

decrypted_text = zigzag_decrypt(encrypted_text, num_rows)
print("Şifresiz Metin:", decrypted_text)



