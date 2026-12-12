---
title: "Modül 05.7 — Sahiplik ve lineage"
description: "Özelliğin sahibini, sürümünü ve hangi deneye girdiğini tek bir iz üzerinde tutar."
tags: [sahiplik, lineage, mlflow]
level: orta
duration: "25 dk"
---

# Modül 05.7 — Sahiplik ve lineage

!!! abstract "Bu bölümde"

    - Sahipsiz bir özelliğin kırıldığında neden haftalarca yaşadığını görürsünüz.
    - Sahip, kalite kuralı ve deney kaydı arasındaki bağı yazarsınız.
    - Feast tanımı ile MLflow çalıştırmasını aynı sürüm dizesiyle eşlersiniz.

## Neden

`tutar_ort` bir gün NaN döner. Model ekibi veri ekibini, veri ekibi başka bir modeli işaret eder. Kayıtta sahip alanı boştur. Özellik üç serviste kullanılmaktadır ve kimse emeklilik tarihi koymamıştır. Kırık tanım, paylaşımın bedelini sahipsiz bırakır.

Sahiplik, Feature Store kaydının zorunlu alanıdır. Sahip, kalite olayı açıldığında aranacak takımdır. Lineage (köken izi), bu özelliğin hangi veri sürümünden çıkıp hangi deney çalıştırmasına girdiğini söyler. Aralık 2026 çizgisinde Feast 0.69.0 tanımı ile MLflow 3.18.1 çalıştırması aynı dizeyi taşır. Pin [sürüm tablosundadır](../ek/surum-tablosu.md).

## Kavram

Sahip, kodu yazan kişi değil, kural kırıldığında yanıt veren takımdır. Takım adı, nöbet rotasıyla değişmeyen bir kimliktir. Kişi adı altı ayda eskır. Kayıt, takımı yazar. Bir özelliğin iki sahibi varsa, kırıcı değişiklik kimin onayıyla çıkacağı da yazılır.

Yaşam döngüsü taslak, yayında ve emekli hallerinden geçer. Yayında olan tanım tüketiciye açıktır. Emekli tanım yeni modele açılmaz, eski model ilan edilen süre boyunca okuyabilir. Süre bitince çevrimiçi anahtar silinir. Silme, sahibin işidir. Paylaşılan özellik, tüketicisi varken emekliye ayrılmaz.

Köken üç kimlik ister: veri sürümü, özellik sürümü, deney çalıştırması. Biri boşsa skorun özelliği 'bir tablodan geldi' düzeyinde kalır. Feast kayıt kimliği, MLflow parametresine yazılır. Böylece model sayfasından tanım dosyasına gidilir. Ters yönde, tanımın hangi modelleri etkilediği tüketiciler listesidir.

Kalite kuralı sahibin sözleşmesidir. Boşluk oranı ve tazelik eşiği kayıtta durur. İhlal, sahibin kuyruğuna düşer. Model ekibi skoru, açık ihlal varken yorumlamaz. Bu, veri sözleşmesinin özellik ölçeğindeki halidir.

```mermaid
stateDiagram-v2
  [*] --> Taslak
  Taslak --> Yayinda: "sahip ve kural var"
  Yayinda --> Emekli: "tüketici kalmadı"
  Emekli --> [*]
```

**Nasıl okunur?** Taslak, sahip ve kalite kuralı yazılınca yayına geçer. Tüketici varken emeklilik olmaz. Tüketici kalmayınca tanım emekliye ayrılır ve süre sonunda çevrimiçi anahtar silinir.

![Özellik yaşam döngüsü](../assets/svg/s05-3-feature-yasam.svg)

*Şekil. Yaşam döngüsü taslaktan yayına, oradan emekliliğe gider; her halde sahip yazılıdır.*


Veri sözleşmesindeki sahip alanı [sözleşmeler](../04-veri/sozlesmeler.md) sayfasından gelir. Deney tarafının kaydı [lineage](../06-deney-takibi/lineage.md) bölümündedir. MLflow 3.18.1 çalıştırması özellik sürümünü parametre olarak alır.

## Uygulama

Yayın kapısı, sahip veya kural boşsa tanımı açmaz. Deney parametresi, kayıt kimliğini taşır.

=== "Yerel"

    ```python
    def yayina_hazir(sahip: str, kural: str, tuketici: int, emekli: bool) -> bool:
        if emekli and tuketici > 0:
            return False
        return bool(sahip) and bool(kural)
    ```

=== "Kayıt"

    ```yaml
    feature: tutar_ort@4
    sahip: odeme-ml
    durum: yayinda
    kural: bosluk-orani<=0.01
    mlflow:
      parametre: feature_surumu
      deger: tutar_ort@4
    ```

`yayina_hazir` yanlışsa `feast apply` karşılığı kapı kapanır. Deney çalıştırması `feature_surumu=tutar_ort@4` yazmadan model dosyasını bağlamaz. Aynı dize iki sistemde de aranabilir.

!!! warning "Sık yapılan hata"

    Sahip alanına kişi adı yazmak, kişi takımdan ayrılınca özelliği sahipsiz bırakır.

    Özellik sürümünü deney parametresine koymadan model karşılaştırmak, hangi tanımın skoru taşıdığını gizler.

!!! tip "Bulutta yapmak"

    Katalog, sahip takımını dizin hizmetindeki grupla eşler. Eşleme yoksa katalogdaki serbest metin, kayıttaki `sahip` alanının yerine geçmez. Deney sunucusu yönetilen de olsa parametre adı değişmez.

## Kontrol

Aşağıdaki maddeler, bu sayfanın tamamlandığını gösteren gözlemlerdir.

- [ ] Her yayındaki özellikte takım sahibi ve kalite kuralı var.
- [ ] Tüketicisi olan tanım emekliye ayrılmıyor.
- [ ] Deney çalıştırması özellik sürümünü parametre olarak yazıyor.

## Daha fazlası

- [Feast belgesi](https://docs.feast.dev/)
- [MLflow belgesi](https://mlflow.org/docs/latest/)
