---
title: "Modül 08.1 — Model Registry"
description: "Sürüm, champion ve challenger alias'ı ile onaylı model kaydını tanımlar."
tags: ["registry", "alias", "champion"]
level: orta
duration: "25 dk"
---

# Modül 08.1 — Model Registry

!!! abstract "Bu bölümde"

    - Alias ile sürüm numarasının serviste nasıl ayrıldığını görürsünüz.
    - Onay akışının kimde durduğunu kayda yazarsınız.
    - Eski aşama alanını yeni terfide kullanmamayı bir örnekle sabitlersiniz.

## Neden

İki model aynı gün kaydolur. Birinin AUC'si yüksektir, diğerinin gecikmesi düşüktür. Biri Stage aşamasına, diğeri Production aşamasına çekilir. Servis Production yazan son kaydı alır. Aşama, yarışmayı ve geri almayı aynı alana sıkıştırır. Önceki prod sürümün aşaması Archived olunca numarası unutulur. Gece geri alma, arşivden doğru numarayı aramakla geçer.

Alias bu sıkışmayı açar. `challenger` yarışan numarayı, `champion` servisin numarayı gösterir. İkisi aynı anda durabilir. Onay, challenger'dan champion'a geçen bir kayıttır: kim, hangi metrik, hangi saat. Aşama alanı eski satırlarda görünebilir. Yeni hat onu güncellemez.

## Kavram

Sürüm, değiştirilemez bir kayıttır. İçinde artefakt URI'si, format, kod kimliği, veri kimliği ve metrik özeti vardır. Sürüm silinerek geri alınmaz. Geri alma, alias'ın gösterdiği numarayı değiştirir. Numara monoton artar. Aynı eğitimi ikinci kez kaydetmek yeni numara açabilir; idempotent hat, aynı çalıştırma kimliği için mevcut numarayı döndürür.

Onay akışı iki kapıdır. Otomatik kapı metrik, dilim ve gecikme eşiklerini geçerse alias `challenger` olur. İnsan onayı, champion hareketinden önce bir kimlik bırakır. Kimlik, bot kullanıcısı olamaz. Acil geri almada da kimlik durur: hangi nöbetçi, hangi sürümden hangi sürüme. Bu akış [terfi kapıları](promotion.md) sayfasında eşiklere ayrılır, [rollback](rollback.md) sayfasında ters yöne çevrilir.

Registry ürünleri bu kavramı farklı API ile yazar. MLflow `set_registered_model_alias` kullanır. Bulut kayıtları kendi kaynak adlarını kullanır. Kavram aynıdır: servis ad çözer, numara arşivde kalır, onay bir olaydır. ORAS ile OCI registry'ye konan model de bir sürümdür. Alias orada bir etiket olabilir, yeter ki etiket hareketinin geçmişi okunsun. `latest` geçmişi siler. `champion` geçmişi tutar.

```mermaid
stateDiagram-v2
  state "Aday" as aday
  state "Challenger" as challenger
  state "Champion" as champion
  state "Arşiv" as arsiv
  [*] --> aday
  aday --> challenger: "otomatik kapı geçti"
  challenger --> champion: "insan onayladı"
  challenger --> arsiv: "kapı veya onay kaldı"
  champion --> arsiv: "alias başka sürüme geçti"
```

Nasıl okunur? Aday önce challenger olur. Champion'a tek ok insan onayındadır. Onay kalırsa veya yeni bir champion gelirse eski numara arşiv durumunda durur, bayt silinmez.

![Kaydın yanında duran Model Card bölümleri](../assets/svg/s08-2-model-card.svg)

*Şekil. Kart, alias hareketinin gerekçesini insan cümlesiyle taşır.*

## Uygulama

Sözlük, alias adını sürüm numarasına bağlar. Champion değişince önceki numara `onceki` anahtarında kalır. Servis yalnızca `champion` okur.

```python
def alias_guncelle(kayit: dict, alias: str, surum: str, onaylayan: str) -> dict:
    if alias == "champion" and not onaylayan:
        raise ValueError("champion onaysiz hareket etmez")
    onceki = kayit.get(alias)
    kayit[alias] = surum
    kayit["onceki_" + alias] = onceki
    kayit["onaylayan"] = onaylayan
    return kayit
```

Boş `onaylayan` ile champion çağrısı `ValueError` verir. Challenger, onaylayan boş olsa da otomatik kapı kimliğiyle güncellenebilir. Dönüşte `onceki_champion` doluysa rollback o numaraya döner. Aşama alanı bu fonksiyonda yoktur.

!!! warning "Sık yapılan hata"

    - Servisin sürüm numarasını konfigürasyona gömmek. Numara her eğitimde değişir. Servis alias çözer, numara registry'de kalır.
    - Champion'ı otomatik işin hizmet hesabıyla taşımak. Otomatik iş challenger'a kadar gider. Champion satırında insan kimliği vardır.

!!! tip "Bulutta yapmak"

    Yönetilen model kaydı alias veya eşdeğer bir etiket sunuyorsa servis o etiketi okur. Sunmuyorsa MLflow kaydı kaynak olarak kalır, bulut yalnızca imajı barındırır. İki kaydı birden champion ilan etmek, gece hangi numaranın prod olduğunu belirsiz kılar. Tek kaynak seçin, diğerini ayna yapın.

## Kontrol

- [ ] Servis konfigürasyonunda sürüm numarası yoktur, `champion` alias'ı vardır.
- [ ] Champion güncellemesinin olayında onaylayan kimliği yazılıdır.
- [ ] Önceki champion numarası silinmeden `onceki_champion` alanında durur.

## Daha fazlası

- [MLflow alias belgesi](https://mlflow.org/docs/latest/ml/model-registry/)
- [OCI artefaktları için ORAS](https://oras.land/docs/)
