---
title: "Modül 05 — Kontrol listesi"
description: "Modülün bittiğini, aynı tanımın eğitimde ve serviste skew testini geçmesiyle kabul eder."
tags: [kontrol, feature-store, skew]
level: orta
duration: "15 dk"
---

# Modül 05 — Kontrol listesi

!!! abstract "Bu bölümde"

    - Tamamlanmayı, iki yüzeyin aynı sayıyı vermesiyle tanımlarsınız.
    - Tanım, zaman kuralı, sahip ve sürüm maddelerini tek listede birleştirirsiniz.
    - Kırmızı maddeyi Feast laboratuvarına geri bağlarsınız.

## Neden

Depo kuruldu diye modül kapanmış sayılır. Eğitim hâlâ kendi SQL'ini, servis hâlâ başka bir pencereyi okuyordur. Kayıt vardır, paylaşım yoktur. Kontrol listesi kurulu süreci değil, aynı tanım kimliğini ve skew testinin yeşilini arar.

Kapanış cümlesi şudur. Aynı özellik tanımı hem eğitimde hem çevrimiçi serviste kullanılır ve skew testi geçer. Depo açılmadıysa, bu cümle paylaşılan fonksiyonun testi için de geçerlidir.

Yeşil bir çevrimiçi uç, geçmiş birleştirmeyi kanıtlamaz. Kanıt, aynı müşteri ve aynı olay anı için iki sayının tolerans içinde olması ve sürüm dizesinin ikisinde de yazılmasıdır. Sürüm yoksa eşitlik tesadüf olabilir. Not, bir sonraki kişinin aynı FeatureView ile aynı anı yeniden okuyacağı kadar somut durur.

## Kavram

Gözlem, iki sayının ve bir kimliğin dosyada durmasıdır. Kimlik, FeatureView sürümüdür. Sayılar, aynı varlık ve aynı an için geçmiş ve çevrimiçi okumadır. Tolerans dışındaki fark, maddeyi kırmızı yapar.

Sahip ve tazelik yoksa kimlik eksiktir. Zaman koşulu yoksa yeşil sayı tesadüf olabilir. Akış kullanılıyorsa geç olay eşiği de maddedir. Gömme kullanılıyorsa koleksiyon adı sürüm taşır. Kullanılmıyorsa o madde 'yok' diye yazılır, sessizce atlanmaz.

Kırmızı madde [lab](lab.md) komutunun yeniden çalıştırılmasıdır. Yeni bir ürün eklemek maddeyi kapatmaz. Karar kaydı depo açmamayı söylüyorsa laboratuvar, paylaşılan fonksiyonun birim testine döner ve bu dönüş kayıtlıdır.

Kapanış notu üç dize taşır: özellik sürümü, geçmiş değer, çevrimiçi değer. Üçü, sonraki deney modülünün parametrelerine aynen gider.

```mermaid
gantt
  title Modul 05 kapanis sirasi
  dateFormat YYYY-MM-DD
  section Kapilar
  Tanim kaydi :a1, 2026-12-01, 1d
  Gecmis okuma :a2, 2026-12-02, 1d
  Cevrimici okuma :a3, 2026-12-03, 1d
  Skew testi :a4, 2026-12-04, 1d
```

**Nasıl okunur?** Şerit tanım kaydından geçmiş okumaya, oradan çevrimiçi okumaya ve skew testine gider. Test, soldaki kimlik yazılmadan anlamlı değildir.

![Modül 05 kapak görseli](../assets/svg/s05-banner.svg)

*Şekil. Kontrol listesi, kapaktaki iki okuma yüzeyini tek bir skew testinde buluşturur.*


Ölçüm [lab](lab.md) dosyasındadır. Kurallar [point-in-time](point-in-time.md), [kavram](kavram.md) ve [sahiplik](sahiplik.md) sayfalarına döner. Deney parametresinin yeri [deney takibi](../06-deney-takibi/lineage.md) modülündedir.

## Uygulama

Kapanış, sürüm boşsa veya iki değer ayrışmışsa reddeder.

=== "Yerel"

    ```python
    def modul_bitti(surum: str, gecmis: float, cevrimici: float) -> bool:
        if not surum or "@" not in surum:
            return False
        return abs(gecmis - cevrimici) <= 1e-6
    ```

=== "Komut"

    ```bash
    feast -c labs/05-feast feature-views list
    python labs/05-feast/oku.py --musteri m-1
    ```

`modul_bitti` yanlışsa laboratuvar komutları tekrarlanır. `feature-views list` çıktısında sahip ve ad görünmelidir. Komutlar repo kökünden çalışır.

!!! warning "Sık yapılan hata"

    Yalnız çevrimiçi ucun 200 dönmesini tamamlanma saymak, geçmiş birleştirmeyi ölçmeden modülü kapatır.

    Sürüm dizesi olmadan iki sayıyı eşitlemek, yarın hangi tanımın eşitlendiğini kaybeder.

!!! tip "Bulutta yapmak"

    Aynı üç dize uzak bir materyalizasyon işinin günlüğünde de aranır. Yönetilen depo, sürümü loglamıyorsa kapanış notu eksik kalır. Not, panonun yeşilinden önce gelir.

## Kontrol

Modül, aşağıdaki maddelerin hepsi gözlemlenince tamamlanmış sayılır.

- [ ] Eğitim ve servis aynı özellik sürüm dizesini yazıyor.
- [ ] Geçmiş okuma olay anından sonraki satırı almıyor.
- [ ] Çevrimiçi değer ile geçmiş değer tolerans içinde.
- [ ] Sahip, tazelik ve emeklilik kuralı kayıtta duruyor.

## Daha fazlası

- [Feast belgesi](https://docs.feast.dev/)
- [MLflow belgesi](https://mlflow.org/docs/latest/)
