import urllib.request
import json

print("==========================================")
print("   TAR-CODER IP တည်နေရာ စစ်ဆေးရေး Tool   ")
print("==========================================")

ip = input("\nစစ်ဆေးလိုသော IP လိပ်စာ ရိုက်ထည့်ပါ (ကိုယ့် IP စစ်ချင်ရင် Enter နှိပ်ပါ): ")

url = f"http://ip-api.com{ip}"

try:
    response = urllib.request.urlopen(url)
    data = json.loads(response.read().decode())

    if data["status"] == "success":
        print("\n[+] အချက်အလက်များ ရှာဖွေတွေ့ရှိပါသည် -")
        print(f"• IP လိပ်စာ    : {data['query']}")
        print(f"• နိုင်ငံ        : {data['country']}")
        print(f"• မြို့ / ဒေသ   : {data['city']} ({data['regionName']})")
        print(f"• အင်တာနက်လိုင်း : {data['isp']}")
        print(f"• လတ္တီတွဒ်/လောင်ဂျီတွဒ် : {data['lat']}, {data['lon']}")
        print(f"• Google Maps : https://google.com{data['lat']},{data['lon']}")
    else:
        print("\n[!] IP လိပ်စာ မှားယွင်းနေပါသည်။ ပြန်လည်စစ်ဆေးပါ။")

except Exception as e:
    print("\n[!] အင်တာနက် ချိတ်ဆက်မှု မရှိပါ (သို့မဟုတ်) Error တက်နေပါသည်။")
