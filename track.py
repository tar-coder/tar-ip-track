import urllib.request
import json

print("==========================================")
print("   TAR-CODER IP တည်နေရာ စစ်ဆေးရေး Tool   ")
print("==========================================")

ip = input("\nစစ်ဆေးလိုသော IP လိပ်စာ ရိုက်ထည့်ပါ (ကိုယ့် IP စစ်ချင်ရင် Enter နှိပ်ပါ): ").strip()

# ပိုမိုတည်ငြိမ်သော HTTPS Server (ipwho.is) ကို အသုံးပြုထားသည်
url = f"https://ipwho.is{ip}"

try:
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    response = urllib.request.urlopen(req, timeout=10)
    data = json.loads(response.read().decode())

    if data.get("success"):
        print("\n[+] အချက်အလက်များ ရှာဖွေတွေ့ရှိပါသည် -")
        print(f"• IP လိပ်စာ    : {data.get('ip')}")
        print(f"• နိုင်ငံ        : {data.get('country')} ({data.get('country_code')})")
        print(f"• မြို့ / ဒေသ   : {data.get('city')} ({data.get('region')})")
        print(f"• အင်တာနက်လိုင်း : {data.get('connection', {}).get('isp')}")
        print(f"• လတ္တီတွဒ်/လောင်ဂျီတွဒ် : {data.get('latitude')}, {data.get('longitude')}")
        print(f"• Google Maps : https://google.com{data.get('latitude')},{data.get('longitude')}")
    else:
        print(f"\n[!] အမှားအယွင်း: {data.get('message', 'IP လိပ်စာ မှားယွင်းနေပါသည်။')}")

except Exception as e:
    
    print(f"\n[!] ချိတ်ဆက်မှု အဆင်မပြေပါ: {e}")
