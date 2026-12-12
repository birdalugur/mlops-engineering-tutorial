---
title: "Modül 06.3 — MLflow 3"
description: "MLflow 3 LoggedModel kaydını ve GenAI izinin köprü kavramını çalıştırma kaydına bağlar."
tags: [mlflow-3, logged-model, tracing]
level: orta
duration: "30 dk"
---

# Modül 06.3 — MLflow 3

!!! abstract "Bu bölümde"

    - Model gövdesinin yalnız bir çalıştırmanın eki olarak kalmasının sınırını görürsünüz.
    - LoggedModel kimliğini, metrik ve veri kümesiyle birlikte kaydedersiniz.
    - Üretken çağrı izinin ayrı bir sekme olduğunu, klasik eğitimin yerine geçmediğini yazarsınız.

## Neden

Ekip düzinelerce çalıştırma açar, her birine bir dosya iliştirir. 'Asıl model hangisi' sorusu, en yüksek metriği taşıyan dosyayı işaret eder. O dosyanın hangi veri kümesiyle ölçüldüğü ve hangi parametrenin modele ait olduğu çalıştırmanın genel etiket denizindedir. Model, birinci sınıf kayıt değildir.

MLflow 3, LoggedModel ile modeli çalıştırmanın yanına koyar. Aralık 2026 pin'i MLflow 3.18.1'dir ve [sürüm tablosundadır](../ek/surum-tablosu.md). `log_model` çağrısı `name` alır. Dönüşteki `model_id`, metrikleri modele bağlamak için kullanılır. Üretken iz (trace), aynı sunucuda ayrı bir kayıttır ve bu modülün klasik eğitim akışını değiştirmez.

## Kavram

LoggedModel, bir deneyin içindeki adlandırılmış model nesnesidir. Kaynak çalıştırması, parametreleri, metrikleri ve veri kümesi bu kimliğe bağlanabilir. Çalıştırma hâlâ denemenin zaman çizgisidir. Model, o çizgiden çıkan üründür. İkisi birbirinin yerine kullanılmaz.

İsim, arama anahtarıdır. Aynı isimle loglanan modeller, deney ekranında bir arada durur. Eski `artifact_path` alanı bu çizgide kullanılmaz. İki alan birden verilirse çağrı reddedilir. Bu sayfa yalnız `name` kullanır.

Metrik, modele ve veri kümesine bağlanabilir. Böylece 'bu F1 hangi kümede' sorusu etiket metninden değil, kayıttan okunur. Küme adı, veri sürümünüzle aynı dizeyi taşır. Başka bir kümenin metriği aynı model kimliğine sessizce yazılmaz.

GenAI izi, bir üretim çağrısının adımlarını, gecikmesini ve girdi çıktı özetini tutar. İz, klasik F1 çalıştırmasının yerine geçmez. İleride üretken sistem modülü bu ize dayanır. Burada bilinmesi gereken, sunucunun iki tür deneyi aynı kayıt adresinde tutabildiğidir. Klasik eğitim, iz olmadan da tamdır.

```mermaid
stateDiagram-v2
  [*] --> Calistirma
  Calistirma --> LoggedModel: "name ile kaydet"
  LoggedModel --> MetrikBagli: "model_id"
  MetrikBagli --> Aday
  Aday --> [*]
```

**Nasıl okunur?** Çalıştırma açılır, model `name` ile LoggedModel olur. Metrik, dönen model kimliğine bağlanır. Aday, bu kimlikle seçilir. İz, bu durumların ön koşulu değildir.

![Paralel koordinat karşılaştırması](../assets/svg/s06-1-paralel-koordinat.svg)

*Şekil. Karşılaştırma artık yalnız çalıştırma değil, aynı adlı LoggedModel ailesi üzerinde de okunur.*


Sunucunun iki deposu [Tracking](mlflow-tracking.md) sayfasındadır. Modelin kayıt defterine terfi etmesi sonraki modülün işidir. Bu sayfa, terfi edecek kimliği üretmekle biter. Üretken izin işletmesi bu modülün dışındadır.

## Uygulama

Kayıt, `name` parametresiyle LoggedModel üretir ve F1 metriğini `model_id` ile bağlar.

=== "Yerel"

    ```python
    import mlflow
    import mlflow.sklearn
    from sklearn.linear_model import LogisticRegression


    def modeli_kaydet(model: LogisticRegression, f1: float) -> str:
        with mlflow.start_run():
            bilgi = mlflow.sklearn.log_model(
                sk_model=model,
                name="dolandiricilik",
                params={"tohum": "42"},
            )
            mlflow.log_metrics({"f1": f1}, model_id=bilgi.model_id)
        kayitli = mlflow.get_logged_model(bilgi.model_id)
        return kayitli.model_id
    ```

=== "Kayıt"

    ```yaml
    logged_model:
      name: dolandiricilik
      surum_pin: 3.18.1
      alan: name
    ```

`artifact_path` bu çağrıda yoktur. `get_logged_model` kimliğin durduğunu doğrular. Pin ayrıntısı sürüm tablosundadır. İz çağrısı bu fonksiyona eklenmez.

!!! warning "Sık yapılan hata"

    `artifact_path` ile `name` alanını birlikte göndermek, MLflow 3 çağrısını reddettirir.

    En yüksek F1 dosyasını model kimliği olmadan 'asıl model' ilan etmek, veri kümesi bağını düşürür.

!!! tip "Bulutta yapmak"

    Yönetilen MLflow 3 uç noktası aynı `name` ve `model_id` sözleşmesini konuşur. İz özelliği açıksa klasik deney ile üretken deney ayrı deney adlarında durur. Eğitim işi, iz uç noktasına model dosyası basmaz.

## Kontrol

Aşağıdaki maddeler, bu sayfanın tamamlandığını gösteren gözlemlerdir.

- [ ] Model `name` ile kaydediliyor ve `model_id` okunuyor.
- [ ] F1 metriği bu kimliğe bağlı.
- [ ] Çağrıda `artifact_path` kullanılmıyor.

## Daha fazlası

- [MLflow 3 geçiş notu](https://mlflow.org/docs/latest/ml/mlflow-3/)
- [MLflow model API](https://mlflow.org/docs/latest/api_reference/python_api/mlflow.models.html)
