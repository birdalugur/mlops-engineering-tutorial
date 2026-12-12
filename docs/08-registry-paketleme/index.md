---
title: "Modül 08 — Registry ve Paketleme"
description: "Modeli sürümlü, açıklanmış ve imzalı bir artefakta çevirip alias ile yayınlar."
tags: ["registry", "paketleme", "model-card", "imza"]
level: orta
duration: "20 dk"
---

# Modül 08 — Registry ve Paketleme

!!! abstract "Bu bölümde"

    - Modülün hat ile serving arasındaki yerini görürsünüz.
    - Alias, format, paket ve imzanın tek bir kayıtta nasıl durduğunu izlersiniz.
    - Hangi dersin hangi artefakt sorusunu kapattığını seçersiniz.

## Neden

Servis sabah 09:12'de yanlış skoru döner. Nöbetçi imaj etiketine bakar: `churn:latest`. Etiket gece bir eğitimin, öğlen bir başkasının özetine kaymıştır. Registry'de sürüm numarası vardır ama champion alias'ı kimin onayladığı yazılmaz. Model Card (modelin amacı, verisi ve sınırını anlatan kart) depoda bir markdown olarak durur, kayda bağlı değildir. İmzayı doğrulayacak bir kimlik yoktur. Geri alma, eski dosyayı bilen birinin laptop'undaki yola bağlıdır.

Bu modül o boşluğu kapatır. Model Registry sürüm ve alias tutar. Format, güvenilmeyen baytın Python çalıştırmasını keser. Paket, bağımlılığı imaja veya Bento'ya koyar. Kart ve imza, kaydın yanında durur. Terfi kapısı metrik, gecikme ve insan onayını sıraya dizer. Rollback, alias'ı bir önceki sürüme çevirir, baytları silmez. Bitiş ölçütü şudur: prod'daki modelin sürümü, imzası ve onay geçmişi doğrulanabilir.

## Kavram

Registry bir dosya klasörü değildir. Her sürüm bir çalıştırma kimliği, veri URI'si, format ve metrik özeti taşır. Alias, sürüm numarasının üzerine takılan addır. `champion` servisin okuduğu addır. `challenger` yarışan sürümün adıdır. Servis numara tutmaz, alias çözer. Böylece geri alma bir config değişikliğidir, bir dosya avı değildir. Eski aşama alanları (Staging, Production) duran kayıtlarda görünebilir. Yeni terfi alias günceller.

Format, baytın nasıl yükleneceğidir. Pickle ailesi yüklerken kod çalıştırabilir. ONNX, SavedModel, TorchScript veya `torch.export`, safetensors ve GGUF, yükleyiciyi sınırlar. Paket, o baytı bir servisin açabileceği hale getirir: MLflow pyfunc, BentoML Bento, OCI imajı veya KServe ModelCar. Kart, kimin için eğitildiğini ve nerede kullanılmayacağını yazar. İmza, baytın değişmediğini Sigstore cosign ile gösterir. SBOM (yazılım malzeme listesi) imajın içindeki paketleri sayar.

Dersler bu zinciri böler. [Registry kavramı](registry.md) alias ve onayı tanımlar. [Ürünler](mlflow-registry.md) MLflow, Hugging Face Hub, W&B, bulut registry'leri ve ORAS'ı yan yana koyar. [Formatlar](formatlar.md) pickle sınırını çizer. [Paketleme](paketleme.md) servis artefaktını kurar. [Model Card ve imza](model-card.md) kaydı belgeler. [Depolar](depolar.md) ömür politikasını yazar. [Terfi kapıları](promotion.md) otomatik eşiği ve insan onayını sıralar. [Rollback](rollback.md) alias'ı geri alır. [Lab](lab.md) ONNX, alias, Bento ve cosign'ı aynı modelde birleştirir. [Kontrol listesi](kontrol-listesi.md) kanıtı ister. Hat [orkestrasyon](../07-orkestrasyon/index.md) modülünden gelir, yayın [serving](../10-serving/index.md) modülüne gider. Araç pin'leri [sürüm tablosu](../ek/surum-tablosu.md) içindedir.

```mermaid
flowchart LR
  A["Eğitim çalıştırması"] --> B["Format"]
  B --> C["Registry sürümü"]
  C --> D["Kapı"]
  D --> E["Champion alias"]
  E --> F["İmzalı paket"]
```

Nasıl okunur? Ok, çalıştırmadan formata, oradan sürüme ve kapıya gider. Champion alias kapıdan sonra gelir. İmzalı paket alias'ı izler, ham dosya yolunu izlemez.

![Modül 08 registry ve paketleme kapak şeridi](../assets/svg/s08-banner.svg)

*Şekil. Modül, kayıt, format, kart ve imzayı aynı şeritte toplar.*

![Modül 08'in kurs haritasındaki yeri](../assets/svg/s08-konum.svg)

*Şekil. Vurgu 07–09 hat bandındadır; orkestrasyon hemen önce, serving hemen sonradır.*

![Model formatlarının taşınabilirlik, hız ve güvenlik karşılaştırması](../assets/svg/s08-1-format-karsilastirma.svg)

*Şekil. Sütunlar format, taşınabilirlik, hız ve güvenliktir. Pickle üretim varsayılanı olarak durmaz.*

## Uygulama

Kapı, metrik geçmeden alias adını döndürmez. Servis bu adı çözer, sürüm numarasını kendisi seçmez.

```python
def alias_hedefi(auc: float, gecikme_ms: float) -> str | None:
    if auc < 0.80 or gecikme_ms > 50:
        return None
    return "challenger"
```

AUC 0,86 ve gecikme 20 ms ise dönüş `challenger` olur. Eşiklerden biri bozulursa `None` döner ve champion yerinde kalır. Lab bu kararı gerçek registry çağrısına bağlar: https://github.com/birdalugur/mlops-engineering-tutorial/tree/main/labs/08-registry

!!! warning "Sık yapılan hata"

    - Servisi `latest` etiketine bağlamak. Etiket hareket eder, onay geçmişi okunamaz. Servis `champion` alias'ını çözer.
    - Kartı depoda ayrı bir dosya bırakıp kayda bağlamamak. Kart, sürümün metadatasındadır ve yayın alias'ı ile birlikte okunur.

!!! tip "Bulutta yapmak"

    SageMaker Model Registry, Vertex Model Registry ve Azure ML model kaydı aynı alias fikrini kendi kaynak adlarıyla sunar. İmajı GHCR veya bulutun kendi registry'sine koyup cosign ile imzalamak, yönetilen kayıtla yan yana durabilir. Bölge, model kovası ile registry'nin bölgesidir. Fiyat konsoldan okunur.

## Kontrol

- [ ] Prod servisinin okuduğu alias bir sürüm numarasına çözülür ve o numaranın çalıştırma kimliği vardır.
- [ ] Eşik altı metrik challenger alias'ını güncellemez.
- [ ] İmzası doğrulanamayan imaj kümeye çekilmez.

## Daha fazlası

- [MLflow Model Registry](https://mlflow.org/docs/latest/ml/model-registry/)
- [Sigstore cosign](https://docs.sigstore.dev/cosign/overview/)
