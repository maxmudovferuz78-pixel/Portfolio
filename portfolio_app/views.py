from django.shortcuts import render, redirect
from django.contrib import messages

from . import data


def home(request):
    terminal_json = {
        "name": data.PROFILE["full_name"],
        "role": data.PROFILE["role"],
        "location": data.PROFILE["location"],
        "experience_years": data.PROFILE["years_experience"],
        "skills": [item for group in data.SKILLS for item in group["items"]][:6],
        "status": "available_for_hire",
    }
    context = {
        "profile": data.PROFILE,
        "skills": data.SKILLS,
        "projects": data.PROJECTS,
        "experience": data.EXPERIENCE,
        "socials": data.SOCIALS,
        "contact": data.CONTACT,
        "nav_items": data.NAV_ITEMS,
        "terminal_json": terminal_json,
    }
    return render(request, "portfolio_app/home.html", context)


def contact_submit(request):
    """
    Oddiy contact-form handler. Ma'lumotlar bazasi ishlatilmagani uchun
    hozircha xabar shunchaki tasdiqlanadi. Keyinchalik bu yerga email
    yuborish yoki bazaga saqlash logikasini qo'shishingiz mumkin.
    """
    if request.method == "POST":
        name = request.POST.get("name", "").strip()
        email = request.POST.get("email", "").strip()
        message = request.POST.get("message", "").strip()

        if name and email and message:
            messages.success(
                request,
                "Xabaringiz qabul qilindi (status: 201 Created). Tez orada javob beraman!",
            )
        else:
            messages.error(
                request,
                "Xatolik (status: 400 Bad Request): barcha maydonlarni to'ldiring.",
            )
    return redirect("/#contact")
