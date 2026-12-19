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
```

## Kurulum ve Çalıştırma
```bash
pip install -r requirements.txt
```
Proje ana dizininde `.env` dosyası oluşturup Gemini API anahtarınızı ekleyin:
```text
GEMINI_API_KEY=api_anahtariniz
```
Ardından kodu çalıştırın:
```bash
python main.py
```
> **Not:** Güvenlik nedeniyle `.env` dosyası ve API anahtarı GitHub reposuna eklenmemiştir.

## Kullanılan Prompt Teknikleri
1. **Kısa Talimat (`prompt1_kisa.txt`):** Yalnızca kategorileri ve tek kelime çıktı şartını belirten temel prompt.
2. **Rol + Kurallar (`prompt2_rol_kurallar.txt`):** Modele e-ticaret müşteri hizmetleri asistanı rolü verip küçük harf, noktalama yasağı gibi kurallar tanımlayan prompt.
3. **Örnekli / Few-Shot (`prompt3_ornekli.txt`):** Her kategoriden birer örnek girdi-çıktı göstererek sınıflandırma yaptıran prompt.

## Deney Sonuçları (`gemini-3.6-flash`)
| Prompt Tekniği | Toplam Şikayet | Doğru Tahmin | Doğruluk Oranı |
| :--- | :---: | :---: | :---: |
| Kısa Talimat | 15 | 15 | %100 |
| Rol + Kurallar | 15 | 15 | %100 |
| Örnekli (Few-Shot) | 15 | 15 | %100 |

### Kısa Değerlendirme
* Seçilen 15 müşteri şikayeti her üç kategoride (`kargo`, `ödeme`, `ürün kalitesi`) net ayırt edici ifadeler içerdiği için `gemini-3.6-flash` modeli üç prompt tekniğinde de yüksek sınıflandırma başarısı göstermiştir.
* Rol ve kural tanımlama ile örnekli (few-shot) yapı, modelin ekstra açıklama veya büyük/küçük harf hatası yapmadan doğrudan etiket üretmesini standartlaştırmak açısından daha güvenilir bir şablon sunar.
