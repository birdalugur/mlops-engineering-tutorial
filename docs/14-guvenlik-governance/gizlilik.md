---
title: "Modül 14.5 — Veri gizliliği"
description: "Amaç sınırlaması, silme hakkı, kişisel veri, diferansiyel gizlilik ve birleşik öğrenmeyi kavram düzeyinde ele alır."
tags: [gizlilik, gdpr, pii]
level: ileri
duration: 25 dk
---

# Modül 14.5 — Veri gizliliği

!!! abstract "Bu bölümde"

- Amaç kaydını uygulama satırından eğitim anlık görüntüsüne kadar taşırsınız.
- Silme talebinin hangi kopyalara gideceğini yazarsınız.
- Diferansiyel gizlilik ile birleşik öğrenmeyi kavram olarak ayırırsınız.

## Neden

Bir kişi silme talebi gönderdi. Uygulama veritabanındaki satır aynı gün kalktı. Geçen çeyreğin eğitim anlık görüntüsü kişiyi hâlâ tutuyordu. Sonraki yeniden eğitim o görüntüyü kullandı. Kişi, skorun dünyasında kaldı. Destek ekibi veritabanı ekranını gösterip talebi kapattı. Eğitim kovası, özellik deposu ve yedek ayrı listedeydi. Talep yalnızca bir listeyi dolaşmıştı.

GDPR, Genel Veri Koruma Tüzüğü'dür. Amaç sınırlaması, verinin belirli bir amaç için toplanmasını ve o amaçla bağdaşmayan yeni bir işte kullanılmamasını söyler. Silme hakkı, kişinin silme talebinin şartlarını tüzükte arar. Bu sayfa hukuki tavsiye değildir. İstisna, süre ve madde numarası EUR-Lex metnindedir. Bu ders tarih yazmaz.

## Kavram

PII, kişiyi belirleyen veya belirlenebilir kılan veridir. Ad, iletişim, ulusal kimlik numarası ve bir araya gelince kişiyi işaret eden özellikler bu kümeye girer. Eğitim satırı da kişisel veri olabilir. Amaç, toplama anında yazılır. Eğitim, skor ve hata analizi ayrı amaçlarsa her biri kayda geçer. Yeni amaç, eski kaydın yanına eklenmeden anlık görüntüye girmez. Amaç cümlesi model kartındaki veri alanıyla aynı dosyada durur.

Silme talebi bir kuyruk işidir. Kuyrukta uygulama satırı, özellik deposu, eğitim görüntüsü, yedek ve türetilmiş dosya vardır. Her kopyanın sahibi ve bitiş kaydı yazılır. Bitiş kaydı, kişinin kendisini yeniden gösteren bir döküm taşımaz. Tüzükteki istisnalar resmi metindedir. Operasyon, istisnayı kendi cümlesiyle üretmez. Talep numarası denetim izine düşer. İz, silinen içeriği tekrar yazmaz.

Diferansiyel gizlilik, bir kaydın eklenmesi veya çıkarılmasının yayımlanan sonucun dağılımını ilan edilen bir sınır içinde değiştirmesidir. Sınıra epsilon denir. Etki, tek bir kişinin varlığının yayımlanan toplamdan okunmasının zorlaşmasıdır. Betik, ilan edilen bütçenin pozitif ve sonlu olduğunu kaydeder. Mekanizma, incelenmiş bir kütüphane ve yazılı analizle seçilir. Birleşik öğrenme, federated learning adıyla da anılır. Güncelleme verinin durduğu yerde hesaplanır, merkez güncellemeleri birleştirir. Ham kayıt merkezde toplanmaz. Güncellemenin kendisi de gizlilik analizi ister.

Süzgeç, e-posta ve uzun rakam dizisini gösterimden kaldırır. Süzgecin yanında amaç kaydı ve silme kuyruğu durur. Kimlik numarası, ad ve serbest metin için asıl denetim veri sözleşmesidir. Sözleşme, uyum dosyasının gizlilik satırıdır.

Bu sayfa hukuki tavsiye değildir. Yükümlülük, istisna, yürürlük aşaması ve sertifika durumu resmi metindedir. Bu ders tarih ve belge kodu yazmaz. Güncel metin için aşağıdaki resmi kaynağa bakın.

