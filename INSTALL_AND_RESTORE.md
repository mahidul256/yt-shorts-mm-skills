# নতুন পরিবেশে ইনস্টল, ব্যাকআপ রিস্টোর ও GitHub সিঙ্ক গাইড

এই গাইডটি তাদের জন্য, যারা এই স্কিলটি (`meanwhile-mayank-style-mobile-AST`) নতুন কোনো **AntiGem**, **Termux / Linux**, অথবা **Gemini App / Claude.ai** পরিবেশে ব্যবহার করতে চান বা সিস্টেম রিসেট/ডিলিট করার পর সবকিছু হুবহু ফিরিয়ে আনতে চান।

---

## ১. নতুন AntiGem বা Termux-এ পুরো স্কিল ফিরিয়ে আনা

### ধাপ ১: GitHub-এ লগইন করা (Repo-টি Private হলে)
নতুন পরিবেশের টার্মিনালে গিয়ে `gh` দিয়ে লগইন করুন:

```bash
gh auth login
```

লগইন হয়ে গেলে আপনার Private repo থেকে পুরো স্কিলটি clone করুন:

```bash
cd ~/projects
git clone https://github.com/mahidul256/yt-shorts-mm-skills.git meanwhile-mayank-style-mobile-AST
cd meanwhile-mayank-style-mobile-AST
```

> **টিপস:** প্রজেক্টের ভারী আউটপুট ভিডিও (`out/`) `.gitignore`-এ বাদ দেওয়া আছে, তবে সব স্ক্রিপ্ট, `SKILL.md`, বাংলা ফন্ট, SFX, মিউজিক, টেমপ্লেট এবং `mm_reels/`-এর সোর্স ও অ্যাসেটগুলো GitHub থেকেই চলে আসবে।

---

### ধাপ ২: প্রয়োজনীয় Termux সিস্টেম প্যাকেজ ইনস্টল
নতুন Termux বা AntiGem পরিবেশে ভিডিও রেন্ডার ও বাংলা যুক্তাক্ষর ঠিকমতো দেখানোর জন্য নিচের প্যাকেজগুলো ইনস্টল থাকা দরকার (GitHub repo-তে OS প্যাকেজ থাকে না, তাই এটি একবারই করতে হয়):

```bash
pkg update
pkg install python python-pillow python-numpy ffmpeg
```

**কেন এগুলো লাগে?**
- `python` — মূল স্ক্রিপ্ট ও টাইমলাইন ইঞ্জিন চালানোর জন্য
- `python-pillow` — ইমেজ কম্পোজিটিং ও `raqm` / HarfBuzz দিয়ে **বাংলা যুক্তাক্ষর সঠিকভাবে রেন্ডার** করার জন্য
- `python-numpy` — দ্রুত ফ্রেম প্রসেসিং ও মোশন ব্লার/গ্রেইন ইফেক্টের জন্য
- `ffmpeg` — ভয়েসওভার, SFX ও মিউজিক মিশিয়ে `1080x1920` H.264/AAC MP4 বানানোর জন্য

---

### ধাপ ৩: পরিবেশ ঠিক আছে কিনা যাচাই করা
সবকিছু সঠিকভাবে সেটআপ হয়েছে কিনা দেখতে নিচের কমান্ডগুলো চালান:

```bash
python3 scripts/check_cloud_env.py
python3 templates/bangla_starter/reel.py --snap
```

`check_cloud_env.py` যদি `ffmpeg` এবং `Pillow` + `NumPy` সাপোর্ট দেখায়, তাহলে আপনি সম্পূর্ণ প্রস্তুত।

---

