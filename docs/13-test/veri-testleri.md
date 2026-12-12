---
title: "Modül 13.2 — Veri ve özellik testleri"
description: "Şema, değer aralığı, tazelik ve boru hattı entegrasyonunu veri kapısında doğrularsınız."
tags: [veri, sema, ozellik]
level: ileri
duration: 25 dk
---

# Modül 13.2 — Veri ve özellik testleri

!!! abstract "Bu bölümde"

- Şema, aralık ve tazelik testinin neyi durdurduğunu görürsünüz.
- Özellik deposundaki kaydı eğitim satırıyla karşılaştırırsınız.
- Testi boru hattının eğitimden önceki adımına bağlarsınız.

## Neden

Yeni bir kampanya, kanal alanına sözleşme dışı bir değer yazar. Not defteri o satırı sessizce yutar ve modeli eğitir. Sunum kodu aynı değeri tanımaz, isteği orta banda düşürür. Hata bir hafta sonra kuyruk raporunda görünür. Şema testi, kanal kümesini sözleşmeyle kıyaslasaydı eğitim işi ilk satırda dururdu. Veri testi, model skorundan önce gelen kapıdır.

Feature Store (özellik deposu, eğitim ve sunumun aynı özellik değerini okuduğu ortak katman) bu kapının ikinci yarısıdır. Eğitim tablosu depodan kopyalanırken bir alan gecikir veya boş kalır. Model o boşluğu eğitimdeki dağılımla görmemiştir. Aralık ve tazelik testleri, hattın ürettiği tabloyu eğitime vermeden önce okur. Sürekli entegrasyon (CI, bu testleri her tablo üretiminde otomatik koşan kapı) işi kırmızı bırakır.

## Kavram

Şema, zorunlu alanları, türleri ve kapalı kümeleri yazar. Destek talebinde kanal, dil ve öncelik kapalı kümedir. Serbest metin uzunluğu bir alt ve üst sınır taşır. Çözüm saati negatif olamaz ve ekibin yazdığı üst sınırı aşamaz. Bilinmeyen bir anahtar ya reddedilir ya da sözleşmede açıkça yok sayılır. Sessiz yok sayma, şemanın dışına çıkar. JSON Schema ve tablo sözleşmesi kütüphaneleri aynı iddiayı iki biçimde yazar. İddia tektir.

Aralık testi sayısal alanın beklenen aralıkta kaldığını, boş oranının sözleşmeyi aşmadığını ve kategori oranlarının uçmadığını ölçer. Tazelik testi, satırın üretim zamanı ile eğitimin başladığı an arasındaki süreyi ekibin yazdığı saate karşı kıyaslar. Bayat tablo, dünün kampanyasını bugünün modeli sanır. Test, zaman damgası boşsa da başarısız olur. Çünkü bilinmeyen zaman, taze zaman sayılmaz.

Hat entegrasyonu, bu testleri dizüstü dışına taşır. Eğitim tablosunu üreten iş, uyum adımından sonra ve model uydurmadan önce testi çağırır. Test kırmızıysa uydurma başlamaz. Özellik deposundan çekilen bir örneklem, aynı anahtar ve aynı zaman için eğitim satırıyla kıyaslanır. Ayrışma, eğitim-sunum kaymasının erken halidir. Test, gelecekteki etiketi özelliğin içine almaz. Tahmin anından sonraki bilgi satırda varsa iş durur.

Sözleşmenin sahibi veri üreten ekiptir. Model sahibi eşiği tek başına değiştirmez. Yeni kanal gerçekten gerekiyorsa önce sözleşme güncellenir, sonra üretici o değeri yazar, en son test yeşile döner. Sıra tersine dönerse test, meşru değeri de kırar ve ekip testi susturur. Susturulan test bir sonraki sessiz bozulmayı da kaçırır.

Örneklem küçük tutulur. Tüm tarihi her işte baştan taramak, kapıyı yavaşlatır ve ekip testi atlar. Sabit bir tohumla seçilen anahtarlar, bir de son saatin tamamı, çoğu sözleşmeyi yakalar. Ağır tarama gece raporuna kalabilir. Kapı ise dakika mertebesinde biter.

