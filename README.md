# Utility Problem Reporting Bot — Full MVP

Elektr, gaz va suv muammolari bo‘yicha murojaatlarni qabul qilish, rasm/manzil bilan saqlash, operator orqali mutaxassisga biriktirish va holatini kuzatish uchun Telegram bot + FastAPI + Admin Panel.

## Rollar
- **User**: ro‘yxatdan o‘tadi, murojaat yuboradi, faqat o‘z murojaatlarini ko‘radi.
- **Operator**: murojaatlarni ko‘radi, qabul qiladi/rad etadi, mutaxassisga biriktiradi.
- **Technician**: o‘ziga biriktirilgan murojaatlarni ko‘radi va bajarilish holatini yangilaydi.
- **Admin**: barcha murojaatlar, foydalanuvchilar, xodimlar va statistikani boshqaradi.

## 1. Talablar
- Python 3.11 yoki 3.12
- Telegram bot uchun BotFather tokeni
- PostgreSQL (ixtiyoriy: SQLite bilan ham lokal test qilish mumkin)
- VS Code

## 2. O‘rnatish (Windows PowerShell)
```powershell
# ZIP ochilgan loyiha papkasiga kiring
python -m venv venv
venv\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements.txt

# .env.example nusxasini .env nomi bilan yarating
Copy-Item .env.example .env
```

`.env` ichidagi `SECRET_KEY` va `BOT_API_SECRET` qiymatlarini o‘zgartiring. Telegram bot ishlatish uchun `BOT_TOKEN` ga BotFather tokenini yozing.

### PostgreSQL bilan
```powershell
docker compose up -d db
```
`.env` dagi `DATABASE_URL` namunaviy qiymat bilan ishlaydi.

### PostgreSQLsiz tezkor sinov
`.env` dagi `DATABASE_URL` ni quyidagiga almashtiring:
```env
DATABASE_URL=sqlite+aiosqlite:///./utility.db
```

## 3. Admin yaratish
Server birinchi marta ishga tushgach, boshqa terminalda:
```powershell
python -m app.create_admin
```
Skript admin login va parolini so‘raydi. Parolni kuchli tanlang.

## 4. Backend va Admin Panelni ishga tushirish
```powershell
uvicorn app.main:app --reload
```
Brauzer:
- Admin Panel: http://127.0.0.1:8000/admin
- API hujjatlari: http://127.0.0.1:8000/docs
- Health: http://127.0.0.1:8000/api/v1/health

Admin panelga `python -m app.create_admin` da yaratgan login/parol bilan kiring.

## 5. Telegram botni ishga tushirish
`.env` ichida `BOT_TOKEN` to‘ldirilgan bo‘lsin. Alohida terminalda:
```powershell
python -m app.bot.run
```
Bot menyusidan yangi murojaat yuborish mumkin. Bot polling rejimida ishlaydi.

## 6. API qisqacha
- `POST /api/v1/auth/register` — foydalanuvchi ro‘yxatdan o‘tishi
- `POST /api/v1/auth/login` — token olish
- `GET /api/v1/reports` — rolga qarab murojaatlarni ko‘rish
- `POST /api/v1/reports` — murojaat yaratish (Bearer token)
- `GET /api/v1/reports/{id}` — murojaat tafsiloti
- `PATCH /api/v1/reports/{id}/status` — statusni yangilash (xodim)
- `POST /api/v1/reports/{id}/assign` — mutaxassisga biriktirish (operator/admin)
- `GET /api/v1/dashboard/stats` — admin/operator statistikasi
- `GET /api/v1/users` — admin foydalanuvchilar ro‘yxati
- `POST /api/v1/bot/reports` — Telegram bot uchun ichki endpoint (X-Bot-Secret)

## 7. Murojaat statuslari
`new` → `accepted` → `in_progress` → `resolved` → `closed`
Operator `rejected` holatini ham belgilashi mumkin.

## 8. Muhim xavfsizlik eslatmalari
- `.env` faylini hech qachon GitHub'ga yuklamang.
- `SECRET_KEY`, `BOT_API_SECRET`, bot tokenini boshqalarga bermang.
- Bu loyiha o‘quv/portfolio uchun ishlaydigan MVP. Haqiqiy kommunal xizmatga ulashdan oldin HTTPS, zaxira nusxa, monitoring, virus tekshiruvi, rate limiting, audit va tashkilot talablari bo‘yicha qo‘shimcha xavfsizlik tekshiruvi kerak.
- Murojaatda gaz hidi yoki elektr simi uzilishi kabi hayot uchun xavfli holat bo‘lsa, bot javobini kutmasdan favqulodda xizmatga murojaat qilish kerak.
