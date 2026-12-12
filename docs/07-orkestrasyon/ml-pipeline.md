---
title: "Modül 07.7 — ML pipeline deseni"
description: "İçeri alma, doğrulama, özellik, eğitim, değerlendirme, kayıt ve kapıyı tek grafda sıralar."
tags: ["pipeline", "kalite-kapisi", "egitim"]
level: orta
duration: "25 dk"
---

# Modül 07.7 — ML pipeline deseni

!!! abstract "Bu bölümde"

    - Elle tetikte doğrulamanın atlanmasıyla bozulan bir kaydı görürsünüz.
    - Yedi adımlık deseni araçtan bağımsız bir fonksiyon zinciri olarak yazarsınız.
    - Kapının alias hareketinden önce durduğunu çalıştırarak doğrularsınız.

## Neden

Nöbetçi, geciken bölümü yetiştirmek için eğitimi elle tetikler ve arayüzde doğrulama görevini seçmeden başlatır. Eğitim, dünün şemasını bekler, gelen dosyada sütun yoktur, model yine de bir dosya yazar. Kayıt adımı dosyanın varlığına bakar ve challenger alias'ını (yarışan takma ad) yeni sürüme çeker. Sabah gölge trafik bu sürümü üretim skorlarıyla karşılaştırır. Skorlar sabittir çünkü özellik vektörü eksik sütunu sıfırla doldurmuştur.

Desen bu sırayı tesadüfe bırakmaz. İçeri alma dosyayı adlandırır. Doğrulama şema, satır sayısı ve tazeliği ölçer. Özellik adımı eğitim ile servisin aynı tanımı kullandığını bir sürüm kimliğiyle yazar. Eğitim o kimliği loglar. Değerlendirme dilim metriklerini üretir. Kayıt, ancak kapı geçilirse alias taşır. Yayın, alias'ı okur, dosya yolunu elle kurmaz. Elle tetik bu zincirin bir halkasını atlayacak parametre taşımaz.

## Kavram

Her adım bir sözleşmedir ve sözleşmenin çıktısı sonraki adımın girdisidir. İçeri alma bir URI ve etag döndürür. Doğrulama, URI'yi okur ve bir rapor yazar; rapor geçmezse özellik adımı başlamaz. Özellik adımı, Feature Store (özelliklerin eğitim ve serviste aynı tanımla sunulduğu katman) kullanılıyorsa o tanımın sürümünü de çıktıya koyar. Eğitim, veri URI'si, özellik sürümü ve kod git kimliğini tek bir çalıştırma kaydına bağlar. Değerlendirme, tek bir AUC sayısı değil, en az bir kritik dilimin metriğidir. Kapı, bu sayıları eşikle karşılaştırır.

Kayıt adımı Model Registry'ye (sürümlü model deposu) yazar ve alias'ı ancak kapı nesnesi `gecti=True` ise günceller. Yayın adımı bu modülün dışında, serving katmanındadır; graf onu bir görev olarak çağırabilir ama varsayılan desen stage ortamına kadar gider, prod onayı ayrı kapıdadır. Adımlar idempotenttir: aynı girdi kimliği aynı çıktı URI'sini üretir. Böylece retry, kayıtta ikinci bir sürüm açmaz; aynı sürümü yeniden yazar veya no-op döner.

Araç bu deseni farklı gösterir. Airflow'da her adım bir task, Dagster'da bir asset, Argo'da bir template olur. Sıra değişmez. Kapıyı aracın "başarılı görev" durumuna emanet etmek, dosya yazıldı diye geçmek demektir. Kapı ayrı bir adımdır ve çıkış kodu eşiğe bağlıdır. Bu desen [hata yönetimi](hata-yonetimi.md) ile yeniden çalıştırmada da aynı sırayı korur.

```mermaid
flowchart LR
  A["İçeri al"] --> B["Doğrula"]
  B --> C["Özellik"]
  C --> D["Eğit"]
  D --> E["Değerlendir"]
  E --> F["Kapı"]
  F --> G["Kaydet"]
```

Nasıl okunur? Ok tek yönlüdür ve doğrulama, eğitimin solundadır. Kapı, kayıt düğümünün tek girdisidir; değerlendirme kutusundan kayda giden kestirme ok yoktur.

![Eğitim hattının varlık sırası](../assets/svg/s07-2-asset-graph.svg)

*Şekil. Her kutu bir veri ürünüdür; model kaydı, doğrulanmış özelliğin ardından gelir.*

## Uygulama

Zincir, rapor geçmeden eğitimi çağırmaz. Kapı sözlüğü `gecti` anahtarını taşımazsa kayıt fonksiyonu alias döndürmez.

```python
def dogrula(satir: int, sutun_var: bool) -> dict:
    return {"gecti": satir >= 1000 and sutun_var, "satir": satir}


def egit(rapor: dict) -> str:
    if not rapor["gecti"]:
        raise RuntimeError("dogrulama gecmedi")
    return "s3://ml-data/churn/model.onnx"


def kaydet(uri: str, auc: float) -> str | None:
    if auc < 0.80:
        return None
    return f"{uri}#champion"
```

Sütun yoksa `dogrula` sözlüğü `gecti=False` taşır ve `egit` istisna fırlatır. AUC 0,70 ise `kaydet` `None` döner, champion parçası oluşmaz. Elle tetik bu üç fonksiyonun ortasından başlayacak bir kısayol sunmaz. Yayın, dönen URI'yi okur.

!!! warning "Sık yapılan hata"

    - Elle tetikte doğrulama görevini seçmeden eğitimi başlatmak. Tetik parametresi adım listesini kısaltmaz; eksik adım şablonun kendisinde yoktur.
    - Kayıt görevini dosyanın varlığına bağlamak. Dosya, eşik altı modelde de oluşur. Alias yalnızca kapı sözlüğünden sonra hareket eder.

!!! tip "Bulutta yapmak"

    Yönetilen pipeline hizmetleri bu sırayı görsel bir şablonla sunar. Şablonun içindeki doğrulama ve kapı yine sizin eşiklerinizdir. Bulutun otomatik kayıt düğmesi eşiği bilmez; onu bir adım olarak siz eklersiniz. Artefakt kovası, eğitimin çalıştığı bölgede durur.

## Kontrol

- [ ] Şema bozukken eğitim görevi başlamaz ve kayıt sürümü açılmaz.
- [ ] AUC eşiği altındaki çalıştırma dosya yazsa bile champion alias değişmez.
- [ ] Elle tetik, doğrulama adımını atlayan bir parametre taşımaz.

## Daha fazlası

- [Kubeflow Pipelines](https://www.kubeflow.org/docs/components/pipelines/)
- [Airflow TaskFlow](https://airflow.apache.org/docs/apache-airflow/stable/tutorial/taskflow.html)
