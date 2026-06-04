import os
import uvicorn
from fastapi import FastAPI
from typing import List, Dict

app = FastAPI(title="Kemalar Ma'lumotlar Bazasi API")

kemalar_bazasi = [
    {
        "id": 1,
        "nomi": "Titanic",
        "modeli": "Olympic-class yo'lovchi layneri",
        "tarixi": "1912-yilda o'zining ilk sayohatida muzlikka urilib cho'kib ketgan, tarixdagi eng mashhur fojiaviy kema.",
        "rasmi": "https://example.com/images/titanic.jpg"
    },
    {
        "id": 2,
        "nomi": "Bismarck",
        "modeli": "Bismarck-class linkor (Bronenosets)",
        "tarixi": "Ikkinchi jahon urushida Germaniya HDK tomonidan ishlatilgan ulkan harbiy kema. 1941-yilda cho'ktirilgan.",
        "rasmi": "https://example.com/images/bismarck.jpg"
    },
    {
        "id": 3,
        "nomi": "USS Enterprise (CVN-65)",
        "modeli": "Atom aviatsiyasi tashuvchisi",
        "tarixi": "Dunyodagi birinchi atom energiyasi bilan ishlaydigan aviatsiya tashuvchi kema. 50 yildan ortiq xizmat qilgan.",
        "rasmi": "https://example.com/images/enterprise.jpg"
    },
    {
        "id": 4,
        "nomi": "Santa Maria",
        "modeli": "Karakka (Yelkanli kema)",
        "tarixi": "1492-yilda Xristofor Kolumb Amerika qit'asini kashf etgan ekspeditsiyada foydalangan flagman kemasi.",
        "rasmi": "https://example.com/images/santamaria.jpg"
    },
    {
        "id": 5,
        "nomi": "HMS Victory",
        "modeli": "104-to'pli chiziqli kema (Lineyniy korabl)",
        "tarixi": "Lord Nelson qo'mondonligi ostida 1805-yilgi Trafalgar jangida qatnashgan Qirollik flotining eng mashhur kemasi.",
        "rasmi": "https://example.com/images/hms_victory.jpg"
    },
    {
        "id": 6,
        "nomi": "Yamato",
        "modeli": "Yamato-class linkor",
        "tarixi": "Insoniyat tarixidagi eng og'ir va eng kuchli qurollangan harbiy kema. Ikkinchi jahon urushida Yaponiya tomonidan ishlatilgan.",
        "rasmi": "https://example.com/images/yamato.jpg"
    },
    {
        "id": 7,
        "nomi": "Mayflower",
        "modeli": "Savdo kemasi (Galleon turi)",
        "tarixi": "1620-yilda ingliz sayohatchilarini (Pilgrimlar) Angliyadan Shimoliy Amerikaga (Yangi Dunyoga) olib borgan kema.",
        "rasmi": "https://example.com/images/mayflower.jpg"
    },
    {
        "id": 8,
        "nomi": "USS Missouri (BB-63)",
        "modeli": "Iowa-class linkor",
        "tarixi": "1945-yil 2-sentabrda aynan shu kemaning bortida Ikkinchi jahon urushini yakunlagan Yaponiyaning taslim bo'lish hujjati imzolangan.",
        "rasmi": "https://example.com/images/missouri.jpg"
    },
    {
        "id": 9,
        "nomi": "HMS Beagle",
        "modeli": "Cherokee-class brik-galleon",
        "tarixi": "Charlz Darvin o'zining dunyo bo'ylab ilmiy sayohatini o'tkazgan va evolyutsiya nazariyasiga asos solgan kema.",
        "rasmi": "https://example.com/images/beagle.jpg"
    },
    {
        "id": 10,
        "nomi": "Queen Mary 2",
        "modeli": "Transatlantik yo'lovchi layneri",
        "tarixi": "Hozirgi kunda ham faol ishlayotgan, xizmat ko'rsatuvchi eng katta va hashamatli transatlantik sayohat kemalaridan biri.",
        "rasmi": "https://example.com/images/queen_mary2.jpg"
    }
]

@app.get("/kemalar", response_model=List[Dict])
def barcha_kemalarni_ol():
    return kemalar_bazasi

# Loyihani har qanday port va hostga moslashuvchan qilish qismi:
if __name__ == "__main__":
    # Agar server PORT o'zgaruvchisini bersa o'shani oladi, bo'lmasa standart 8000-portda ishlaydi
    port = int(os.environ.get("PORT", 8000))
    
    # host="0.0.0.0" qilinganda loyiha nafaqat localhostda, balki tarmoqdagi hamma uchun ochiq bo'ladi
    uvicorn.run("main:app", host="0.0.0.0", port=port, reload=True)