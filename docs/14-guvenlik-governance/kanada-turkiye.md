---
title: "Modül 14.7 — Kanada ve Türkiye"
description: "PIPEDA, Quebec Law 25 ve KVKK kavramlarını resmi kaynağa bakarak yan yana okutur."
tags: [pipeda, kvkk, kanada]
level: ileri
duration: 25 dk
---

# Modül 14.7 — Kanada ve Türkiye

!!! abstract "Bu bölümde"

- PIPEDA ilkelerini ve Québec düzenini kavram olarak okursunuz.
- Federal yapay zeka mevzuatının güncel durumunu resmi kayda bırakırsınız.
- KVKK başlıklarını madde numarası uydurmadan Kurul metnine bağlarsınız.

## Neden

Ürün, Kanada ve Türkiye kullanıcılarını aynı tabloda tutuyordu. Aydınlatma metni tek cümleydi. Québec'ten bir kişi gizlilik sorumlusunu ve etki notunu sordu. Türkiye'den bir kişi aydınlatma ve silme yolunu sordu. Destek, iki mektuba aynı paragrafı yapıştırdı. Paragraf hangi metnin hangi kuruluşa uygulandığını söylemiyordu. Tablo ortaktı. Sorular ayrıydı.

Bu sayfa hukuki tavsiye değildir. Hangi metnin bir kuruluşa uygulandığı resmi kaynaktan doğrulanır. Bu ders süre, eşik ve yürürlük tarihi yazmaz. Kanada federal yapay zeka mevzuatının bugünkü durumu da bu sayfada yazılmaz. Parlamento ve ilgili bakanlık kaydından doğrulayın. Tasarı adı ve sonucu resmi bültendedir.

## Kavram

PIPEDA, Kişisel Bilgilerin Korunması ve Elektronik Belgeler Yasası'dır. Adil bilgi ilkeleri etrafında okunur: hesap verebilirlik, amaç, rıza, toplama sınırı, kullanım ve saklama sınırı, doğruluk, güvence, açıklık, erişim ve itiraz. Eyalet düzenleri federal metnin yanında durur. Hangi metnin özel sektördeki bir faaliyete uygulandığı resmi kaynaktan okunur. Bu sayfa uygulama sınırı çizmez. İlke listesi okuma fihristidir. Madde düzeni resmi metindedir.

Quebec Law 25, Québec eyaletinde kişisel bilgi korumasını sıkılaştıran düzenlemedir. Kavram olarak gizlilik sorumlusu, etki değerlendirmesi ve gizlilik ihlalinin ele alınması bu sayfada durur. Eşik ve süre resmi metindedir. Québec bilgi komisyonu, eyalet tarafındaki okuma kapısıdır. Federal yapay zeka başlığı için adalet bakanlığı ve parlamento kaydı açılır. Bu sayfa o kaydın sonucunu özetlemez. Sonuç, okuma gününde kayıttan yazılır.

KVKK, Kişisel Verilerin Korunması Kanunu'dur. Kavram olarak kişisel veri, özel nitelikli kişisel veri, veri sorumlusu, veri işleyen, aydınlatma, işleme şartı, silme, yok etme ve anonim hale getirme Kurul metninde durur. Madde numarası kvkk.gov.tr üzerindeki güncel metinden okunur. Bu sayfa madde numarası üretmez. Aydınlatma cümlesi, amaç ve silme yolu modelin uyum dosyasına yazılır. Dosya, Kanada notu ile Türkiye notunu ayrı başlıklarda tutar.

Tek tablo, tek aydınlatma cümlesi doğurmaz. Her kullanıcı grubu için amaç, hukuki sebep sorusu ve silme yolu ayrı satırdadır. Satır, resmi metnin adresini taşır. Adres açılmadan yayın kararı imzalanmaz. İmza, metnin okunduğunu söyleyen kişinindir.

Bu sayfa hukuki tavsiye değildir. Yükümlülük, istisna, yürürlük aşaması ve sertifika durumu resmi metindedir. Bu ders tarih ve belge kodu yazmaz. Güncel metin için aşağıdaki resmi kaynağa bakın.

