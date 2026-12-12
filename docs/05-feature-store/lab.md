---
title: "Modül 05 — Lab"
description: "Feast ile geçmiş birleştirmeyi ve çevrimiçi okumayı aynı FeatureView üzerinde doğrular."
tags: [lab, feast, redis]
level: orta
duration: "45 dk"
---

# Modül 05 — Lab

!!! abstract "Bu bölümde"

    - Aynı varlığın eğitim değerinin, olay anından sonraki satırı içermediğini ilan edersiniz.
    - Repo kökünden Feast uygulamasını, materyalizasyonu ve iki okumayı çalıştırırsınız.
    - Çevrimiçi değer ile geçmiş değer toleransın içindeyse laboratuvarı kapatırsınız.

## Neden

Kavram sayfaları iki yüzeyi anlattı. Laboratuvar onları tek FeatureView üzerinde ölçer. Geçmiş okuma, bilerek geleceğe konmuş bir satırı eğitime sokmamalıdır. Materyalizasyondan sonra çevrimiçi okuma, aynı an için aynı sayıyı vermelidir. Biri şaşarsa model koduna geçilmez.

Bulut hesabı gerekmez. Çevrimdışı yüzey dosya, çevrimiçi yüzey yerel Redis uyumlu bir süreçtir. Sürüm Feast 0.69.0 çizgisidir ve [sürüm tablosundan](../ek/surum-tablosu.md) okunur. Komutlar repo kökünden çalışır.

## Kavram

İlk gözlem, `get_historical_features` çıktısında gelecekteki tutarın olmamasıdır. İkinci gözlem, `materialize` sonrası `get_online_features` değerinin aynı tanımdan gelmesidir. Üçüncü gözlem, iki sayının tolerans içinde olmasıdır. Üçü de küçük bir tabloyla sınanır.

Tablo iki satır taşır. Biri olay anından önce, biri sonradır. Doğru birleştirme birincisini seçer. Test bu seçimi sabit bir müşteri kimliğiyle kilitler. Kimlik, laboratuvar notuna yazılır.

Uygula komutu kaydı günceller. Materyalizasyon bir zaman aralığı alır. Aralık yazılmazsa koşu belirsizdir. Aralık, testteki olay anını kapsar ve sonraki satırın zamanını çevrimiçi tazelik dışında bırakabilir. Bırakmanın kendisi de bir gözlemdir.

Servis örneği, çevrimiçi sözlüğü okur ve skor üretmez. Skor, sonraki modüllerin işidir. Bu laboratuvarın çıktısı özellik değeridir. Değer, deney kaydına parametre olarak da düşer: özellik sürümü ve okunan sayı.

```mermaid
sequenceDiagram
  participant Kisi as "Kişi"
  participant Feast as "Kayıt"
  participant Gecmis as "Geçmiş okuma"
  participant Online as "Çevrimiçi okuma"
  Kisi->>Feast: "apply"
  Kisi->>Gecmis: "olay anı"
  Gecmis-->>Kisi: "gelecek satır yok"
  Kisi->>Online: "materialize ve oku"
  Online-->>Kisi: "aynı sayı"
```

**Nasıl okunur?** Kişi önce kaydı uygular, sonra geçmiş okumanın gelecekteki satırı dışarıda bıraktığını görür. Materyalizasyon ve çevrimiçi okuma aynı sayıyı döndürünce laboratuvar kapanır.

![Point-in-time birleştirme](../assets/svg/s05-1-point-in-time.svg)

*Şekil. Laboratuvar, çizimdeki sağdaki güncellemenin eğitim satırına girmediğini ölçer.*


Ağaç GitHub üzerindedir: [labs/05-feast](https://github.com/birdalugur/mlops-engineering-tutorial/tree/main/labs/05-feast). Tanım [Feast](feast.md), kural [point-in-time](point-in-time.md) sayfasındadır. Karşılaştırma fonksiyonu oradaki `skew_var` ile aynı toleransı kullanır.

## Uygulama

Önce iddia: geçmiş değer 10, gelecekteki 99 eğitime girmez, çevrimiçi okuma 10 döner.

=== "Yerel"

    ```bash
    docker compose -f labs/05-feast/compose.yaml up -d
    cd labs/05-feast && feast apply && cd -
    feast -c labs/05-feast materialize-incremental "$(date -u +%Y-%m-%dT%H:%M:%S)"
    python labs/05-feast/oku.py --musteri m-1
    ```

=== "Gözlem"

    ```python
    def laboratuvar_gecti(gecmis: float, cevrimici: float) -> bool:
        if gecmis == 99:
            return False
        return abs(gecmis - cevrimici) <= 1e-6
    ```

Beklenen gözlem: `laboratuvar_gecti(10, 10)` doğrudur. `99` görürseniz birleştirme en yeni satırı almıştır. Komutlar repo kökünden çalışır. `feast` sürümü 0.69.0 satırındadır. Tarih damgası, depodaki örnek olayın zamanına göre laboratuvar dosyasında sabitse onu kullanın, `date` çıktısı örnekten ileri ise gelecekteki satırı içeri alabilir.

!!! warning "Sık yapılan hata"

    Materyalizasyon aralığını yazmadan 'şimdi' ile çalıştırmak, testin hangi anı ölçtüğünü belirsiz bırakır.

    Gelecekteki satır içeri girdiyse modeli değiştirmeye başlamak, skew dururken algoritma aramaktır.

!!! tip "Bulutta yapmak"

    Laboratuvar yerel dosya ve yerel Redis ile biter. Aynı `feast apply` dosyası, uzak depo adresleri ortamdan gelince de geçerlidir. Uzak adres bu sayfanın ön koşulu değildir.

## Kontrol

Laboratuvar, aşağıdaki gözlemler kayda geçince tamamdır.

- [ ] Geçmiş okuma, olay anından sonraki değeri döndürmüyor.
- [ ] Çevrimiçi okuma aynı müşteri için aynı sayıyı veriyor.
- [ ] Özellik sürümü komut çıktısında veya deney parametresinde yazıyor.

## Daha fazlası

- [Feast belgesi](https://docs.feast.dev/)
- [Feast kavramları](https://docs.feast.dev/getting-started/concepts)
