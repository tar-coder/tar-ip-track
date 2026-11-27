
import urllib.request
import json

print("==========================================")
print("   TAR-CODER IP တည်နေရာ စစ်ဆေးရေး Tool   ")
print("==========================================")

ip = input("\nစစ်ဆေးလိုသော IP လိပ်စာ ရိုက်ထည့်ပါ (ကိုယ့် IP စစ်ချင်ရင် Enter နှိပ်ပါ): ").strip()

try:
    # ကိုယ့် IP စစ်ချင်ရင် အမြန်ဆုံး Server ကနေ IP အရင်ယူမယ်
    if not ip:
        ip = urllib.request.urlopen("http://ipify.org", timeout=10).read().decode().strip()

    # HTTP Server သုံးထားလို့ SSL Timeout မဖြစ်ဘဲ ပိုမြန်ပါတယ်
    url = f"http://ip-api.com{ip}"
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    response = urllib.request.urlopen(req, timeout=15)
    data = json.loads(response.read().decode())

    if data.get("status") == "success":
        print("\n[+] အချက်အလက်များ ရှာဖွေတွေ့ရှိပါသည် -")
        print(f"• IP လိပ်စာ    : {data.get('query')}")
        print(f"• နိုင်ငံ        : {data.get('country')} ({data.get('countryCode')})")
        print(f"• မြို့ / ဒေသ   : {data.get('city')} ({data.get('regionName')})")
        print(f"• အင်တာနက်လိုင်း : {data.get('isp')}")
        print(f"• လတ္တီတွဒ်/လောင်ဂျီတွဒ် : {data.get('lat')}, {data.get('lon']}")
        print(f"• Google Maps : https://google.com{data.get('lat')},{data.get('lon']}")
    else:
        print(f"\n[!] အမှားအယွင်း: {data.get('message', 'IP လိပ်စာ မှားယွင်းနေပါသည်။')}")

except Exception as e:
    print(f"\n[!] ချိတ်ဆက်မှု အဆင်မပြေပါ: {e}")
