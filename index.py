import os
import uvicorn
from fastapi import FastAPI
from typing import List, Dict
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="Kemalar Ma'lumotlar Bazasi API")

# CORS xavfsizlik sozlamalari (Frontend ulanishi uchun ruxsat berish)
origins = ["*"]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 10 ta kema haqidagi to'liq ma'lumotlar bazasi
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
        "tarixi": "Ikkinchi jahon urushida Germaniya HDK tomonidan ishlatilgan ulkan harbiy kema. 1941-yilda shimoliy Atlantikada cho'ktirilgan.",
        "rasmi": "https://example.com/images/bismarck.jpg"
    },
    {
        "id": 3,
        "nomi": "USS Enterprise (CVN-65)",
        "modeli": "Atom aviatsiyasi tashuvchisi",
        "tarixi": "Dunyodagi birinchi atom energiyasi bilan ishlaydigan aviatsiya tashuvchi kema. 50 yildan ortiq xizmat qilib, 2017-yilda safdan chiqqan.",
        "rasmi": "https://example.com/images/enterprise.jpg"
    },
    {
        "id": 4,
        "nomi": "Santa Maria",
        "modeli": "Karakka (Yelkanli kema)",
        "tarixi": "1492-yilda Xristofor Kolumb Amerika qit'asini kashf etgan tarixiy ekspeditsiyada foydalangan eng katta flagman kemasi.",
        "rasmi": "https://example.com/images/santamaria.jpg"
    },
    {
        "id": 5,
        "nomi": "HMS Victory",
        "modeli": "104-to'pli chiziqli kema (Lineyniy)",
        "tarixi": "Lord Nelson qo'mondonligi ostida 1805-yilgi mashhur Trafalgar jangida Fransiya va Ispaniya flotiga qarshi qatnashgan Qirollik kemasi.",
        "rasmi": "https://example.com/images/hms_victory.jpg"
    },
    {
        "id": 6,
        "nomi": "Yamato",
        "modeli": "Yamato-class linkor",
        "tarixi": "Insoniyat tarixidagi eng og'ir va eng yirik kalibrli qurollarga ega bo'lgan harbiy kema. Ikkinchi jahon urushida Yaponiya tomonidan ishlatilgan.",
        "rasmi": "https://example.com/images/yamato.jpg"
    },
    {
        "id": 7,
        "nomi": "Mayflower",
        "modeli": "Savdo kemasi (Galleon turi)",
        "tarixi": "1620-yilda ingliz sayohatchilarini (Pilgrimlar) Angliyadan Shimoliy Amerikaga olib borib, u yerda ilk koloniyaga asos solishgan.",
        "rasmi": "https://example.com/images/mayflower.jpg"
    },
    {
        "id": 8,
        "nomi": "USS Missouri (BB-63)",
        "modeli": "Iowa-class linkor",
        "tarixi": "1945-yil 2-sentabrda aynan shu kemaning bortida Ikkinchi jahon urushini rasman yakunlagan Yaponiyaning taslim bo'lish hujjati imzolangan.",
        "rasmi": "https://example.com/images/missouri.jpg"
    },
    {
        "id": 9,
        "nomi": "HMS Beagle",
        "modeli": "Cherokee-class brik-galleon",
        "tarixi": "Charlz Darvin o'zining dunyo bo'ylab 5 yillik ilmiy sayohatini o'tkazgan hamda evolyutsiya va tabiiy tanlanish nazariyasiga asos solgan kema.",
        "rasmi": "https://example.com/images/beagle.jpg"
    },
    {
        "id": 10,
        "nomi": "Queen Mary 2",
        "modeli": "Transatlantik yo'lovchi layneri",
        "tarixi": "Hozirgi kunda ham faol ishlayotgan, xizmat ko'rsatuvchi dunyodagi eng yirik, tezyurar va hashamatli transatlantik sayohat kemasi.",
        "rasmi": "https://example.com/images/queen_mary2.jpg"
    }
]

# Barcha kemalarni qaytaruvchi GET metod
@app.get("/kemalar", response_model=List[Dict])
def barcha_kemalarni_ol():
    return kemalar_bazasi

# ID bo'yicha bitta kemani oladigan GET metod
@app.get("/kemalar/{kema_id}")
def bitta_kemani_ol(kema_id: int):
    for kema in kemalar_bazasi:
        if kema["id"] == kema_id:
            return kema
    return {"xatolik": "Kema topilmadi"}

# Render va ixtiyoriy portlar uchun ishga tushirish qismi
if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8000))
    uvicorn.run("main:app", host="0.0.0.0", port=port, reload=True)