```mermaid
sequenceDiagram
  participant Kaynak as Kaynak
  participant Sema as Şema
  participant Aralik as Aralık
  participant Taze as Tazelik
  participant Hat as Boru hattı
  Kaynak->>Sema: satır gelir
  Sema->>Aralik: alanlar uygun
  Aralik->>Taze: değerler aralıkta
  Taze->>Hat: taze ise yaz
```

Nasıl okunur? Satır soldan sağa üç kapıdan geçer. Herhangi bir kapı durursa boru hattı eğitim adımına ilerlemez.

![Veri dilimlerinin kalite tablosu](../assets/svg/s13-1-heatmap.svg)

*Şekil. Sentetik tablo, hangi dilimin sözleşmeyi zorladığını satır satır okutur.*

## Uygulama

Yerel fonksiyon kanal kümesini, çözüm saati aralığını ve tazeliği denetler. Saat sınırı ekibin sözleşmesinden okunur. Kubernetes işi testi tablo üretiminin peşine koyar. Bulut kaydı aynı üç kapıyı listeler.

=== "Yerel"

    ```python
    from datetime import datetime, timezone

    KANALLAR = {"email", "telefon", "sohbet"}


    def sema_hatalari(satir: dict) -> list[str]:
        hatalar = []
        if satir.get("channel") not in KANALLAR:
            hatalar.append("kanal")
        saat = satir.get("resolution_hours")
        if not isinstance(saat, (int, float)) or not 0 <= float(saat) <= 240:
            hatalar.append("sure")
        if not isinstance(satir.get("created_at"), datetime):
            hatalar.append("zaman")
        return hatalar


    def taze_mi(uretim: datetime, simdi: datetime, saat_limit: int = 24) -> bool:
        return (simdi - uretim).total_seconds() <= saat_limit * 3600


    if __name__ == "__main__":
        simdi = datetime.now(timezone.utc)
        iyi = {"channel": "email", "resolution_hours": 6, "created_at": simdi}
        kotu = {"channel": "fax", "resolution_hours": 6, "created_at": simdi}
        assert sema_hatalari(iyi) == []
        assert "kanal" in sema_hatalari(kotu)
    ```

=== "Kubernetes"

    ```yaml
    apiVersion: batch/v1
    kind: Job
    metadata:
      name: veri-sozlesmesi
      namespace: ml-test
    spec:
      backoffLimit: 0
      template:
        spec:
          restartPolicy: Never
          containers:
            - name: sozlesme
              image: skor-test:yerel
              command: ["python", "-m", "pytest", "-q", "labs/04-veri/tests"]
    ```

=== "Bulut"

    ```yaml
    veri_kapisi:
      adim: egitimden_once
      kontroller: [sema, aralik, tazelik, depo_kaydi]
      bos_zaman: basarisiz
      bilinen_kanal: [email, telefon, sohbet]
    ```


!!! warning "Sık yapılan hata"

- Şemayı not defterinde tutup hat işine koymamak. Sözleşme, eğitim adımından önce çalışmadıkça kampanya değerini kaçırır.
- Boş zaman damgasını taze kabul etmek. Bilinmeyen zaman, taze veri sayılmaz ve iş durmalıdır.

!!! tip "Bulutta yapmak"

Yönetilen hat hizmetinde aynı pytest komutunu tablo işinin ardına ekleyin. Özellik deposunun örneklem karşılaştırmasını bu adımda bırakın. Eşik dosyasını konsolda saklayıp depodan koparmayın. Başarısız adımın günlüğü, hangi alanın hangi kuralı kırdığını satır olarak yazsın.

## Kontrol

- [ ] Kanal, süre ve zaman damgası için başarısız bir örnek yazdım.
- [ ] Testin eğitim uydurmasından önce çalıştığını iş tanımında gösterdim.
- [ ] Özellik deposundan bir anahtarın eğitim satırıyla kıyasını ekledim.

## Daha fazlası

- [JSON Schema](https://json-schema.org/understanding-json-schema/)
- [Pandera belgesi](https://pandera.readthedocs.io/en/stable/)
- [pytest parametrize](https://docs.pytest.org/en/stable/how-to/parametrize.html)
- [Model testleri](model-testleri.md)
