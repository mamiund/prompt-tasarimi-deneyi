# Prompt Tasarımı Deneyi (BGP 215 - Konu 22)

Bu projede 15 müşteri şikayeti metninin 3 farklı prompt tekniği (**kısa talimat**, **rol + kurallar**, **örnekli / few-shot**) ile Gemini API kullanılarak `kargo`, `ödeme` ve `ürün kalitesi` kategorilerine ayrılması ve doğruluk oranlarının karşılaştırılması amaçlanmaktadır.

## Proje Yapısı
```text
prompt-tasarimi-deneyi/
├── data/
│   └── sikayetler.csv            # 15 etiketli müşteri şikayeti
├── prompts/
│   ├── prompt1_kisa.txt          # Kısa talimat promptu
│   ├── prompt2_rol_kurallar.txt  # Rol ve kurallar içeren prompt
│   └── prompt3_ornekli.txt       # Örnekli (few-shot) prompt
├── outputs/
│   └── sonuclar.csv              # 3x15 = 45 tahmin sonucu
├── docs/
│   └── proje_raporu.pdf          # Deney ve sonuç raporu
├── main.py                       # Gemini API sınıflandırma betiği
├── requirements.txt              # Gerekli Python kütüphaneleri
└── .gitignore                    # .env ve gizli dosyaları dışarıda bırakır
