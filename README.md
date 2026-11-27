# Tar Real-Time GPS Tracker 📍

Termux နှင့် Termux:API တို့ကို အသုံးပြု၍ ဖုန်း၏ GPS Satellite မှတစ်ဆင့် တည်နေရာ (Latitude, Longitude) နှင့် Google Maps လင့်ခ်တို့ကို မြန်မာဘာသာဖြင့် တိကျစွာ ရှာဖွေပေးသော Python Tool ဖြစ်ပါသည်။

### လိုအပ်ချက်များ (Requirements)
- ဖုန်းထဲတွင် **Termux** နှင့် **Termux:API** App နှစ်ခုလုံး သွင်းထားရပါမည်။
- ဖုန်း၏ **Location (GPS)** ကို ဖွင့်ထားရပါမည်။

### Termux တွင် ထည့်သွင်းအသုံးပြုနည်း

```bash
pkg install termux-api python git -y
git clone https://github.com/tar-coder/tar-ip-track.git
cd tar-ip-track
python track.py
```