### ধাপ ৪: নতুন AntiGem-এ এজেন্টকে চিনিয়ে দেওয়া (ঐচ্ছিক)
এই repo-এর ভেতরে `SKILL.md`, `AGENTS.md` এবং `GEMINI.md` আগে থেকেই দেওয়া আছে।
- সরাসরি `meanwhile-mayank-style-mobile-AST` ফোল্ডারে কাজ করলে এজেন্ট নিজেই `SKILL.md` পড়ে নিয়ম বুঝে নেবে।
- যেকোনো প্রজেক্ট থেকে সরাসরি স্কিলটি অ্যাক্সেস করতে চাইলে `~/.agents/skills/`-এ একটি symlink তৈরি করতে পারেন:

```bash
mkdir -p ~/.agents/skills
ln -s ~/projects/meanwhile-mayank-style-mobile-AST ~/.agents/skills/mm-reels-bangla
```

---

## ২. ভবিষ্যতে আপডেট করলে GitHub-এ সিঙ্ক করা

যখনই নতুন কোনো স্ক্রিপ্ট, বাংলা ফন্ট, মিউজিক, SFX বা নতুন রিল (`mm_reels/`) যোগ বা পরিবর্তন করবেন, তখন নিচের কমান্ডে (বা AntiGem এজেন্টকে বলে) GitHub-এ আপলোড করে রাখুন:

```bash
git status
git add -A
git commit -m "Update MM Reels skill / reels"
git push origin main
```

এতে আপনার সবশেষ পরিবর্তন সবসময় `https://github.com/mahidul256/yt-shorts-mm-skills` repo-তে সুরক্ষিত থাকবে।

---

## ৩. Gemini App / Claude.ai / ChatGPT (Cloud Chat)-এ ব্যবহার

যদি Termux ছাড়া ফোনের কোনো চ্যাট অ্যাপে (যেমন Gemini App বা Claude.ai) এটি ব্যবহার করতে চান:

1. GitHub থেকে পুরো repo-টি **Download ZIP** করুন (বা ফোল্ডারটি `.zip` করুন)।
2. চ্যাটে `.zip` ফাইলটি আপলোড করে লিখুন:
   `Use the skill in this zip (SKILL.md). Start: make me a Meanwhile Mayank style reel.`
3. **সতর্কতা:** কিছু ক্লাউড স্যান্ডবক্সে `libraqm`/`harfbuzz` বা `ffmpeg` না থাকলে বাংলা যুক্তাক্ষর ভেঙে যেতে পারে বা শুধু AVI/নীরব MP4 তৈরি হতে পারে। সেক্ষেত্রে `scripts/check_cloud_env.py` আগে থেকেই জানিয়ে দেবে।

---

## ৪. এই কাস্টম ভার্সনে কী কী বিশেষ নিয়ম যুক্ত আছে?

মূল `growithAST/meanwhile-mayank-style-mobile-AST` repo-এর ওপর এই কাস্টম সংস্করণে নিচের সুবিধাগুলো যোগ করা হয়েছে (বিস্তারিত `SKILL.md`-এর §8-এও আছে):
- **বাংলা ফন্ট ও যুক্তাক্ষর:** `assets/fonts/`-এ `NotoSansBengali-Bold.ttf`, `NotoSansBengali-Regular.ttf`, `Goutomi-Unicode.ttf` ও `Kalpana-Unicode.ttf` যুক্ত আছে এবং `scripts/mm_engine.py` (`draw_text_ls`) non-ASCII লেখা একবারে রেন্ডার করার জন্য প্যাচ করা।
- **ভয়েসওভার সিঙ্ক:** আপলোড করা ভয়েস শুনে `scripts/align_voice.py`-এর বিরতি (pause) টাইমস্ট্যাম্প অনুযায়ী প্রতিটি বিট মেলানো হয়।
- **অতিরিক্ত অডিও ও অ্যাসেট:** `assets/music/`-এ ৫টি ব্যাকগ্রাউন্ড ট্র্যাক, `assets/sfx/`-এ ১৬টি SFX WAV এবং নতুন অ্যাসেট যোগ করার জন্য `scripts/add_asset.py` ও `templates/bangla_starter/` রয়েছে।
