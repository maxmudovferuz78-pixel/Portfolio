"""
Sayt uchun statik (hardcoded) ma'lumotlar.
Ma'lumotlar bazasi ishlatilmagani uchun barcha kontent shu yerda saqlanadi.
O'zingizning ma'lumotlaringiz bilan bemalol almashtiring.
"""

PROFILE = {
    "full_name": "Ism Familiya",
    "role": "Backend Developer",
    "tagline": "API'lar orqasidagi mantiqni quraman — tez, ishonchli, masshtablanuvchi.",
    "bio": (
        "Men backend dasturchiman va server tomonidagi arxitektura, "
        "ma'lumotlar bazasi dizayni hamda REST API'larni ishlab chiqishga ixtisoslashganman. "
        "Bu matnni o'z tajribangiz va yo'nalishingiz bilan almashtiring."
    ),
    "location": "Toshkent, O'zbekiston",
    "avatar_initials": "II",  # Ism Ismoilov kabi bosh harflar
    "avatar_image": "images/avatar-placeholder.jpg",  # static/ papkasiga nisbatan yo'l
    "status": "online",  # online | busy | offline — status nuqtasi uchun
    "years_experience": 2,
}

SKILLS = [
    {"category": "Tillar", "items": ["Python", "SQL"]},
    {"category": "Freymvorklar", "items": ["Django", "Django REST Framework",]},
    {"category": "Ma'lumotlar bazasi", "items": ["PostgreSQL", "Redis", "SQLite"]},
    {"category": "Vositalar", "items": ["Docker", "Git",]},
]

PROJECTS = [
    {
        "id": 1,
        "name": "Loyiha Nomi 1",
        "method": "GET",
        "endpoint": "/api/v1/projects/1",
        "description": "Loyiha haqida qisqa tavsif — nima muammoni hal qilgani va qanday natija bergani.",
        "tech": ["Django", "PostgreSQL", "Docker"],
        "status_code": 200,
        "github_url": "https://github.com/username/project-1",
        "demo_url": "",
        "image": "images/project-1.jpg",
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
        "period": "2024 — hozirgi kun",
        "description": "Vazifalaringiz va yutuqlaringiz haqida qisqa tavsif yozing.",
    },
    {
        "role": "Junior Developer",
        "company": "Oldingi Kompaniya",
        "period": "2023 — 2024",
        "description": "Vazifalaringiz va yutuqlaringiz haqida qisqa tavsif yozing.",
    },
]

SOCIALS = [
    {"label": "GitHub", "url": "https://github.com/username", "icon": "github"},
    {"label": "LinkedIn", "url": "https://linkedin.com/in/username", "icon": "linkedin"},
]

CONTACT = {
    "email": "email@example.com",
    "email_url": "mailto:email@example.com",
    "telegram": "@username",
    "telegram_url": "https://t.me/username",
    "availability": "Yangi loyihalar uchun ochiqman",
}

NAV_ITEMS = [
    {"label": "Bosh sahifa", "method": "GET", "path": "/", "anchor": "hero"},
    {"label": "Men haqimda", "method": "GET", "path": "/about", "anchor": "about"},
    {"label": "Ko'nikmalar", "method": "GET", "path": "/skills", "anchor": "skills"},
    {"label": "Loyihalar", "method": "GET", "path": "/projects", "anchor": "projects"},
    {"label": "Aloqa", "method": "POST", "path": "/contact", "anchor": "contact"},
]
