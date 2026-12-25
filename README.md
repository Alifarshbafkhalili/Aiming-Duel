<div align="center">

# 🎯 Aiming Duel
# 🎯 دوئل نشانه‌گیری

**A Two-Player Shooting Competition — Educational Physics & Math Game**
**مسابقهٔ تیراندازی دو نفره — بازی آموزشی فیزیک و ریاضی**

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue)](https://python.org)
[![License](https://img.shields.io/badge/License-MIT-yellow)](LICENSE)
[![Dependencies](https://img.shields.io/badge/Dependencies-None-brightgreen)]()
[![Educational](https://img.shields.io/badge/Educational-Physics%20%7C%20Math%20%7C%20Code-purple)]()

**An ATLAS FBG Accelerator Production**
**اثری از شتابدهنده فرا بعد گستران اطلس ATLAS FBG**
📧 [alifarshbafkhalili@gmail.com](mailto:alifarshbafkhalili@gmail.com)

</div>

---

## 🌍 Languages / زبان‌ها

| Language | فارسی | English |
|----------|-------|---------|
| **Code** | `fa` | `en` |
| **Direction** | RTL | LTR |

---

## 🇬🇧 English

### About the Game
**Aiming Duel** is a turn-based, two-player shooting competition built with Python's `turtle` graphics library. Players enter their names, then take turns aiming and shooting arrows at moving targets. The game combines **physics** (gravity), **precision aiming**, and **strategic timing** — making it an **educational game** that teaches physics, mathematics, and programming concepts through play.

### 🎓 What This Game Teaches
This is not just a game — it is an **educational tool** that demonstrates:

| Concept | Where in the Code | What You Learn |
|---------|-------------------|----------------|
| **Projectile Motion** | `GRAVITY = 0.22`, `vy -= GRAVITY` | How gravity curves a flying object into a parabola |
| **Trigonometry** | `math.cos(angle)`, `math.sin(angle)` | How sine and cosine decompose velocity into x/y components |
| **Angles in Radians** | `math.radians(p["angle"])` | Converting degrees to radians for math functions |
| **Euclidean Distance** | `math.hypot(x - tx, y - ty)` | How to compute distance between two points |
| **Coordinate Geometry** | `x`, `y` for player, target, arrow | Working with Cartesian coordinates in 2D space |
| **Velocity Vectors** | `vx = cos(angle) * speed`, `vy = sin(angle) * speed` | How a vector is built from angle and magnitude |
| **Step-by-Step Simulation** | `arrow["x"] += arrow["vx"] * 0.35` | How games simulate continuous motion frame by frame |
| **Circle Geometry** | `TARGET_RADII`, `dot()` | Concentric circles and radius-based hit detection |
| **Loops & Conditionals** | `for`, `if` in `animate()` and `score_at()` | Control flow in real programs |
| **Turn-Based Logic** | `active_player`, `turn_shots`, `TURN_SHOTS = 3` | State management and game rules |
| **Functions & Modularity** | `shoot()`, `score_at()`, `finish_turn()`, `end_game()` | Breaking a program into reusable pieces |

### ✨ Features
- 🎯 Two-player turn-based gameplay
- 🏹 Realistic arrow physics with gravity
- 🎪 5 moving targets of different sizes
- 🧮 Bullseye scoring: 10, 7, 5, 3, 1
- 🎨 Colorful visual interface
- 📖 Built-in help panel (press `H`)
- ⚡ No external dependencies — pure Python standard library
- 🖥️ Works on Windows, macOS, and Linux
- 🎓 Educational: teaches physics, math, and programming

### 📋 Requirements
- **Python 3.8+**
- **Tkinter** (usually included with Python)
- On Linux: `sudo apt install python3-tk`

### ⚙️ Installation
```bash
# 1. Clone the repository
git clone https://github.com/USERNAME/Aiming-Duel.git
cd Aiming-Duel

# 2. Run the game (no pip install needed!)
python aiming_duel.py
```

### 🎮 Controls
| Key | Action |
|-----|--------|
| `A` / `D` or `←` / `→` | Adjust aiming angle |
| `W` / `S` | Decrease / increase shot power |
| `Space` | Shoot the arrow |
| `H` | Show / hide help panel |
| `Esc` | Quit the game |

### 📊 Scoring
| Ring | Points |
|------|--------|
| Bullseye (center) | 10 |
| Second ring | 7 |
| Third ring | 5 |
| Fourth ring | 3 |
| Outer ring | 1 |

Each player gets **3 shots per turn**. After all 3 shots, the turn passes to the other player.

### 🧠 How to Use It in the Classroom
1. **Physics teacher:** Use the game to demonstrate projectile motion, gravity, and velocity vectors.
2. **Math teacher:** Use the aiming system to teach trigonometry, angles, and coordinate geometry.
3. **Programming teacher:** Read the source code with students to explain loops, functions, and simulation.
4. **Students:** Play, observe the arrow's parabolic path, and calculate the expected angle before shooting.

---

## 🇮🇷 فارسی

### دربارهٔ بازی
**دوئل نشانه‌گیری** یک مسابقهٔ تیراندازی دو نفرهٔ نوبتی است که با کتابخانهٔ `turtle` پایتون ساخته شده. بازیکنان نام خود را وارد می‌کنند، سپس به‌نوبت به سمت اهداف متحرک نشانه‌گیری کرده و تیر می‌اندازند. این بازی **فیزیک** (گرانش)، **دقت در نشانه‌گیری** و **زمان‌بندی استراتژیک** را ترکیب می‌کند — و یک **بازی آموزشی** است که مفاهیم فیزیک، ریاضی و برنامه‌نویسی را از طریق بازی آموزش می‌دهد.

### 🎓 این بازی چه چیزی آموزش می‌دهد؟
این فقط یک بازی نیست — یک **ابزار آموزشی** است که این مفاهیم را نشان می‌دهد:

| مفهوم | کجای کد | چه یاد می‌گیری |
|-------|---------|----------------|
| **حرکت پرتابه** | `GRAVITY = 0.22`، `vy -= GRAVITY` | چگونه گرانش مسیر جسم پرتاب‌شده را به سهمی تبدیل می‌کند |
| **مثلثات** | `math.cos(angle)`، `math.sin(angle)` | چگونه سینوس و کسینوس بردار سرعت را به مؤلفه‌های x و y تجزیه می‌کنند |
| **زاویه به رادیان** | `math.radians(p["angle"])` | تبدیل درجه به رادیان برای توابع ریاضی |
| **فاصلهٔ اقلیدسی** | `math.hypot(x - tx, y - ty)` | محاسبهٔ فاصلهٔ بین دو نقطه |
| **هندسهٔ مختصات** | `x`، `y` برای بازیکن، هدف، تیر | کار با مختصات دکارتی در فضای دوبعدی |
| **بردار سرعت** | `vx = cos(angle) * speed`، `vy = sin(angle) * speed` | ساخت بردار از زاویه و اندازه |
| **شبیه‌سازی گام‌به‌گام** | `arrow["x"] += arrow["vx"] * 0.35` | چگونه بازی‌ها حرکت پیوسته را فریم‌به‌فریم شبیه‌سازی می‌کنند |
| **هندسهٔ دایره** | `TARGET_RADII`، `dot()` | دایره‌های هم‌مرکز و تشخیص برخورد بر اساس شعاع |
| **حلقه و شرط** | `for`، `if` در `animate()` و `score_at()` | کنترل جریان در برنامه‌های واقعی |
| **منطق نوبتی** | `active_player`، `turn_shots`، `TURN_SHOTS = 3` | مدیریت وضعیت و قوانین بازی |
| **توابع و ماژولاریتی** | `shoot()`، `score_at()`، `finish_turn()`، `end_game()` | شکستن برنامه به قطعه‌های قابل‌استفادهٔ مجدد |

### ✨ ویژگی‌ها
- 🎯 گیم‌پلی دو نفرهٔ نوبتی
- 🏹 فیزیک واقع‌گرایانهٔ تیر با گرانش
- 🎪 ۵ هدف متحرک با اندازه‌های مختلف
- 🧮 امتیازدهی مرکز: ۱۰، ۷، ۵، ۳، ۱
- 🎨 رابط بصری رنگی
- 📖 پنل راهنمای داخلی (کلید `H`)
- ⚡ بدون وابستگی خارجی — فقط کتابخانهٔ استاندارد پایتون
- 🖥️ روی Windows، macOS و Linux اجرا می‌شود
- 🎓 آموزشی: فیزیک، ریاضی و برنامه‌نویسی را آموزش می‌دهد

### 📋 نیازمندی‌ها
- **Python 3.8+**
- **Tkinter** (معمولاً همراه پایتون نصب است)
- در لینوکس: `sudo apt install python3-tk`

### ⚙️ نصب
```bash
# ۱. دریافت مخزن
git clone https://github.com/USERNAME/Aiming-Duel.git
cd Aiming-Duel

# ۲. اجرای بازی (نیازی به pip install نیست!)
python aiming_duel.py
```

### 🎮 کنترل‌ها
| کلید | عملکرد |
|------|--------|
| `A` / `D` یا `←` / `→` | تنظیم زاویهٔ نشانه‌گیری |
| `W` / `S` | کاهش / افزایش قدرت شوت |
| `Space` | شوت تیر |
| `H` | نمایش / پنهان‌کردن راهنما |
| `Esc` | خروج از بازی |

### 📊 امتیازدهی
| حلقه | امتیاز |
|------|--------|
| مرکز (سیبل) | ۱۰ |
| حلقهٔ دوم | ۷ |
| حلقهٔ سوم | ۵ |
| حلقهٔ چهارم | ۳ |
| حلقهٔ بیرونی | ۱ |

هر بازیکن **۳ شات در هر نوبت** دارد. پس از ۳ شات، نوبت به بازیکن دیگر می‌رسد.

### 🧠 نحوهٔ استفاده در کلاس درس
1. **دبیر فیزیک:** از بازی برای نمایش حرکت پرتابه، گرانش و بردار سرعت استفاده کند.
2. **دبیر ریاضی:** از سیستم نشانه‌گیری برای آموزش مثلثات، زاویه و هندسهٔ مختصات استفاده کند.
3. **دبیر برنامه‌نویسی:** کد منبع را با دانش‌آموزان بخواند و حلقه‌ها، توابع و شبیه‌سازی را توضیح دهد.
4. **دانش‌آموزان:** بازی کنند، مسیر سهمی تیر را مشاهده کنند و زاویهٔ مورد انتظار را قبل از شوت محاسبه کنند.

---

## 🏢 About ATLAS FBG / دربارهٔ ATLAS FBG

**ATLAS FBG Accelerator** is ready to collaborate on building **full original versions** and even **metaverse, virtual reality (VR), and augmented reality (AR)** editions of this project.

**شتابدهندهٔ ATLAS FBG** آمادهٔ همکاری برای ساخت **نسخه‌های اصلی** و حتی **نسخه‌های متاورس، واقعیت مجازی (VR) و واقعیت افزوده (AR)** این پروژه است.

### 📞 Contact / تماس
📧 **Email:** [alifarshbafkhalili@gmail.com](mailto:alifarshbafkhalili@gmail.com)

---

## 🗺️ Roadmap / نقشهٔ راه

- [x] v0.1 — Initial release (educational physics & math game)
- [ ] v0.2 — Classroom mode (teacher dashboard, lesson plans)
- [ ] v0.3 — Additional subjects (chemistry, biology simulations)
- [ ] Mobile version (Android / iOS)
- [ ] Metaverse edition
- [ ] VR edition
- [ ] AR edition

---

## 📄 License / مجوز

MIT License — see [LICENSE](LICENSE)

---

## 👤 Author / نویسنده

**Ali Farshbaf Khalili** — *ATLAS FBG Accelerator*
**علی فرشباف خلیلی** — *شتابدهنده فرا بعد گستران اطلس ATLAS FBG*
📧 [alifarshbafkhalili@gmail.com](mailto:alifarshbafkhalili@gmail.com)

---

<div align="center">

**Made with ❤️ by ATLAS FBG Accelerator**
**ساخته‌شده با ❤️ توسط شتابدهندهٔ ATLAS FBG**

</div>
