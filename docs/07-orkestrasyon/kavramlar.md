---
title: "Modül 07.1 — Orkestrasyon kavramları"
description: "DAG, görev, idempotency, backfill, retry, SLA, sensör ve tetikleyiciyi aynı sözleşmede toplar."
tags: ["orkestrasyon", "dag", "idempotency", "sla"]
level: orta
duration: "25 dk"
---

# Modül 07.1 — Orkestrasyon kavramları

!!! abstract "Bu bölümde"

    - Görevin durum makinesini ve yeniden denemenin neyi koruduğunu adlandırırsınız.
    - Idempotency ile backfill'in aynı bölümü neden iki kez yazmaması gerektiğini görürsünüz.
    - Sensör, çizelge ve olay tetikleyicisini ayrı kayıtlar olarak okursunuz.

## Neden

Gece yarısı sensörü, nesne deposunda `churn/2026-12-11/` önekinin belirdiğini görünce başarı yazar. Dosya aslında yüklemenin ilk saniyesinde oluşan boş bir `_SUCCESS` işaretidir. Asıl parquet iki dakika sonra gelir, sensör ise çoktan yeşildir. Eğitim görevi boş bölümle model üretir. AUC eşiği, boş kümede hesaplanamadığı için görev istisna yerine varsayılan 0,0 yazar ve kapı yanlış yapılandırıldığı için geçiş sayılır. Sabah ekranında hat yeşildir. Tahmin servisi gün boyu tek sınıfa yığılır.

İkinci vardiya aynı günü backfill ile yeniden koşturur. Yazma görevi `INSERT` kullanır. Bölüm iki kez eklenir, satır sayısı ikiye katlanır, üçüncü denemede üçe. Idempotency (aynı işin ikinci çalıştırmada sonucu değiştirmemesi) bu hattın sözleşmesinde yoktur. Retry, geçici ağ hatasını örtmek için konmuştur; kalıcı yazma biçimini değiştirmez. SLA, işin 06:00'dan önce bitmesini ister ve iş 05:40'ta bittiği için alarm susar. Süre tutulmuştur, veri sözleşmesi tutulmamıştır.

## Kavram

DAG, yönlü ve döngüsüz bir iş grafıdır. Düğüm görevdir, ok bağımlılıktır. Döngü yoktur; bir görev kendisini dolaylı olarak bekleyemez. Görev tek bir sözleşmedir: girdi, çıktı, zaman aşımı, kaynak ve yeniden deneme. Durum makinesi kabaca kuyruk, çalışıyor, başarılı, yeniden denenecek ve hatalı hallerinden geçer. Üst görev hatalıysa alt görev çoğu zaman hiç başlamaz; buna üst akış hatası denir. Bu ayrım nöbetçiyi doğru günlüğe götürür. Alt görevin günlüğünde iz yoksa sebep çoğunlukla üsttedir.

Retry, geçici hata içindir: ağ zaman aşımı, kısa süreli kilit, çekirdeğin bir saniye dolu olması. Deneme sayısı, bekleme ve hangi istisnaların deneneceği görevde yazılıdır. Kalıcı hata, şema uyuşmazlığı veya eşik altı metrik, retry ile iyileşmez. SLA, işin belirli bir duvar saatinde bitmiş olmasını izler. SLA kaçağı bir telefon uyandırır; yeşil bir görev, verinin doğru olduğu anlamına gelmez. İkisini aynı alarmda eritmek, sabahki boş bölümü gizler.

Sensör, bir koşul gerçekleşene kadar bekleyen görevdir. Dosya, bölüm, harici bir işin durumu veya bir kuyruk derinliği koşul olabilir. Sensörün başarı ölçütü, işaretin varlığı değil, verinin bütünlüğüdür: satır sayısı, dosya boyutu veya bir checksum. Tetikleyici, hattı uyandıran olaydır. Takvim tetikleyicisi duvar saatine bakar. Veri tetikleyicisi bir varlık olayına bakar. Elle tetik, parametre taşır ve o parametre doğrulama adımını atlayamaz. Backfill, geçmiş aralıkları aynı graf ile yeniden işletir. Backfill ancak yazma bölüm bazında üzerine yazıyorsa güvenlidir. Aralık büyüdükçe maliyet ve kilit süresi büyür; backfill bir varsayılan değil, sınırlı bir penceredir.

