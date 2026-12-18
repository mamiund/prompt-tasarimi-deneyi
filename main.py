import csv
import os
import time
from dotenv import load_dotenv
from google import genai

load_dotenv()

MODEL_ADI = "gemini-3.6-flash"
BEKLEME_SURESI = 2  # Ücretsiz API limitine takılmamak için istekler arası bekleme (sn)

PROMPT_DOSYALARI = {
    "kisa_talimat": "prompts/prompt1_kisa.txt",
    "rol_kurallar": "prompts/prompt2_rol_kurallar.txt",
    "ornekli": "prompts/prompt3_ornekli.txt",
}


def verileri_yukle(csv_yolu: str) -> list[dict]:
    """CSV dosyasından etiketli müşteri şikayetlerini okur."""
    with open(csv_yolu, mode="r", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def prompt_yukle(dosya_yolu: str) -> str:
    """Belirtilen prompt şablonunu metin olarak okur."""
    with open(dosya_yolu, mode="r", encoding="utf-8") as f:
        return f.read().strip()


def deneyi_calistir(client: genai.Client, sikayetler: list[dict]) -> list[dict]:
    """3 promptu 15 şikayet üzerinde çalıştırıp sonuçları liste olarak döndürür."""
    sonuclar = []

    for prompt_adi, yol in PROMPT_DOSYALARI.items():
        sablon = prompt_yukle(yol)
        for satir in sikayetler:
            istek_metni = sablon.format(sikayet=satir["metin"])
            yanit = client.models.generate_content(
                model=MODEL_ADI,
                contents=istek_metni,
            )
            tahmin = (yanit.text or "").strip().lower()
            gercek = satir["gercek_etiket"].strip().lower()
            dogru_mu = tahmin == gercek

            sonuclar.append({
                "prompt_turu": prompt_adi,
                "sikayet_id": satir["id"],
                "gercek_etiket": gercek,
                "tahmin": tahmin,
                "dogru_mu": dogru_mu,
            })
            print(f"[{prompt_adi}] ID={satir['id']} | Gerçek: {gercek} | Tahmin: {tahmin} | Doğru: {dogru_mu}")
            time.sleep(BEKLEME_SURESI)

    return sonuclar


def sonuclari_kaydet(sonuclar: list[dict], cikti_yolu: str) -> None:
    """Tüm 3x15 tahmin sonuçlarını CSV dosyasına kaydeder."""
    os.makedirs(os.path.dirname(cikti_yolu), exist_ok=True)
    alanlar = ["prompt_turu", "sikayet_id", "gercek_etiket", "tahmin", "dogru_mu"]
    with open(cikti_yolu, mode="w", encoding="utf-8", newline="") as f:
        yazici = csv.DictWriter(f, fieldnames=alanlar)
        yazici.writeheader()
        yazici.writerows(sonuclar)


if __name__ == "__main__":
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise ValueError("GEMINI_API_KEY bulunamadı! .env dosyasını kontrol edin.")

    client = genai.Client(api_key=api_key)
    sikayetler = verileri_yukle("data/sikayetler.csv")
    sonuclar = deneyi_calistir(client, sikayetler)
    sonuclari_kaydet(sonuclar, "outputs/sonuclar.csv")
    print("\nDeney tamamlandı! Sonuçlar outputs/sonuclar.csv dosyasına kaydedildi.")