# এমএম স্টাইল রিলস (MM Style Reels): বাংলা ও মোবাইল এডিশন

ফোন থেকেই **9:16 ট্যাকটাইল সায়েন্স / মিথ-বাস্টার রিলস ও ইউটিউব শর্টস** (Meanwhile Mayank-এর "Chai & Iron" স্টাইলে) বানানোর সম্পূর্ণ **Pure Python** ইঞ্জিন ও এজেন্ট স্কিল।

কোনো Node.js, Chrome, HyperFrames, `rembg` বা `whisper` ছাড়াই শুধু **Python + Pillow + NumPy** (এবং থাকলে `ffmpeg`) দিয়ে ভয়েসওভার, সাউন্ড ইফেক্ট (SFX), মিউজিক এবং বাংলা বা ইংরেজি টাইটেলসহ ফাইনাল **1080x1920 (30 fps) MP4** রেন্ডার করা যায়।

> **গুরুত্বপূর্ণ:** অন্য কোনো AntiGem, নতুন ফোন বা Termux-এ পুরো স্কিলটি হুবহু ফিরিয়ে আনতে চাইলে [INSTALL_AND_RESTORE.md](INSTALL_AND_RESTORE.md) দেখুন। সহজ ব্যবহারের ধাপগুলোর জন্য দেখুন [GUIDE.md](GUIDE.md)।

---

## এই কাস্টম বাংলা সংস্করণে কী কী আছে

মূল [`growithAST/meanwhile-mayank-style-mobile-AST`](https://github.com/growithAST/meanwhile-mayank-style-mobile-AST)-এর ওপর এখানে নিচের সুবিধাগুলো যুক্ত করা হয়েছে:

- **বাংলা টাইটেল ও যুক্তাক্ষর সাপোর্ট:** `assets/fonts/`-এ `NotoSansBengali-Bold.ttf`, `NotoSansBengali-Regular.ttf`, `Goutomi-Unicode.ttf` ও `Kalpana-Unicode.ttf` ফন্ট এবং `scripts/mm_engine.py`-তে বাংলা যুক্তাক্ষর (`raqm`) ঠিকমতো রেন্ডার করার প্যাচ।
- **বাংলা স্টার্টার টেমপ্লেট:** `templates/bangla_starter/reel.py`।
- **সমৃদ্ধ অডিও ও SFX লাইব্রেরি:**
  - `assets/music/`-এ ৫টি মিউজিক ট্র্যাক (`emotional_piano.wav`, `lofi_warm.wav`, `suspense.wav`, `tech_pulse.wav`, `uplift.wav`)
  - `assets/sfx/`-এ ১৬টি কোড-জেনারেটেড সাউন্ড ইফেক্ট (`whoosh`, `pop`, `thud`, `stamp`, `cash_chime`, `error_buzz`, `glitch`, `heartbeat`, `page_flip`, `shutter`, `sparkle` ইত্যাদি)
  - আপডেট করা `scripts/mm_audio.py`, `scripts/make_sfx.py`, `scripts/new_reel.py` ও নতুন `scripts/add_asset.py`
- **তৈরি করা রিল প্রজেক্টসমূহ:** `mm_reels/` ফোল্ডারে স্ক্রিপ্ট, বিট শিট, ইমেজ ও ভয়েসওভারসহ প্রজেক্ট ফাইল (`out/` ভিডিও ফোল্ডার বাদে, যা `.gitignore`-এ রয়েছে)।

---

## দ্রুত শুরু ও পরীক্ষা করার কমান্ড

Termux বা AntiGem-এ নিচের কমান্ডগুলো দিয়ে পরিবেশ যাচাই ও টেস্ট রেন্ডার করতে পারবেন:

```bash
python3 scripts/check_cloud_env.py                  # সিস্টেমে কী কী আছে ও রেন্ডার স্পিড পরীক্ষা
python3 templates/bangla_starter/reel.py --snap     # বাংলা স্টার্টারের স্টিল শিট (out/snaps/_sheet.jpg)
python3 templates/starter/reel.py                   # ১০ সেকেন্ডের ডেমো MP4 + মোশন QC
python3 examples/chai_v4/reel.py                    # ৩৯.৫ সেকেন্ডের V4 "Chai & Iron" ডেমো
```

---

## ফোনের চ্যাট অ্যাপে ব্যবহার (Gemini App / Claude.ai / ChatGPT)

1. এই repo-টি **Download ZIP** করুন (অথবা ফোল্ডারটি `.zip` করুন)।
2. চ্যাটে `.zip` ফাইলটি আপলোড করে লিখুন:
   **"Use the skill in this zip (SKILL.md). Start: make me a Meanwhile Mayank style reel."**
3. চ্যাটের প্রশ্নগুলোর উত্তর দিন, স্ক্রিপ্ট ও বিট শিট অনুমোদন করুন, নিজের ভয়েস রেকর্ড আপলোড করুন এবং প্রয়োজনীয় ছবি দিলে এজেন্ট ফাইনাল MP4 বানিয়ে দেবে।

---

## ফোল্ডার কাঠামো

| ফাইল / ফোল্ডার | কাজ |
|---|---|
| `SKILL.md` | এআই এজেন্টের জন্য পূর্ণাঙ্গ কাজের নিয়মাবলি (বাংলা নিয়মসহ) |
| `GUIDE.md` | ব্যবহারকারীর জন্য সহজ বাংলা গাইড |
| `INSTALL_AND_RESTORE.md` | নতুন AntiGem / Termux-এ ইনস্টল, প্যাকেজ সেটআপ ও GitHub সিঙ্ক গাইড |
| `AGENTS.md` / `GEMINI.md` | বিভিন্ন এআই এজেন্টের জন্য এন্ট্রি নির্দেশনা |
| `scripts/` | রেন্ডার ইঞ্জিন (`mm_engine.py`), অডিও মিক্সার (`mm_audio.py`), কাটআউট, ভয়েস অ্যালাইন ও QC স্ক্রিপ্ট |
| `templates/` | স্টার্টার ও বাংলা স্টার্টার `reel.py` এবং স্ক্রিপ্ট/বিট-শিট টেমপ্লেট |
| `assets/` | ফন্ট (Anton, Noto Serif, Noto Sans Bengali), গ্রেন টেক্সচার, ১৬টি SFX, ৫টি মিউজিক ও প্রপ/প্লেট লাইব্রেরি |
| `references/` | ক্যামেরা মুভ, মোশন ভোকাবুলারি, টাইটেল ও সাউন্ডের নিয়ম |
| `examples/chai_v4/` | মূল V4 "Chai & Iron" রেফারেন্স প্রজেক্ট |
| `mm_reels/` | আপনার নিজের তৈরি বাংলা ও অন্যান্য রিল প্রজেক্ট |

---

## নোট
এই স্কিলটি Meanwhile Mayank-এর বিজ্ঞানভিত্তিক রিলের *ভিজ্যুয়াল ও এডিটিং স্টাইল* থেকে অনুপ্রাণিত। এর সাথে মূল নির্মাতার কোনো প্রাতিষ্ঠানিক সম্পর্ক নেই; এখানে থাকা সব অ্যাসেট, ছবি ও সাউন্ড নিজস্ব বা কোড-জেনারেটেড, এবং প্রতিটি রিলে আপনি নিজের টপিক ও কণ্ঠ ব্যবহার করেন। মূল মোবাইল পোর্টের ভিত্তি তৈরি করেছে Grow With AST।