```mermaid
stateDiagram-v2
  state "Kuyruk" as kuyruk
  state "Çalışıyor" as calisiyor
  state "Başarılı" as basarili
  state "Yeniden dene" as yeniden
  state "Hatalı" as hatali
  [*] --> kuyruk
  kuyruk --> calisiyor: "işçi görevi aldı"
  calisiyor --> basarili: "çıkış kodu 0"
  calisiyor --> yeniden: "geçici hata"
  yeniden --> calisiyor: "deneme hakkı var"
  yeniden --> hatali: "deneme bitti"
  basarili --> [*]
  hatali --> [*]
```

Nasıl okunur? Durum makinesi görevin kuyruktan çıkıp ya başarıyla kapandığını ya da deneme hakkı bitince hatalıya düştüğünü gösterir. Yeniden oku, kalıcı hatada değil, yalnızca geçici hatada çalışır.

![Aynı işi iki kez çalıştırınca sonucun değişmediğini gösteren çizim](../assets/svg/s07-3-idempotency.svg)

*Şekil. İkinci çalıştırma yeni satır eklemez; bölümün içeriği ilk başarılı yazmayla aynı kalır.*

## Uygulama

Bölüm yazması, hedef yolu işin mantıksal kimliğiyle belirler. İkinci çağrı aynı yolu üretir ve üzerine yazar. Böylece retry ve backfill satır çoğaltmaz.

```python
def bolum_yolu(kova: str, gun: str, is_kimligi: str) -> str:
    if not gun or not is_kimligi:
        raise ValueError("gun ve is kimligi zorunlu")
    return f"s3://{kova}/churn/gun={gun}/is={is_kimligi}/part.parquet"


def yaz_idempotent(yol: str, satirlar: list[dict]) -> int:
    if not satirlar:
        raise ValueError("bos bolum yazilmaz")
    # Gerçek bağdaştırıcı burada yolu tamamen değiştirir.
    return len(satirlar)
```

Boş liste istisna fırlatır; sensörün erken başarı yazması eğitimi başlatmaz. Aynı `gun` ve `is_kimligi` ile ikinci çağrı aynı URI'yi döndürür. Üzerine yazma, `INSERT` ile biriken kopyanın önüne geçer. Bu fonksiyon [ML pipeline deseni](ml-pipeline.md) içinde kapıdan önce durur.

!!! warning "Sık yapılan hata"

    - Sensörü dosya adının varlığına bağlamak. `_SUCCESS` erken oluşur, parquet geç gelir. Koşula en az satır sayısı veya beklenen nesne boyutu eklenir.
    - Retry politikasını şema hatasına da uygulamak. Üç deneme üç kez aynı bozuk bölümü yazar. Şema ve eşik hataları deneme listesinden çıkar, doğrudan hatalı duruma düşer.

!!! tip "Bulutta yapmak"

    Yönetilen zamanlayıcı, sensörün bekleme süresini sizin adınıza ölçer ve meta veri tabanını yedekler. Bölüm yolu, checksum ve boş küme reddi görev kodunda kalır. Bulutun dosya olayı (olay bildirimi) bir sensörün yerine geçebilir; olayın gövdesinde boyut ve etag yoksa aynı erken başarı tekrar eder. Bölge ve ücret, sağlayıcının güncel sayfasından okunur.

## Kontrol

- [ ] Boş bir bölüm, eğitim görevini başlatmadan hattı hatalı duruma düşürür.
- [ ] Aynı günün backfill'i satır sayısını artırmaz; bölüm URI'si aynı kalır.
- [ ] Şema hatası yeniden denenmez, ağ zaman aşımı denenir ve deneme sayısı görev tanımında yazılıdır.

## Daha fazlası

- [Airflow görev kavramı](https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/tasks.html)
- [Airflow zaman çizelgeleri](https://airflow.apache.org/docs/apache-airflow/stable/authoring-and-scheduling/cron.html)
