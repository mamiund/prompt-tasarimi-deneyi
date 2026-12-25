# Proje Akış Şeması

```mermaid
flowchart TD
    A[Başla] --> B[.env dosyasından GEMINI_API_KEY oku]
    B --> C[data/sikayetler.csv verisini yükle]
    C --> D[prompts/ altındaki 3 prompt şablonunu seç]
    D --> E{Her prompt x Her şikayet\n3 x 15 = 45 istek}
    E --> F[Gemini Flash API'ye istek gönder]
    F --> G{503 veya hata var mı?}
    G -- Evet --> H[Bekle ve tekrar dene\nmax 5 deneme]
    H --> F
    G -- Hayır --> I[Tahmin etiketini al ve gerçek etiketle karşılaştır]
    I --> J{Kalan istek var mı?}
    J -- Evet --> E
    J -- Hayır --> K[Sonuçları outputs/sonuclar.csv dosyasına kaydet]
    K --> L[Doğruluk oranlarını karşılaştır ve raporla]
    L --> M[Bitir]
```
