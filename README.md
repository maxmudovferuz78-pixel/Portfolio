# Portfolio — Django loyihasi

Backend dasturchi uchun shaxsiy portfolio sayti. Ma'lumotlar bazasisiz, statik
kontent bilan ishlaydi (kontentni o'zgartirish uchun `portfolio_app/data.py`
faylini tahrirlang).

## O'rnatish

```bash
# 1. Virtual muhit yarating (ixtiyoriy, lekin tavsiya etiladi)
python -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate

# 2. Kutubxonalarni o'rnating
pip install -r requirements.txt

# 3. Serverni ishga tushiring
python manage.py runserver
```

Brauzerda oching: http://127.0.0.1:8000

## Kontentni o'zgartirish

Barcha matn (ism, bio, ko'nikmalar, loyihalar, aloqa ma'lumotlari)
`portfolio_app/data.py` faylida joylashgan. O'sha faylni tahrirlab,
o'z ma'lumotlaringizni kiriting — sayt avtomatik yangilanadi.

## Loyiha tuzilishi

```
portfolio/
├── manage.py
├── requirements.txt
├── config/                  # Django sozlamalari (settings, urls, wsgi)
└── portfolio_app/
    ├── data.py               # <-- Barcha kontent shu yerda
    ├── views.py               # Sahifa va contact-form logikasi
    ├── urls.py
    ├── templates/
    │   └── portfolio_app/
    │       ├── base.html
    │       └── home.html
    └── static/
        ├── css/style.css
        └── js/script.js
```

## Contact formasi haqida

Hozircha forma faqat xabarni qabul qildi degan tasdiqni ko'rsatadi
(ma'lumotlar bazasi yo'q). Agar haqiqiy email yuborish yoki bazaga
saqlash kerak bo'lsa, `portfolio_app/views.py` ichidagi
`contact_submit` funksiyasini kengaytiring.

## Production uchun eslatma

Ishlab chiqarish (production) muhitiga chiqarishdan oldin:
- `config/settings.py` da `DEBUG = False` qiling
- `SECRET_KEY` ni maxfiy va tasodifiy qiymatga almashtiring
- `ALLOWED_HOSTS` ni o'z domeningiz bilan cheklang
- `python manage.py collectstatic` buyrug'ini ishga tushiring
