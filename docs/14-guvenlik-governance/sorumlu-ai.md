---
title: "Modül 14.10 — Sorumlu AI"
description: "Model kartı ve veri koruma etki değerlendirmesini yayın kararının önündeki dosya olarak kurar."
tags: [model-karti, dpia, gozetim]
level: ileri
duration: 25 dk
---

# Modül 14.10 — Sorumlu AI

!!! abstract "Bu bölümde"

- Model kartının amaç, veri, sınır, sahip ve gözetim alanlarını dolu tutarsınız.
- Etki notunu amaç, zorunluluk, risk ve önlem olarak yazarsınız.
- Boş kartla yayın toplantısının kapanmayacağını görürsünüz.

## Neden

Cuma yayın toplantısında model kartı bir başlıktı. Sınır boştu, sahip boştu, gözetmen boştu. Nöbetçi, gece kararı kimin durduracağını sordu. Kimse el kaldırmadı. Kartın altında bir doğruluk sayısı duruyordu. Sayı, sınırları ve durduran kişiyi söylemiyordu. Toplantı, alanlar boş olduğu için ertelendi.

Model kartı, model card adıyla da anılır. Kart, amacı, veriyi, metriği, sınırı, sahibi ve gözetimi aynı sayfada tutar. DPIA, veri koruma etki değerlendirmesidir. GDPR kavramında belirli işler için etki notu konuşulur. Bu sayfa hukuki tavsiye değildir. Hangi işin etki değerlendirmesi gerektirdiği resmi metindedir. Bu ders eşik ve tarih yazmaz.

## Kavram

Kartın altı alanı boş geçilemez. Amaç, modelin hangi karara hizmet ettiğini söyler. Veri, hangi kümenin ve hangi amacın kullanıldığını söyler. Metrik, seçilen ölçünün adını ve eşiğini söyler. Sınır, modelin hangi koşulda güvenilmeyeceğini söyler. Sahip, kartı güncel tutan kişidir. Gözetim, kararı durduran kişidir. Altı alan dolunca betik kartı kabul eder. Bir alan boşsa yayın notu açılmaz.

Etki notu dört soru sorar. Amaç nedir. İş neden bu veriyi ister. Kişiler için risk nedir. Önlem nedir. Önlem, silme kuyruğu, erişim daraltması, insan gözetimi veya çıktının sadeleştirilmesi olabilir. Not, yayın dosyasının doldurulmuş alanıdır. Resmi zorunluluk EUR-Lex metninden okunur. Okuyan kişi, açtığı metnin kimliğini notun kenarına yazar.

Kart ve etki notu uyum dosyasında yan yana durur. Dosyada ayrıca risk çalışma kağıdı, imza kaydı ve denetim alanı vardır. Yayın toplantısı bu dosyayı açmadan model etiketini ilerletmez. Dosyanın sahibi model sahibidir. Platform sahibi imza satırını doldurur. Risk sahibi çerçeve satırını doldurur. Üç imza aynı sayfadadır. Sayfa, laboratuvarın ürettiği çalışma kağıdıyla kapanır.

Kart, altı alan dolunca hazırdır. Toplantı tutanağı hangi alanın dolduğunu yazar. Tutanak, doğruluk sayısının yanında sınırı ve gözetmenin adını tekrar eder.

Bu sayfa hukuki tavsiye değildir. Yükümlülük, istisna, yürürlük aşaması ve sertifika durumu resmi metindedir. Bu ders tarih ve belge kodu yazmaz. Güncel metin için aşağıdaki resmi kaynağa bakın.

```mermaid
flowchart LR
  A["Amaç"] --> B["Model kartı"]
  B --> C["Etki notu"]
  C --> D["Önlem"]
  D --> E["İnsan gözetimi"]
  E --> F["Yayın kararı"]
```

Nasıl okunur? Amaç önce karta, kart etki notuna ve önleme gider. Yayın kararı, gözetmenin adı yazıldıktan sonra gelir.

![Kişisel veri yaşam döngüsü](../assets/svg/s14-3-gdpr.svg)

*Şekil. Etki notu, toplama ve silme çizgisini yayın dosyasına bağlar.*

## Uygulama

Yerel betik altı kart alanını ve dört etki sorusunu boş bırakınca durur. Kubernetes örneği kartı ConfigMap olarak tutar. Bulut örneği üç sahibin adını etiketler. Betik hukuki sonuç alanı taşımaz.

=== "Yerel"

    ```python
    ALAN = ("amac", "veri", "metrik", "sinir", "sahip", "gozetim")


    def model_karti(kart: dict) -> dict:
        temiz = {}
        for alan in ALAN:
            deger = str(kart.get(alan, "")).strip()
            if not deger:
                raise ValueError("eksik alan: " + alan)
            temiz[alan] = deger
        return temiz


    def etki_notu(amac: str, zorunluluk: str, risk: str, onlem: str) -> dict:
        paket = {
            "amac": amac.strip(),
            "zorunluluk": zorunluluk.strip(),
            "risk": risk.strip(),
            "onlem": onlem.strip(),
        }
        bos = [ad for ad, deger in paket.items() if not deger]
        if bos:
            raise ValueError("bos alan: " + ",".join(bos))
        return paket


    if __name__ == "__main__":
        kart = model_karti({
            "amac": "kredi on eleme",
            "veri": "basvuru ozeti",
            "metrik": "secilen olcu",
            "sinir": "sinir skor gozetmene gider",
            "sahip": "model",
            "gozetim": "risk",
        })
        assert kart["gozetim"] == "risk"
        notu = etki_notu("kredi on eleme", "karar icin gerekli", "kisi etkilenir", "insan bakisi")
        assert notu["onlem"] == "insan bakisi"
        try:
            model_karti({"amac": "kredi"})
            raise SystemExit("eksik kart gecmemeli")
        except ValueError:
            pass
        print(kart["sahip"])
    ```

=== "Kubernetes"

    ```yaml
    apiVersion: v1
    kind: ConfigMap
    metadata:
      name: skor-model-karti
      namespace: ml-skor
    data:
      amac: kredi-on-eleme
      veri: basvuru-ozeti
      metrik: secilen-olcu
      sinir: sinir-skor-gozetmene
      sahip: model
      gozetim: risk
    ```

=== "Bulut"

    ```yaml
    model_owner: model
    risk_owner: risk
    platform_owner: platform
    impact_note: required
    legal_conclusion_in_repo: false
    ```


!!! warning "Sık yapılan hata"

- Doğruluk sayısını kart diye sunup sınır ve gözetmeni boş bırakmak. Altı alan birlikte durur.
- Etki notunu tüzüğün tamamlanmış değerlendirmesi diye arşivlemek. Not, resmi metin okunarak doldurulur.

!!! tip "Bulutta yapmak"

Yönetilen belge ambarı kartı ve etki notunu aynı klasörde sürümler. Sürüm tarihi ambarın kaydıdır. Siz altı alanın ve dört sorunun dolu olduğunu yayın kontrolüne bağlayın. GDPR madde düzeni için EUR-Lex metnini açın. Eşik ve tarih bu sayfadan kopyalanmaz.

## Kontrol

- [ ] Altı kart alanından biri boşken betiğin durduğunu gördüm.
- [ ] Etki notunda amaç, zorunluluk, risk ve önlemi yazdım.
- [ ] Bu sayfanın hukuki tavsiye olmadığını not ettim.

## Daha fazlası

- [Model kartı belgesi](https://huggingface.co/docs/hub/model-cards)
- [GDPR metni](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32016R0679)
- [Denetim izi](denetim.md)
- [Kontrol listesi](kontrol-listesi.md)