```mermaid
flowchart LR
  A["Kişisel veri"] --> B["Kanada kaydı"]
  B --> C["PIPEDA"]
  B --> D["Quebec Law 25"]
  A --> E["KVKK"]
  C --> F["Resmi metin"]
  D --> F
  E --> F
```

Nasıl okunur? Kişisel veri iki ülkenin kayıtlarına ayrılır. Her kutu ve federal yapay zeka durumu resmi metinde biter.

![Kişisel veri yaşam döngüsü](../assets/svg/s14-3-gdpr.svg)

*Şekil. Toplama, amaç, eğitim ve silme çizgisi Kanada ve Türkiye notlarında da aynı sırayla sorulur.*

## Uygulama

Yerel betik ülke koduna göre resmi metin sorularını döndürür. Kanada listesi federal kaydın okunup okunmadığını sorar, sonuç yazmaz. Türkiye listesi Kurul sitesini sorar. Kubernetes örneği iki notu ayrı anahtarlarda tutar. Bulut örneği tek aydınlatma metnini kapalı tutar.

=== "Yerel"

    ```python
    def sorular(ulke: str) -> list[str]:
        ortak = [
            "hangi veri kisisel",
            "amac kayitli mi",
            "silme talebi nereye gider",
            "resmi metnin guncel hali nerede",
        ]
        if ulke == "kanada":
            return ortak + ["federal yapay zeka kaydi resmi bultenden okundu mu"]
        if ulke == "turkiye":
            return ortak + ["kvkk metni kurul sitesinden okundu mu"]
        raise ValueError("ulke kanada veya turkiye")


    if __name__ == "__main__":
        kanada = sorular("kanada")
        turkiye = sorular("turkiye")
        assert any("federal" in satir for satir in kanada)
        assert any("kvkk" in satir for satir in turkiye)
        try:
            sorular("diger")
            raise SystemExit("bilinmeyen ulke gecmemeli")
        except ValueError:
            pass
        print(len(kanada))
    ```

=== "Kubernetes"

    ```yaml
    apiVersion: v1
    kind: ConfigMap
    metadata:
      name: skor-mevzuat-notu
      namespace: ml-skor
    data:
      kanada: "PIPEDA ve Quebec Law 25 resmi metinleri ayri okunur"
      turkiye: "KVKK metni kvkk.gov.tr uzerinden okunur"
      federal_ai: "parlamento kaydindan dogrulanir"
    ```

=== "Bulut"

    ```yaml
    shared_table: true
    single_notice: false
    canada_note: resmi-metin
    turkiye_note: resmi-metin
    federal_ai_status_in_repo: false
    ```


!!! warning "Sık yapılan hata"

- İki ülke kullanıcısına tek aydınlatma paragrafı yapıştırmak. Sorular ayrı metinlere gider.
- Federal yapay zeka başlığının sonucunu bellekten yazmak. Sonuç, parlamento kaydından okunur.

!!! tip "Bulutta yapmak"

Yönetilen gizlilik masası talep kuyruğunu ülke etiketine göre bölebilir. Etiket, hangi resmi metnin açılacağını seçer. Metnin süresi ve eşiği bu sayfada yoktur. Kuyruk kaydı, açılan adresin ve okuyan kişinin adını tutar. Adresler PIPEDA sayfası, Québec komisyonu ve KVKK sitesidir.

## Kontrol

- [ ] PIPEDA ilkelerini fihrist olarak yazdım, madde numarası uydurmadım.
- [ ] Federal yapay zeka durumunu resmi kayda bıraktım.
- [ ] KVKK başlıklarını Kurul sitesine bağladım ve hukuki tavsiye notunu gördüm.

## Daha fazlası

- [PIPEDA metni](https://www.priv.gc.ca/en/privacy-topics/privacy-laws-in-canada/the-personal-information-protection-and-electronic-documents-act-pipeda/)
- [KVKK](https://www.kvkk.gov.tr/)
- [Québec bilgi komisyonu](https://www.cai.gouv.qc.ca/english)
- [Veri gizliliği](gizlilik.md)
- [EU AI Act](eu-ai-act.md)
