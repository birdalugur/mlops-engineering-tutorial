---
title: "Modül 06.2 — MLflow Tracking"
description: "MLflow çalıştırmasını, deneyini ve uzak sunucunun iki deposunu yerel yığında kurar."
tags: [mlflow, tracking, minio]
level: orta
duration: "35 dk"
---

# Modül 06.2 — MLflow Tracking

!!! abstract "Bu bölümde"

    - Yerel mlruns klasörünün neden ekip kaydı olmadığını görürsünüz.
    - İstemci, sunucu, ilişkisel depo ve nesne deposunun görevini ayırırsınız.
    - Parametre, metrik, etiket ve artefaktı tek çalıştırmada yazarsınız.

## Neden

Geliştirici `mlflow ui` ile kendi klasörünü açar ve ekran görüntüsü paylaşır. Arkadaşının makinesinde o çalıştırma yoktur. Model dosyası da klasörün içindedir, makine kapanınca gider. Tracking sözü, tek kullanıcılı bir dosya sistemine indirgenmiştir.

Uzak sunucu bu sözü tamir eder. İstemci HTTP üzerinden konuşur. Sunucu metadatasını ilişkisel depoya, artefaktı nesne deposuna yazar. Aralık 2026 çizgisinde sunucu MLflow 3.18.1 olabilir. Ayrıntı [sürüm tablosundadır](../ek/surum-tablosu.md). Laboratuvar, bu dörtlüyü Compose ile kaldırır.

## Kavram

Deney, bir isim ve bir kimliktir. Çalıştırma, deneyin altında açılır ve kendi kimliğini alır. Parametre bir kez yazılır. Metrik, adım numarasıyla birden fazla yazılabilir. Etiket, commit veya sahip gibi serbest bir anahtardır. Artefakt, adlandırılmış bir dosyadır. Beşi de aynı çalıştırma kimliğine bağlıdır.

Otomatik kayıt, bilinen bir eğitim çağrısının parametre ve metriğini kendiliğinden yazabilir. Otomatik kayıt, veri sürümünü ve özellik sürümünü bilmez. Onlar elle, zorunlu parametre olarak yazılır. Otomatik kayıt açık diye bağın tamamlandığı sanılmaz.

Sunucunun iki deposu birbirinin yedeği değildir. İlişkisel depo, 'F1 değeri 0,8 üstü olan çalıştırmalar' sorgusunu cevaplar. Nesne deposu, model gövdesini tutar. Biri silinirse diğeri yarım bir kayıt bırakır. Yedek ve yaşam süresi ikisi için de yazılır.

İstemci adresi yapılandırmadır. Kodun içine `http://localhost` gömülmez. Yerel laboratuvar ile üretim sunucusu aynı istemci kodunu, farklı adresi kullanır. Adres yoksa istemci dosya sistemine düşmez, süreç durur.

```mermaid
sequenceDiagram
  participant Istemci as "Eğitim istemcisi"
  participant Sunucu as "Kayıt sunucusu"
  participant Meta as "İlişkisel depo"
  participant Nesne as "Nesne deposu"
  Istemci->>Sunucu: "çalıştırma aç"
  Sunucu->>Meta: "parametre ve metrik"
  Istemci->>Sunucu: "artefakt"
  Sunucu->>Nesne: "gövde"
```

**Nasıl okunur?** İstemci yalnız sunucuyla konuşur. Sunucu parametre ve metriği ilişkisel depoya, gövdeyi nesne deposuna yazar. İstemci depoların dosya düzenini bilmez.

![MLflow komut özeti](../assets/svg/cs-mlflow.svg)

*Şekil. Sunucu, deney ve çalıştırma komutları istemcinin gördüğü yüzeydir.*


Yığının ayağa kalkması [Compose](../02-temeller/compose.md) sayfasındaki üç servistir. Zorunlu alanlar [neden](neden.md) bölümündeki kapıdadır. Model nesnesinin MLflow 3 hali [sonraki sayfada](mlflow-3.md) açılır.

## Uygulama

Çalıştırma, ortamdan gelen adresle açılır. Dört parametre yazılmadan metrik gönderilmez.

=== "Yerel"

    ```python
    import os

    import mlflow

    def kaydet(f1: float) -> str:
        mlflow.set_tracking_uri(os.environ["MLFLOW_TRACKING_URI"])
        mlflow.set_experiment("dolandiricilik")
        with mlflow.start_run() as run:
            mlflow.log_param("commit", os.environ["GIT_COMMIT"])
            mlflow.log_param("veri_surumu", os.environ["VERI_SURUMU"])
            mlflow.log_param("feature_surumu", os.environ["FEATURE_SURUMU"])
            mlflow.log_param("tohum", os.environ["TOHUM"])
            mlflow.log_metric("f1", f1)
            return run.info.run_id
    ```

=== "Sunucu"

    ```yaml
    tracking:
      backend_store_uri: ${MLFLOW_BACKEND_STORE_URI}
      artifact_root: ${MLFLOW_ARTIFACT_ROOT}
      host: 0.0.0.0
      port: 5000
    ```

`MLFLOW_TRACKING_URI` boşsa fonksiyon, ortam erişiminden önce düşer. Artefakt kökü yerel disk değil, nesne deposunun adresidir. Sunucu sürümü 3.18.1 satırından seçilir, etiket `latest` bırakılmaz.

!!! warning "Sık yapılan hata"

    `./mlruns` klasörünü paylaşılan kayıt sanmak, ikinci bir makinede boş bir arayüz bırakır.

    Otomatik kaydın commit ve veri sürümünü yazdığını sanmak, köken alanlarını boş bırakır.

!!! tip "Bulutta yapmak"

    Aynı istemci kodu, kurumun kayıt adresine bakar. İlişkisel hizmet ve nesne kovası yönetilen olabilir. Kimlik, parola dosyası veya kısa ömürlü roldür. Adres değişince deney adı ve zorunlu parametreler aynı kalır.

## Kontrol

Aşağıdaki maddeler, bu sayfanın tamamlandığını gösteren gözlemlerdir.

- [ ] Çalıştırma uzak sunucuda görünüyor, yalnız dizüstü klasöründe değil.
- [ ] Parametre, metrik ve artefakt aynı çalıştırma kimliğine bağlı.
- [ ] Artefakt kökü nesne deposunu gösteriyor.

## Daha fazlası

- [MLflow belgesi](https://mlflow.org/docs/latest/)
- [MLflow Tracking](https://mlflow.org/docs/latest/tracking)
