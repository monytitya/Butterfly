# 🛒 Facebook Live Order Bot

Bot នេះ​ចាប់​ comments ពី Facebook Live video ហើយ​ផ្ញើ​ orders ទៅ​ Telegram ដោយ​ស្វ័យ​ប្រវត្តិ។

---

## 📋 របៀបដំណើរការ

```
Facebook Live Comments
        ↓
   Bot Filter (#code)
        ↓
 Telegram Notification
```

---

## ⚙️ Setup (ជំហានៗ)

### 1. Install Python packages
```bash
pip install -r requirements.txt
```

### 2. បង្កើត Facebook App & Token

1. ចូល [Meta for Developers](https://developers.facebook.com)
2. **Create App** → ជ្រើស **Business**
3. **Add Product** → **Facebook Login**
4. ចូល **Graph API Explorer** → ជ្រើស Page របស់អ្នក
5. **Generate Access Token** ជាមួយ permissions:
   - `pages_read_engagement`
   - `pages_show_list`
6. Copy token ទៅ `.env`

> ⚠️ **Long-lived token**: Token ធម្មតា expire ក្នុង 1 ម៉ោង។ ប្រើ [Token Debugger](https://developers.facebook.com/tools/debug/accesstoken/) ដើម្បីបម្លែងជា long-lived token (60 ថ្ងៃ)។

### 3. យក Live Video ID

នៅពេល Live, URL នឹងមានទម្រង់:
```
https://www.facebook.com/your_page/videos/123456789012345
```
ID គឺ: `123456789012345`

### 4. បង្កើត Telegram Bot

1. Chat ជាមួយ [@BotFather](https://t.me/BotFather) នៅ Telegram
2. ផ្ញើ `/newbot` → ដាក់ឈ្មោះ bot
3. Copy **Bot Token**
4. Add bot ទៅ channel/group ដែលចង់ប្រើ
5. យក **Chat ID**:
   - ចូល `https://api.telegram.org/bot<TOKEN>/getUpdates`
   - ឬប្រើ [@userinfobot](https://t.me/userinfobot)

### 5. Config .env

```bash
cp .env.example .env
# Edit .env ហើយបំពេញ values ទាំងអស់
```

### 6. Run Bot

```bash
python bot.py
```

---

## 📦 Order Format ដែល Bot ចាប់បាន

| Comment | Code | Qty |
|---------|------|-----|
| `#001` | 001 | 1 |
| `#001 x2` | 001 | 2 |
| `#001x3` | 001 | 3 |
| `#ABC` | ABC | 1 |
| `#A1 x5` | A1 | 5 |
| `ចង់បាន #001 x2 និង #005` | 001+005 | 2+1 |

Bot ចាប់ **order ច្រើន** នៅក្នុង comment តែមួយបាន!

---

## 📱 Telegram Notification Example

```
🛒 ORDER ថ្មី!
━━━━━━━━━━━━━━━━━━
👤 ឈ្មោះ: សុខ ដារា
🔗 Profile: https://www.facebook.com/100012345678
🕐 ពេលវេលា: 21/05/2026 14:30:22 (UTC)
💬 Comment: #001 x2 #005
━━━━━━━━━━━━━━━━━━
📦 Products:
  • #001  ×2
  • #005  ×1
```

---

## 🔧 Troubleshooting

| បញ្ហា | ដំណោះស្រាយ |
|-------|-----------|
| `Missing .env variables` | Copy `.env.example` → `.env` ហើយបំពេញ |
| `Facebook API error 190` | Token expired → generate ថ្មី |
| `Facebook API error 100` | Video ID ខុស |
| `Telegram error 401` | Bot Token ខុស |
| Bot run ប៉ុន្តែ comment មិនបានចាប់ | ត្រួតពិនិត្យ Video ID ត្រូវជា Live Video |

---

## 📁 Files

```
fb-live-bot/
├── bot.py           ← Main bot script
├── requirements.txt ← Python dependencies
├── .env.example     ← Template for config
├── .env             ← Your config (don't share!)
└── bot.log          ← Log file (auto-created)
```