```mermaid
stateDiagram-v2
  [*] --> Toplandi
  Toplandi --> AmacYazildi: amaç kaydı
  AmacYazildi --> Kullaniliyor: eğitim veya skor
  Kullaniliyor --> SilmeTalebi: kişi talebi
  SilmeTalebi --> Kanitlandi: silme kaydı
  Kanitlandi --> [*]
```

Nasıl okunur? Durum, toplamadan amaç kaydına, kullanıma ve silme talebine yürür. Kanıt, talebin hangi kopyalarda bittiğini yazan kayıttır.

![Kişisel veri yaşam döngüsü](../assets/svg/s14-3-gdpr.svg)

*Şekil. Toplama, azaltma, eğitim, silme ve kanıt aynı çizgide durur. Eğitim görüntüsü de silme talebinin konusudur.*

## Uygulama

Yerel betik e-posta ile on bir ve daha uzun rakam dizisini gizler ve epsilon bütçesini pozitif sonlu değer olarak kaydeder. Kubernetes örneği eğitim işinin sırrını kasaya bağlar, ham veriyi ortam değişkenine yazmaz. Bulut örneği amaç ve silme kuyruğunun sahiplerini etiketler. Betik bir gizlilik mekanizması kurmaz, bütçenin kayda uygunluğunu denetler.

=== "Yerel"

    ```python
    import math
    import re

    EPOSTA = re.compile(r"[A-Za-z0-9._%+\-]+@[A-Za-z0-9.\-]+\.[A-Za-z]{2,}")
    RAKAM = re.compile(r"\d{11,}")


    def gizle(metin: str) -> str:
        metin = EPOSTA.sub("[eposta]", metin)
        return RAKAM.sub("[numara]", metin)


    def butce_kaydi(epsilon: float) -> dict:
        if not math.isfinite(epsilon) or epsilon <= 0:
            raise ValueError("epsilon pozitif ve sonlu olmali")
        return {"epsilon": epsilon, "analiz": "yazili analiz zorunlu"}


    if __name__ == "__main__":
        cikti = gizle("ali@ornek.com 12345678901")
        assert "[eposta]" in cikti and "[numara]" in cikti
        assert butce_kaydi(1.0)["analiz"]
        try:
            butce_kaydi(0)
            raise SystemExit("sifir butce gecmemeli")
        except ValueError:
            pass
        print(cikti)
    ```

=== "Kubernetes"

    ```yaml
    apiVersion: v1
    kind: Pod
    metadata:
      name: egitim
      namespace: ml-skor
    spec:
      automountServiceAccountToken: false
      containers:
        - name: egitim
          image: registry.example.com/egitim:denetim
          env:
            - name: AMAC
              value: skor-egitimi
          volumeMounts:
            - name: sirr
              mountPath: /sirr
              readOnly: true
      volumes:
        - name: sirr
          secret:
            secretName: skor-db
    ```

=== "Bulut"

    ```yaml
    purpose: skor-egitimi
    erasure_queue: gizlilik-kuyrugu
    snapshot_owner: veri
    feature_store_owner: veri
    backup_owner: platform
    raw_export: false
    ```


!!! warning "Sık yapılan hata"

- Uygulama satırını silip eğitim görüntüsünü talebin dışında bırakmak. Kişi, sonraki eğitimde kalır.
- Epsilon yazıp yazılı analiz ve kütüphane kaydını boş bırakmak. Bütçenin yanında yazılı analiz durur.

!!! tip "Bulutta yapmak"

Yönetilen nesne deposunda yaşam döngüsü kuralı, yedek süresini amaç kaydıyla aynı cümlede tutar. Süre rakamını bu sayfa yazmaz. Kuralın adı ve sahibi uyum dosyasındadır. Silme kuyruğu bulut işlevi olabilir. Kuyruğun hangi kovaları dolaştığı yine sizin listenizdir. Ham dışa aktarma kapalı kalır.

## Kontrol

- [ ] Amaç cümlesini toplama, eğitim ve skor için yazdım.
- [ ] Silme kuyruğunda görüntü, özellik ve yedeği saydım.
- [ ] Bu sayfanın hukuki tavsiye olmadığını ve resmi metne bakılacağını not ettim.

## Daha fazlası

- [GDPR metni](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32016R0679)
- [Avrupa Veri Koruma Kurulu](https://www.edpb.europa.eu/)
- [Sorumlu AI](sorumlu-ai.md)
- [Kanada ve Türkiye](kanada-turkiye.md)
