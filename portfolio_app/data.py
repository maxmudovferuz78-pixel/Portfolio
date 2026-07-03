"""
Sayt uchun statik (hardcoded) ma'lumotlar.
Ma'lumotlar bazasi ishlatilmagani uchun barcha kontent shu yerda saqlanadi.
O'zingizning ma'lumotlaringiz bilan bemalol almashtiring.
"""

PROFILE = {
    "full_name": "Feruz Maxmudov",
    "role": "Backend Developer",
    "tagline": "Python, Django va FastAPI yordamida yuqori yuklanishga bardoshli kodlar, kuchli API'lar va ishonchli backend arxitekturalarini yarataman. Murakkab biznes muammolarni toza va samarali kod orqali hal etish — mening asosiy maqsadim.",
    "bio": (
        "Python Backend Dasturchi | Yuqori yuklamali tizimlar (High-Load) va modulli monolit arxitekturasiga ixtisoslashgan. Toza kod, optimizatsiya va AI (sun'iy intellekt) integratsiyalariga ishtiyoqi baland."
    ),
    "location": "Qashqadaryo, O'zbekiston",
    "avatar_initials": "F",  # Ism Ismoilov kabi bosh harflar
    "avatar_image": "images/photo_2026-07-01_21-34-48.jpg",  # static/ papkasiga nisbatan yo'l
    "status": "online",  # online | busy | offline — status nuqtasi uchun
    "years_experience": "",
}

SKILLS = [
    {"category": "Tillar", "items": ["Python", "SQL"]},
    {"category": "Freymvorklar", "items": ["Django", "Django REST Framework", "DRF", "Telegram bot"]},
    {"category": "Ma'lumotlar bazasi", "items": ["PostgreSQL",  "SQLite"]},
    {"category": "Vositalar", "items": ["Docker", "Git", "Celery", "Github", "Redis", "Cloude ai", "Swagger"]},
]

PROJECTS = [
    {
        "id": 1,
        "name": "SmartTaxi",
        "method": "GET",
        "endpoint": "/api/v1/projects/1",
        "description": "Loyiha haqida qisqa tavsif — nima muammoni hal qilgani va qanday natija bergani.",
        "tech": ["Django", "PostgreSQL", "Docker"],
        "status_code": 200,
        "github_url": "https://github.com/username/project-1",
        "demo_url": "",
        "image": "images/img.png",
    },
    {
        "id": 2,
        "name": "Loyiha Nomi 2",
        "method": "POST",
        "endpoint": "/api/v1/projects/2",
        "description": "Loyiha haqida qisqa tavsif — nima muammoni hal qilgani va qanday natija bergani.",
        "tech": ["FastAPI", "Redis", "Celery"],
        "status_code": 201,
        "github_url": "https://github.com/username/project-2",
        "demo_url": "",
        "image": "images/project-2.jpg",
    },
    {
        "id": 3,
        "name": "Loyiha Nomi 3",
        "method": "GET",
        "endpoint": "/api/v1/projects/3",
        "description": "Loyiha haqida qisqa tavsif — nima muammoni hal qilgani va qanday natija bergani.",
        "tech": ["Django REST", "JWT", "Swagger"],
        "status_code": 200,
        "github_url": "https://github.com/username/project-3",
        "demo_url": "",
        "image": "images/project-3.jpg",
    },
]

EXPERIENCE = [
    {
        "role": "Backend Developer",
        "company": "Kompaniya Nomi",
        "period": "2026 — hozirgi kun",
        "description": "Vazifalaringiz va yutuqlaringiz haqida qisqa tavsif yozing.",
    },
    {
        "role": "Junior Developer",
        "company": "Oldingi Kompaniya",
        "period": "2026",
        "description": "Vazifalaringiz va yutuqlaringiz haqida qisqa tavsif yozing.",
    },
]

SOCIALS = [
    {"label": "GitHub", "url": "https://github.com/maxmudovferuz78-pixel", "icon": "github"},
    {"label": "LinkedIn", "url": "http://www.linkedin.com/in/maxmudov-feruz-30b658404", "icon": "linkedin"},
]

CONTACT = {
    "email": "maxmudovferuz78@gmail.com",
    "email_url": "mailto:maxmudovferuz78.com",
    "telegram": "@Feruz_0111",
    "telegram_url": "https://t.me/Feruz_0111",
    "availability": "Yangi loyihalar uchun ochiqman",
}

NAV_ITEMS = [
    {"label": "Bosh sahifa", "method": "GET", "path": "Bosh sahifa", "anchor": "hero"},
    {"label": "Men haqimda", "method": "GET", "path": "Men haqimda", "anchor": "about"},
    {"label": "Ko'nikmalar", "method": "GET", "path": "Ko'nikmalar", "anchor": "skills"},
    {"label": "Loyihalar", "method": "GET", "path": "Loyihalar", "anchor": "projects"},
    {"label": "Aloqa", "method": "POST", "path": "Aloqa", "anchor": "contact"},
]
