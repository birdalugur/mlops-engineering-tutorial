---
title: "Modül 07.8 — Test ve ortam"
description: "Pipeline testini, dev stage prod ayrımını, parametreyi ve sırrı aynı sözleşmede tutar."
tags: ["test", "ortam", "sir", "parametre"]
level: orta
duration: "25 dk"
---

# Modül 07.8 — Test ve ortam

!!! abstract "Bu bölümde"

    - Prod grafının dev kovasına yazdığı bir gece vardiyasını okursunuz.
    - Parametrik hattı ve gizli bilginin dosyaya girmediği düzeni kurarsınız.
    - Küçük veri ile kapı testinin neyi kanıtladığını ayırırsınız.

## Neden

Stage DAG dosyası prod klasörüne kopyalanır. Bağlantı kimliği `churn_depo` her iki ortamda da vardır ve ikisi de farklı kovalara bakmalıdır. Kopya sırasında kimlik aynı kalır, prod worker stage bağlantı kaydını değil, kendi ad alanındaki kaydı okur. Birisi kaydı aceleyle dev kovasının ucuyla doldurmuştur. Gece eğitimi dev kovasına yazar, prod alias'ı o URI'yi gösterir. Servis, deney verisiyle üretilmiş modeli cevap olarak döner.

Test olsaydı bu bağ kırılırdı. Ortam testi, `MLOPS_ORTAM=prod` iken kova adında `dev` geçmesini reddeder. Sözleşme testi, kapı fonksiyonunu sentetik bir ölçümle çağırır ve alias'ın hareket etmediğini görür. İkisi de GPU istemez. İkisi de DAG'ın tamamını kaldırmaz. İkisi de bu kazayı merge'den önce yakalar.

## Kavram

Ortam, kodun dışında duran bir parametre kümesidir. Dev, küçük veri ve sık deneme içindir. Stage, prod ile aynı grafı ve prod'a yakın kaynak sınırını kullanır, trafiği dışarı vermez. Prod, onaylı alias ve kilitli parametre ile çalışır. Üç ortam üç bağlantı kaydıdır. Dosyayı kopyalamak kaydı kopyalamaz; bu yüzden DAG tekildir, bağlantı kimliği ve kova adı ortama göre çözülür. Parametre, gün aralığı, eşik ve imaj etiketi gibi işe özel değerlerdir. Gizli bilgi, anahtar ve parola, parametre dosyasına yazılmaz. Görev, gizli depoya veya ortam değişkenine runtime'da bakar.

Pipeline testi üç katmandır. Birim testi kapı fonksiyonunu ve bölüm yolunu saf Python ile dener. Sözleşme testi, şema bozuk bir satırlık fixture ile doğrulama adımının kırmızı çıktığını görür. Duman testi, küçük bir örneklemle grafın uçtan uca yürüdüğünü ve kayıt alias'ının duman verisinde prod champion'a bağlanmadığını kontrol eder. Duman testi GPU'da tam eğitimin yerini tutmaz. O, kodun bağlandığını kanıtlar.

Gizli bilgi yönetimi, görevin kimliğidir. Kubernetes'te hizmet hesabı kısa ömürlü belirteç alır. Airflow bağlantısı meta veri tabanında şifreli durur ve göreve Task Execution API ile gelir. Değişkenin içine ham anahtar yapıştırmak, DAG deposunu sır deposuna çevirir. Test, sırın kendisini basmaz; sırın boş olduğunu ve prod kovasının dev adıyla çözülmediğini assert eder. Bu düzen [CI](../09-cicd-ct/github-actions.md) işine olduğu gibi taşınır.

```mermaid
flowchart LR
  A["Tek graf"] --> B["Dev parametresi"]
  A --> C["Stage parametresi"]
  A --> D["Prod parametresi"]
  B --> E["Dev kovası"]
  C --> F["Stage kovası"]
  D --> G["Prod kovası"]
```

Nasıl okunur? Tek graf üç parametreye ayrılır, her parametre kendi kovasına gider. Prod parametresinden dev kovasına giden ok yoktur.

![Ortamlar arasında aynı iş kimliği, farklı kova](../assets/svg/s07-3-idempotency.svg)

*Şekil. İkinci çalıştırma aynı mantıksal bölümü yazar; kova ise ortam parametresinden gelir.*

## Uygulama

Fonksiyon ortamı ve kova adını ortam değişkeninden okur. Prod iken adın içinde `dev` geçmesi çalıştırmayı durdurur. Test bu ikiliyi sabitleyerek kazayı yeniden üretir.

```python
import os


def kova_adi() -> str:
    ortam = os.environ["MLOPS_ORTAM"]
    if ortam not in {"dev", "stage", "prod"}:
        raise ValueError("ortam tanimsiz")
    ad = os.environ["MLOPS_KOVA"]
    if ortam == "prod" and "dev" in ad:
        raise ValueError("prod ortami dev kovasi cozumledi")
    if not os.environ.get("MLOPS_DEPO_ANAHTARI"):
        raise RuntimeError("depo anahtari bos")
    return ad
```

Test, `MLOPS_ORTAM=prod` ve `MLOPS_KOVA=ml-dev-churn` verince `ValueError` bekler. Anahtar boşsa `RuntimeError` çıkar ve değer günlüğe yazılmaz. Geçerli prod çifti kova adını döndürür. DAG dosyasında bu adlar sabit yazılmaz.

!!! warning "Sık yapılan hata"

    - Stage dosyasını prod klasörüne kopyalayıp bağlantı kimliğini birlikte taşımak. Tek DAG, üç bağlantı kaydı. Kopya, kimliği de kopyalar.
    - Eşiği ve parolayı aynı YAML dosyasına koymak. Eşik parametredir, parola gizli depodadır. Test günlüğü parolayı basmaz.

!!! tip "Bulutta yapmak"

    Bulutun gizli yöneticisi (Secrets Manager, Secret Manager, Key Vault) anahtarı sürümler. Kubernetes External Secrets veya CSI sürücüsü pod'a dosya olarak verir, imaja gömmez. Yönetilen Airflow bağlantı ekranı aynı kasaya bağlanır. Test işi bulutta da küçük fixture ile yürür, prod kovasına yazan bir duman testi açmayın. Bölge, kasanın ve kovanın bölgesidir.

## Kontrol

- [ ] Prod ortam değişkeni dev kova adıyla çözülünce görev daha ilk adımda durur.
- [ ] Kapı fonksiyonunun birim testi, eşik altı ölçümde alias üretmez.
- [ ] DAG deposunda parola veya uzun ömürlü anahtar dizesi yoktur.

## Daha fazlası

- [Airflow bağlantıları](https://airflow.apache.org/docs/apache-airflow/stable/authoring-and-scheduling/connections.html)
- [12-Factor yapılandırma](https://12factor.net/config)
