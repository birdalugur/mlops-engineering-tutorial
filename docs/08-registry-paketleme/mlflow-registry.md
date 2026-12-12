---
title: "Modül 08.2 — Registry ürünleri"
description: "MLflow kaydı, Hugging Face Hub, W&B, bulut registry'leri ve ORAS'ı aynı sözleşmede karşılaştırır."
tags: ["mlflow", "huggingface", "oras", "registry"]
level: orta
duration: "25 dk"
---

# Modül 08.2 — Registry ürünleri

!!! abstract "Bu bölümde"

    - MLflow alias çağrısını çalışan bir istemci örneğinde görürsünüz.
    - Hub, W&B ve bulut kayıtlarının hangi artefaktı iyi taşıdığını ayırırsınız.
    - Modeli OCI artefaktı olarak ORAS ile itmenin sınırını yazarsınız.

## Neden

Ekip modeli üç yere koyar. MLflow deneyi metrik tutar, Hugging Face Hub ağırlığı paylaşır, üretim imajı ise bulut registry'sindedir. Gece bozulunca üç arayüzde üç farklı numara vardır. Hub'daki commit, MLflow sürümüne yazılmamıştır. İmajın etiketi `latest` tir. W&B'deki model artefaktı bir başka deneyin kimliğini taşır. Nöbetçi hangi baytın cevap verdiğini bilemez.

Ürün seçimi, her şeyi tek ürüne tıkmak değildir. Kaynak kayıt tektir. Diğerleri ayna veya dağıtım kanalıdır. Eğitim izi MLflow'da kalacaksa alias orada yaşar. Hub, ağırlık paylaşımı için ayna olur ve Hub commit'i MLflow sürümünün metadatasına yazılır. İmaj, o sürümün paketidir, ikinci bir champion değildir.

## Kavram

MLflow Model Registry, çalıştırma ile sürümü birbirine bağlar. `log_model` artefaktı çalıştırmaya yazar, `register_model` ona bir numara verir, `set_registered_model_alias` numarayı champion veya challenger yapar. İstemci, izleme sunucusunun URI'sine bakar. Sunucu, dosya ve meta veriyi ayırır: sayılar veritabanında, baytlar artefakt deposundadır. Kursun MLflow pin'i [sürüm tablosu](../ek/surum-tablosu.md) satırındadır. Bu sayfa API'nin alias çağrısını öğretir, yama numarasını uydurmaz.

Hugging Face Hub model ağırlığını git benzeri bir depoda tutar. Kartı README'dir. Üretim alias'ı Hub'ın `main` dalı olmak zorunda değildir. W&B Registry deney ile artefaktı aynı çalışma alanında tutar. SageMaker ve Vertex kendi model kaynaklarını açar ve uç nokta o kaynağa bağlanır. İki bulut kaydı birden kaynak olursa terfi iki yerde onay ister. Kaynak biri seçilir.

ORAS, OCI registry'ye konteyner imajı olmayan artefakt iter. Model dosyası bir katman, etiket bir alias gibi davranır. GHCR ve Harbor bu artefaktı saklar. ORAS, metrik kapısının yerini tutmaz. Kapı geçmeden etiket hareket etmez. ModelCar, KServe'in bu OCI artefaktını pod'a dosya olarak bağlamasıdır. Ayrıntı serving modülündedir. Burada bilinmesi gereken, baytın imaj registry'sinde de sürümlenebildiğidir.

```mermaid
sequenceDiagram
  participant Egitim as "Eğitim işi"
  participant Mlflow as "MLflow kaydı"
  participant Ayna as "Hub veya OCI ayna"
  participant Servis as "Servis"
  Egitim->>Mlflow: "çalıştırmayı ve sürümü yaz"
  Mlflow->>Ayna: "aynı baytı kopyala"
  Servis->>Mlflow: "champion alias'ını çöz"
```

Nasıl okunur? Eğitim önce kaynak kayda yazar, ayna ondan sonra dolar. Servis okunu aynaya değil MLflow alias'ına çeker. Ayna gecikse bile cevap kaynağın numarasıdır.

![Kayıttaki format seçiminin ürünleri nasıl etkilediği](../assets/svg/s08-1-format-karsilastirma.svg)

*Şekil. Ürün değişince format sütunları değişmez; pickle her kayıtta aynı yükleme riskini taşır.*

## Uygulama

İstemci alias'ı ancak kapı adı döndüyse günceller. Ayna çağrısı bu fonksiyonda yoktur. Ayna, alias yazıldıktan sonraki bir adımdır.

```python
from mlflow import MlflowClient


def challenger_yaz(model_adi: str, surum: str, gecti: bool) -> str | None:
    if not gecti:
        return None
    MlflowClient().set_registered_model_alias(model_adi, "challenger", surum)
    return surum
```

`gecti` yanlışsa fonksiyon `None` döner ve istemci çağrılmaz. Doğruysa challenger, verilen sürüm numarasına bakar. Champion çağrısı bu örnekte yoktur. Onaylayan kimliği [registry kavramı](registry.md) sayfasındaki kontrolde aranır. Hub'a kopya, alias döndükten sonra ayrı bir iştir.

!!! warning "Sık yapılan hata"

    - Hub `main` dalını ve MLflow champion'unu birbirinden habersiz ilerletmek. Kaynak kayıt tektir, diğerinin commit'i metadata alanına yazılır.
    - `latest` etiketini ORAS artefaktında champion sanmak. Etiket her itmede kayar. Hareketin önceki numarası okunamıyorsa alias değildir.

!!! tip "Bulutta yapmak"

    Bulutun model kaydı kaynak seçildiyse MLflow ayna olur ve tersi de geçerlidir. Uç nokta, kaynak kaydın alias'ına bağlanır. GHCR veya ECR yalnızca paketi taşır. Kayıt bölgesi ile kova bölgesi aynı seçilir. Ürün fiyatı bu sayfada yoktur.

## Kontrol

- [ ] Prod alias'ı tek bir registry ürününden çözülür.
- [ ] Ayna kopyasının commit veya özeti, kaynak sürümün metadatasında yazılıdır.
- [ ] Kapı geçmeden `set_registered_model_alias` çağrılmaz.

## Daha fazlası

- [MLflow Model Registry](https://mlflow.org/docs/latest/ml/model-registry/)
- [Hugging Face Hub](https://huggingface.co/docs/hub/index)
