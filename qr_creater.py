import qrcode
import os

base_dir = str(input("Lütfen qr kodunuzun oluşturulmasını istediğiniz klasörün dosya yolunu giriniz : "))

base_path = os.path.join(base_dir,"QRCODE")

os.makedirs(base_path, exist_ok=True)

while True:


    url1 = input("Lütfen qr kodunu oluşturmak istediğiniz nesnenin linkini giriniz : ")

    url = qrcode.make(url1)

    save_name = str(input("Lütfen oluşturduğunuz qr kodun hangi isimle kaydedilmesini istiyorsanız onu png uzantısı ile birlikte giriniz : (örnek=qr.png) : " ))

    save_path = os.path.join(base_path, save_name)

    url.save(save_path)

    print(f"Qr kodunuz başarıyla oluşturuldu ve {save_name} ismi ile kaydedildi :)")

    answer = input("Qr code oluşturmaya devam etmek ister misiniz ? : (y/n) ").lower()

    if answer == "y":
        continue
    elif answer != "y":
        print("İyi günler dilerim")
        break