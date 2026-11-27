import os
import json
import subprocess
import time

def get_real_location():
    print("\n========================================")
    print("   🛰️ REAL-TIME GPS TRACKER STARTING   ")
    print("========================================")
    print("[*] Satellites များနှင့် ချိတ်ဆက်နေသည်... (ဖုန်း GPS ဖွင့်ထားပါ)\n")
    time.sleep(2)

    try:
        # Termux:API မှတစ်ဆင့် ဖုန်း၏ GPS အချက်အလက်ကို JSON ပုံစံဖြင့် လှမ်းယူခြင်း
        result = subprocess.check_output(["termux-location"], text=True)
        data = json.loads(result)
        
        # လတ္တီတွဒ် နှင့် လောင်ဂျီတွဒ် ဂဏန်းများကို ထုတ်ယူခြင်း
        lat = data.get("latitude")
        lon = data.get("longitude")
        provider = data.get("provider")
        
        if lat and lon:
            print("✨ [TARGET LOCATED SUCCESSFULLY]")
            print(f"🔹 GPS Provider: {provider.upper()}")
            print(f"🔹 Latitude (လတ္တီတွဒ်): {lat}")
            print(f"🔹 Longitude (လောင်ဂျီတွဒ်): {lon}")
            
            # Google Maps သို့ တိုက်ရိုက်ကြည့်ရှုနိုင်မည့် လင့်ခ်ဖန်တီးခြင်း
            maps_url = f"https://google.com{lat},{lon}"
            
            print("\n========================================")
            print("📍 MAPS LINKS (မင်းရဲ့နေရာအစစ်အမှန် လင့်ခ်) :")
            print(maps_url)
            print("========================================")
        else:
            print("❌ [ERROR] GPS အချက်အလက် ရှာမတွေ့ပါ။")
            
    except Exception as e:
        print("❌ [FAILED] ဖုန်းထဲတွင် Termux:API App သွင်းမထားခြင်း သို့မဟုတ် Permission ပိတ်ထားခြင်းကြောင့် ဖြစ်နိုင်ပါသည်။")

if __name__ == "__main__":
    get_real_location()
