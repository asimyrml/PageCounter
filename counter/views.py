from django.shortcuts import render
from .services import increment_page_view
from .upsonic_agent import classify_traffic_level


def home(request):
    # 1) Sayacı artır
    count = increment_page_view()

    # 2) Upsonic ile trafik seviyesini sınıflandır
    level = classify_traffic_level(count)  # "LOW" / "MEDIUM" / "HIGH"

    # 3) Seviyeye göre Türkçe metinleri biz belirleyelim
    titles = {
        "LOW": "Düşük trafik",
        "MEDIUM": "Orta trafik",
        "HIGH": "Yüksek trafik",
    }

    descriptions = {
        "LOW": (
            "Bu sayfa şu anda az ziyaret ediliyor. "
            "Trafiği artırmak için sayfayı paylaşmayı düşünebilirsin."
        ),
        "MEDIUM": (
            "Sayfanın trafiği normal seviyede. "
            "Düzenli ziyaretler almaya devam ediyor."
        ),
        "HIGH": (
            "Sayfa şu anda yoğun trafik alıyor! "
            "Birçok kişi bu sayfayı görüntülüyor."
        ),
    }

    context = {
        "count": count,
        "traffic_level": level,
        "traffic_title": titles.get(level, "Orta trafik"),
        "traffic_description": descriptions.get(level, ""),
    }
    return render(request, "home.html", context)
