---
title: "Modül 08.4 — Paketleme"
description: "Modeli pyfunc, Bento, OCI imajı veya ModelCar olarak servisin açacağı pakete koyar."
tags: ["paketleme", "bentoml", "pyfunc", "oci"]
level: orta
duration: "25 dk"
---

# Modül 08.4 — Paketleme

!!! abstract "Bu bölümde"

    - Önişlemenin ağırlıktan ayrı kaldığı bir yayın kazasını görürsünüz.
    - pyfunc, Bento, Docker imajı ve ModelCar'ın neyi paketlediğini ayırırsınız.
    - Sütun sözleşmesini paketin içine yazan bir pyfunc örneği çalıştırırsınız.

## Neden

ONNX dosyası registry'de champion'dur. Servis dosyayı indirir ve ham sütunları runtime'a verir. Eğitimde yaş sütunu yıl, istekte ay cinsindendir. Ağırlık doğrudur, paket eksiktir. Skorlar iki hafta boyunca kabul edilebilir bir aralıkta kalır çünkü ölçek küçüktür. Aylık rapor açılınca dilim kayması görünür. Kök neden bir eğitim hatası gibi aranır. Kayıt, önişleme fonksiyonunun hangi pakette olduğunu yazmamıştır.

Paket, ağırlık ile onu çağıran kodun ve bağımlılık kilidinin birlikte taşınmasıdır. pyfunc Python ortamını, Bento servis sözleşmesini, Docker imajı işletim sistemi paketlerini, ModelCar ise OCI katmanını pod'a dosya olarak bağlar. Dördü de sütun adını ve şeklini içeride tutar. Dışarıda bir wiki sayfasına bırakılan dönüşüm, paketin parçası sayılmaz.

## Kavram

MLflow pyfunc, `predict` imzası olan bir Python sınıfıdır. `load_context` artefakt yolunu açar. Girdi DataFrame'inin sütunları sınıfın içinde reddedilir. Ortam, bir `requirements` veya conda dosyasıyla kilitlenir. Bu paket, sklearn veya özel bir graf için hızlıdır. İçinde pickle varsa güven sınırı [formatlar](formatlar.md) sayfasındaki kurala uyar: bayt yalnızca kendi eğitiminizden gelir.

BentoML Bento'su servisi ve modeli birlikte kurar. `@bentoml.service` API'yi, `BentoModel` ise registry'deki sürümü bağlar. İmaj, Bento'dan üretilir. KServe ModelCar, modeli konteyner katmanı yapar ve pod'a volume olarak bağlar. İndirme, süreç ayakta kalktıktan sonra değil, katman çekilirken biter. Docker imajı en geniş pakettir: sistem kütüphanesi, runtime ve model aynı özetin içindedir. Özet, registry sürümünün metadata alanına yazılır.

Seçim, değişim hızına bakar. Model her gün değişiyor ve kod seyrek değişiyorsa ModelCar veya artefakt URI'si imajı şişirmez. Kod ve model birlikte değişiyorsa tek imaj özeti ikisini birden kilitler. Her iki yolda da alias, paketin etiketini seçer. Paket `latest` taşımaz. Bu çıktı [sürekli dağıtım](../09-cicd-ct/cd.md) işinin girdi artefaktıdır.

```mermaid
flowchart LR
  A["Ağırlık"] --> C["Paket"]
  B["Önişleme ve kilit"] --> C
  C --> D["Özet"]
  D --> E["Alias"]
```

Nasıl okunur? Ağırlık ve önişleme aynı paket kutusunda birleşir. Özet o paketin kimliğidir. Alias, özete işaret eder.

![Paketin taşıdığı formatın üç sütunu](../assets/svg/s08-1-format-karsilastirma.svg)

*Şekil. Paket formatı değiştirmez; taşınabilirlik, hız ve güvenlik sütunları paketin içindeki dosyaya aittir.*

## Uygulama

pyfunc, sütun listesi uymayan isteği skorlamadan reddeder. Toplam, gerçek modelin yerine duran küçük bir örnektir. Sınıfın sözleşmesi sütun adıdır.

```python
import mlflow
import pandas as pd


class ChurnPyfunc(mlflow.pyfunc.PythonModel):
    sutunlar = ["yas", "bakiye"]

    def predict(self, context, model_input, params=None):
        if list(model_input.columns) != self.sutunlar:
            raise ValueError("sutunlar uyusmuyor")
        return model_input.sum(axis=1)


def ornek() -> float:
    frame = pd.DataFrame([{"yas": 3, "bakiye": 10}])
    return float(ChurnPyfunc().predict(None, frame).iloc[0])
```

`ornek` 13,0 döner. Sütun sırası veya adı değişirse `ValueError` çıkar ve toplam hesaplanmaz. Bu sınıf log edilirken kod sürümü ve bağımlılık kilidi aynı çalıştırmaya yazılır. Bento veya imaj, aynı sütun kontrolünü kendi API fonksiyonuna taşır. ModelCar katmanı bu sınıfın dosyasını da içeriyorsa özet her ikisini kapsar.

!!! warning "Sık yapılan hata"

    - Yalnızca ONNX baytını kaydedip önişlemeyi servis deposunda bırakmak. İki depo ayrı günlerde değişir. Önişleme paketin içindedir.
    - Paketi `latest` ile itmek. Özet kayda yazılmazsa hangi katmanın cevap verdiği okunamaz.

!!! tip "Bulutta yapmak"

    Bulutun model paketi (SageMaker model, Vertex model) aynı özeti bir kaynak olarak tutabilir. Kaynak, MLflow alias'ının metadata'sındaki özetle aynı dizeyi taşır. İmajı bir bölgede derleyip başka bölgenin kümesine çekmek çıkış ücreti doğurur. Derlemeyi kümenin bölgesinde yapın. Fiyatı konsoldan okuyun.

## Kontrol

- [ ] Champion paketinin özeti registry sürümünde yazılıdır.
- [ ] Eksik veya yanlış adlı sütun, skor dönmeden reddedilir.
- [ ] Bağımlılık kilidi paketin içinde ve çalıştırma kimliğinin yanındadır.

## Daha fazlası

- [MLflow pyfunc](https://mlflow.org/docs/latest/ml/model/python-model/)
- [BentoML servisleri](https://docs.bentoml.com/en/latest/build-with-bentoml/services.html)
