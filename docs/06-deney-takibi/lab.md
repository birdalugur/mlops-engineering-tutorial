---
title: "Modül 06 — Lab"
description: "MLflow sunucusunda elli Optuna denemesini kaydeder ve en iyi adayın kökenini okur."
tags: [lab, mlflow, optuna]
level: orta
duration: "45 dk"
---

# Modül 06 — Lab

!!! abstract "Bu bölümde"

    - Önce elli denemenin ve köken alanlarının hangi gözlemle kabul edileceğini ilan edersiniz.
    - Repo kökünden sunucuyu, aramayı ve kayıt sorgusunu çalıştırırsınız.
    - En iyi adayın commit, veri ve özellik sürümüne geri yürüdüğünü görürsünüz.

## Neden

Parçalar ayrı ayrı durur: sunucu, arama, köken. Laboratuvar onları tek gözleme bağlar. Elli deneme kayıtta görünür. En az biri budanmış olabilir. En iyi adayın çalıştırmasından üç köken alanı okunur. Alanlardan biri boşsa laboratuvar kapanmaz.

Bulut hesabı gerekmez. Sunucu, ilişkisel depo ve nesne deposu Compose ile kalkar. Sürüm çizgisi MLflow 3.18.1 ve arama aracı Optuna'dır. Pin [sürüm tablosundadır](../ek/surum-tablosu.md). Komutlar repo kökünden çalışır.

## Kavram

İlk gözlem, sunucunun sağlık ucunun dönmesidir. İkinci gözlem, deneyde elli çalıştırmanın görünmesidir. Üçüncü gözlem, seçilen çalıştırmada commit, veri özeti ve özellik sürümünün dolu olmasıdır. Dördüncü gözlem, LoggedModel kimliğinin bu çalıştırmaya bağlı olmasıdır.

Arama, sabit bir kesim kimliğiyle koşar. Her deneme aynı `kesim` parametresini yazar. Budanan deneme de listede kalır. Liste yalnız en iyi skoru gösteriyorsa gözlem eksiktir.

Geri yürüyüş, `model_id` veya run kimliğiyle yapılır. Çıktı üç dizedir. Dize, laboratuvar notuna yapıştırılır. Not yoksa ekran görüntüsü kanıt sayılmaz.

Şampiyonun nihai ölçümü, arama penceresinin dışında bir kez daha istenir. Bu ölçüm ayrı bir çalıştırmadır ve taban run kimliğini taşır. Ayrı çalıştırma yoksa aday, arama şampiyonu olarak kalır ve üretim etiketi almaz. Etiket, köken alanları dolu olan bu ikinci çalıştırmaya yazılır.

```mermaid
sequenceDiagram
  participant Kisi as "Kişi"
  participant Sunucu as "Kayıt sunucusu"
  participant Arama as "Optuna"
  participant Model as "LoggedModel"
  Kisi->>Sunucu: "sağlık"
  Kisi->>Arama: "elli deneme"
  Arama->>Sunucu: "çalıştırmalar"
  Kisi->>Model: "en iyi aday"
  Model-->>Kisi: "üç köken alanı"
```

**Nasıl okunur?** Kişi önce sunucu sağlığını görür, sonra elli denemeyi kayda yazar. En iyi adayın model kaydından üç köken alanı okununca laboratuvar kapanır.

![Optuna arama geçmişi](../assets/svg/s06-2-optuna.svg)

*Şekil. Laboratuvar, geçmişteki denemelerin kayıtta da durduğunu doğrular.*


Ağaç GitHub üzerindedir: [labs/06-mlflow](https://github.com/birdalugur/mlops-engineering-tutorial/tree/main/labs/06-mlflow). Sunucu düzeni [Tracking](mlflow-tracking.md), arama [hiperparametre](hpo.md), geri yürüyüş [lineage](lineage.md) sayfasındadır.

## Uygulama

Önce iddia: sağlık ucu döner, deneyde elli run vardır, en iyi adayda üç köken alanı doludur.

=== "Yerel"

    ```bash
    docker compose -f labs/06-mlflow/compose.yaml up -d
    curl -fsS http://127.0.0.1:5000/health
    MLFLOW_TRACKING_URI=http://127.0.0.1:5000 python labs/06-mlflow/arama.py --deneme 50
    MLFLOW_TRACKING_URI=http://127.0.0.1:5000 python labs/06-mlflow/koken.py --deney dolandiricilik
    ```

=== "Gözlem"

    ```python
    def lab_gecti(run_sayisi: int, koken: dict[str, str]) -> bool:
        if run_sayisi < 50:
            return False
        for alan in ("commit", "veri_surumu", "feature_surumu"):
            if not koken.get(alan):
                return False
        return True
    ```

Beklenen gözlem: `lab_gecti` doğrudur ve çıktıda bir `model_id` vardır. Elli run görünmüyorsa arama yerel klasöre yazıyordur, URI boştur. Köken boşsa kapı atlanmış demektir. Komutlar repo kökünden çalışır.

!!! warning "Sık yapılan hata"

    Aramayı URI vermeden çalıştırmak, elli denemeyi dizüstü klasörüne yazar ve sunucuyu boş bırakır.

    Yalnız en iyi skorun ekran görüntüsünü alıp diğer kırk dokuz çalıştırmayı silmek, budama gerekçesini yok eder.

!!! tip "Bulutta yapmak"

    Laboratuvar yerel sunucuyla biter. Aynı `arama.py` uzak URI ile de koşar. Uzak URI, üç köken alanı dolu yerel gözlemden sonra gelir.

## Kontrol

Laboratuvar, aşağıdaki gözlemler kayda geçince tamamdır.

- [ ] Sunucu sağlık ucu dönüyor ve kayıt yerel klasörde değil.
- [ ] Deneyde en az elli çalıştırma var ve budananlar silinmemiş.
- [ ] En iyi adayın commit, veri sürümü ve özellik sürümü dolu.
- [ ] Aday bir `model_id` taşıyor.

## Daha fazlası

- [MLflow belgesi](https://mlflow.org/docs/latest/)
- [Optuna belgesi](https://optuna.readthedocs.io/)
