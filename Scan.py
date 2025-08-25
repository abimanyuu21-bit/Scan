import phonenumbers
from phonenumbers import carrier, geocoder, timezone
import requests

# Warna
GREEN = "\033[92m"
YELLOW = "\033[93m"
RED = "\033[91m"
RESET = "\033[0m"

print(GREEN + "==============================")
print(" 📱 Phone Number Info Checker ")
print("==============================" + RESET)

number = input("Masukkan nomor (contoh: +6281234567890): ")

try:
    phone = phonenumbers.parse(number)
    valid = phonenumbers.is_valid_number(phone)

    print("\n" + YELLOW + "[+] Hasil Pengecekan:" + RESET)
    print(f"✅ Nomor valid : {valid}")
    print(f"🌍 Negara      : {geocoder.description_for_number(phone, 'id')}")
    print(f"⏰ Timezone    : {timezone.time_zones_for_number(phone)}")
    print(f"📡 Provider    : {carrier.name_for_number(phone, 'id')}")
    print(f"📊 Tipe nomor  : {phonenumbers.number_type(phone)}")

    # =============================
    # CEK WHATSAPP (TERDAFTAR / TIDAK)
    # =============================
    print("\n" + YELLOW + "[+] Cek WhatsApp..." + RESET)
    try:
        # Gunakan API wa.me (resmi WhatsApp) untuk cek
        wa_url = f"https://wa.me/{number.replace('+','')}"
        r = requests.get(wa_url, timeout=10)

        if "Click to chat" in r.text or "use WhatsApp" in r.text:
            print(f"💬 WhatsApp   : {GREEN}Nomor TERDAFTAR di WhatsApp{RESET}")
        else:
            print(f"💬 WhatsApp   : {RED}Nomor TIDAK terdaftar WhatsApp{RESET}")
    except Exception as e:
        print(f"{RED}[!] Gagal cek WhatsApp: {e}{RESET}")

except Exception as e:
    print("\n" + RED + "[!] Nomor tidak valid atau format salah." + RESET)
