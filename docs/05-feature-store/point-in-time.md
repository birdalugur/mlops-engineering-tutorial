---
title: "Modül 05.2 — Point-in-time ve skew"
description: "Eğitim birleştirmesini olay anına kilitler ve servisle ayrışan pencereyi skew olarak yakalar."
tags: [point-in-time, skew, join]
level: orta
duration: "30 dk"
---

# Modül 05.2 — Point-in-time ve skew

!!! abstract "Bu bölümde"

    - Gelecekteki bir özellik güncellemesinin AUC'yi nasıl şişirdiğini bir zaman çizelgesinde görürsünüz.
    - Point-in-time birleştirmenin 'olay anından sonra satır yok' kuralını uygularsınız.
    - Eğitim ile servis penceresi ayrışınca testi kırmızı yaparsınız.

## Neden

Eğitim kümesi, müşterinin pazartesi sabahı skoruna çarşamba güncellenen bakiyeyi yapıştırır. Model, haftanın ilerleyen gününü görmüş olur. AUC laboratuvarda sıçrar. Servis pazartesi sabahı çarşamba bakiyesini bilemez ve skor çöker. Sızıntı, bölme tarihinden değil, birleştirme anından gelmiştir.

Point-in-time birleştirme, her eğitim satırı için özellik zamanı olay zamanından küçük veya eşit olan son satırı seçer. Sonraki satır yok hükmündedir. Aynı tanım serviste de olay anının 'şimdi'sine kadar olan değeri okur. İki okuma aynı eşitsizliği kullanır. Eşitsizlik bozulursa buna training-serving skew denir.

## Kavram

Birleştirme anahtarı varlık ve zamandır. Yalnız varlık anahtarı, o varlığın en yeni satırını getirir. En yeni satır, eğitim örneğinin geleceği olabilir. Zaman koşulu, en yeni satırı 'olay anına kadarki en yeni' yapar. Bu koşul SQL'de de, depo çağrısında da açıktır.

Özellik satırının kendi zamanı ile olayın zamanı ayrı sütunlardır. İkisini aynı sanmak, gece yazılan toplu özelliği bütün günün olaylarına yapıştırır. Toplu özellik kullanılacaksa, onun geçerlilik aralığı yazılır. Aralık, olay anını içermiyorsa satır eşleşmez ve boş kalır. Boşluk, yanlış bir geleceğe tercih edilir.

Skew, iki yüzeyin aynı eşitsizliği uygulamamasıdır. Eğitim doğru birleştirir, servis son değeri okur ama son değer başka penceredendir. Ya da eğitim günlük toplam kullanır, servis saatlik. Adlar özdeştir. Test, aynı varlık ve aynı an için iki yüzeyin sayısını karşılaştırır. Tolerans dışındaki fark, model yarışından önce düzeltilir.

Gecikmeli olay, birleştirmenin düşmanıdır. Özellik, olaydan sonra depoya düşmüşse eğitim onu görmemeli, servis de o anda görmemiş olmalıdır. Sonradan gelen düzeltme yeni bir sürüm olur, eski eğitim satırını sessizce değiştirmez. Dürüstlük, o an bilinen dünyayı tekrar etmektir.

```mermaid
sequenceDiagram
  participant Olay as "Olay anı"
  participant Ozellik as "Özellik satırları"
  participant Egitim as "Eğitim kümesi"
  participant Servis as "Servis"
  Olay->>Ozellik: "zamanı küçük eşit olan son satır"
  Ozellik-->>Egitim: "o anki değer"
  Olay->>Servis: "şimdi bilinen değer"
  Servis-->>Olay: "aynı tanım"
```

**Nasıl okunur?** Olay, özellik satırlarından yalnız kendi zamanına kadar olan son kaydı ister. Eğitim kümesi bu değeri alır. Servis, istek anında bilinen değeri aynı tanımla okur. İki okuma aynı eşitsizliği kullanır.

![Point-in-time birleştirme](../assets/svg/s05-1-point-in-time.svg)

*Şekil. Doğru birleştirme olay anının solunda kalır; sağdaki güncelleme eğitim satırına girmez.*

![Skew noktaları](../assets/svg/s05-2-skew.svg)

*Şekil. Skew, tanımın eğitim kopyası ile servis kopyasının ayrıldığı yerde oluşur.*


Bölme tarihi bu birleştirmeyi tamamlar: [bölme](../04-veri/bolme.md). Depodaki çağrının adı [Feast](feast.md) sayfasında `get_historical_features` olarak geçer. Skew testi, laboratuvarın kapanış koşullarından biridir: [lab](lab.md).

## Uygulama

Fonksiyon, olay anından sonraki özelliği eleyip en son uygun satırı seçer. Uygun satır yoksa boş döner.

=== "Yerel"

    ```python
    def noktada_deger(satirlar: list[tuple[int, float]], olay_ani: int) -> float | None:
        uygun = [deger for an, deger in satirlar if an <= olay_ani]
        if not uygun:
            return None
        son_an = max(an for an, _ in satirlar if an <= olay_ani)
        for an, deger in satirlar:
            if an == son_an:
                return deger
        return None
    ```

=== "Test"

    ```python
    def skew_var(egitim: float, servis: float, tolerans: float = 1e-6) -> bool:
        return abs(egitim - servis) > tolerans
    ```

Test, aynı `musteri_id` ve aynı an için iki sayıyı karşılaştırır. `skew_var` doğruysa model araması başlamaz. `noktada_deger` içindeki `an <= olay_ani` koşulu, çizimdeki sol tarafın kod halidir.

!!! warning "Sık yapılan hata"

    Varlık anahtarıyla en yeni özelliği yapıştırmak, eğitim satırına olaydan sonraki güncellemeyi sokar.

    Eğitimde saatlik pencere, serviste günlük toplam kullanıp ikisine de aynı adı vermek, skew testini anlamsız bir karşılaştırmaya çevirir.

!!! tip "Bulutta yapmak"

    Ambar sorgusu da aynı eşitsizliği taşır. 'Son satır' görünümü eğitim kümesi için kullanılmaz. Uzak özellik deposunun geçmiş çağrısı, olay zamanı sütununu zorunlu parametre yapar. Parametre yoksa iş, yerel fonksiyondaki gibi açılmaz.

## Kontrol

Aşağıdaki maddeler, bu sayfanın tamamlandığını gösteren gözlemlerdir.

- [ ] Birleştirme koşulu özellik zamanını olay zamanının sağına bırakmıyor.
- [ ] Aynı varlık ve aynı an için eğitim ile servis değeri tolerans içinde.
- [ ] Geç gelen düzeltme eski eğitim satırını sessizce değiştirmiyor.

## Daha fazlası

- [Feast point-in-time](https://docs.feast.dev/getting-started/concepts/point-in-time-joins)
- [Sistem tasarımı notları](https://huyenchip.com/machine-learning-systems-design/design-a-machine-learning-system.html)
