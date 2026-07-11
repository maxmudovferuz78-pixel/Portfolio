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
    "avatar_initials": "Feruz Maxmudov",  # Ism Ismoilov kabi bosh harflar
    "avatar_image": "images/photo_2026-07-01_21-34-48.jpg",  # static/ papkasiga nisbatan yo'l
    "status": "online",  # online | busy | offline — status nuqtasi uchun
    "years_experience": "",
}

SKILLS = [
    {"category": "Tillar", "items": ["Python", "SQL"]},
    {"category": "Freymvorklar", "items": ["Django", "Django REST Framework", "DRF", "Telegram bot"]},
    {"category": "Ma'lumotlar bazasi", "items": ["PostgreSQL",  "SQLite"]},
    {"category": "Vositalar", "items": ["Docker", "Git", "CI/CD", "RabbitMQ", "Celery", "Github", "Redis", "Cloude ai", "Swagger"]},
]

PROJECTS = [
    {
        "id": 1,
        "name": "SmartTaxi",
        "method": "GET",
        "endpoint": "/api/v1/projects/1",
        "description": "Shahar atrofi va qishloq hududlari uchun moslashtirilgan mintaqaviy taksi avtomatlashtirish platforma.",
        "tech": ["Python", "Django", "PostgreSQL", "Payme API", "Click API", "Geolocation API", "Telegram Bot API", "SMS Gateway API" , "Celery", "Redis"],
        "status_code": 200,
        "github_url": "https://github.com/maxmudovferuz78-pixel/SmartTaxi",
        "demo_url": "",
        "image": "images/img.png",
    },
    {
        "id": 2,
        "name": "Maxway",
        "method": "POST",
        "endpoint": "/api/v1/projects/2",
        "description": "Django shablonlaridan foydalangan holda ommaviy do'kon va maxsus ma'muriy boshqaruv panelini o'z ichiga olgan to'liq stackli elektron tijorat platforma",
        "tech": ["Python", "Django", "PostgreSQL" "Celery", "Redis"],
        "status_code": 201,
        "github_url": "https://github.com/maxmudovferuz78-pixel/MaxWay",
        "demo_url": "",
        "image": "images/img_3.png",
    },
    {
        "id": 3,
        "name": "Ecommerce",
        "method": "GET",
        "endpoint": "/api/v1/projects/3",
        "description": "Bu platforma koʻplab mustaqil sotuvchilar oʻz mahsulotlarini sota oladigan tizimning (masalan, Uzum Market, Amazon kabi) server, ya'ni orqa foni qismi.",
        "tech": ["Python", "Django", "PostgreSQL", "Docker", "JWT Authentication", "Role-Based Access Control (RBAC)", "Swagger"],
        "status_code": 200,
        "github_url": "https://github.com/maxmudovferuz78-pixel/Ecommerce",
        "demo_url": "",
        "image": "images/img_2.png",
    },
]

EXPERIENCE = [
    {
        "role": "Backend Developer",
        "company": "",
        "period": "2026 — hozirgi kun",
        "description": "Python va Django REST Frameworkda amaliy tajribaga ega bo'lgan motivatsiyaga ega Backend dasturchisi. RESTful API-larini yaratish, JWT autentifikatsiyasini amalga oshirish va Celery, PostgreSQL, Docker va CI/CD kabi vositalar bilan ishlash bo'yicha malakaga ega. Telegram botlari va SMS xizmatlarini o'z ichiga olgan integratsiyalarni ishlab chiqdi. Ishlab chiqarish darajasidagi backend tizimlariga hissa qo'shishga ishtiyoqmand.",
    },
    {
        "role": "Junior Developer",
        "company": "",
        "period": "2026",
        "description": "",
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
