---
title: "Modül 12.10 — Olay yönetimi"
description: "Olay kaydı, hata bütçesi ve suç aramayan bir yazım şablonuyla müdahaleyi kapatır."
tags: [olay, postmortem, butce]
level: ileri
duration: 30 dk
---

# Modül 12.10 — Olay yönetimi

!!! abstract "Bu bölümde"

- Olayın rollerini ve zaman çizelgesini tek kayıtta tutarsınız.
- Hata bütçesinin yayın hızıyla ilişkisini yazarsınız.
- Yazımı suç cümlesi olmadan eylem maddesine bağlarsınız.

## Neden

Geri alma kırk dakika gecikti. Nöbetçi doğru panoyu açtı, önceki sürümün imza adresini sohbette aradı ve yanlış etiketi denedi. Bu arada hata bütçesinin gün payı tükendi. Ertesi gün yazım, nöbetçinin yavaş olduğunu söyledi. Adresin runbook'ta olmaması cümlede yoktu. Bir sonraki olayda başka bir nöbetçi aynı adresi yine aradı.

Olay yönetimi, etki sürerken koordinasyonu ve etki bitince öğrenmeyi ayırır. İlki kısa roller ister. İkincisi, suçu kişide aramayan bir yazımdır. Yazım, zaman çizelgesi, etki, neyin işe yaradığı, neyin yaradığı ve eylem maddelerinden oluşur. Madde sahipsizse yazım bir arşivdir. Hata bütçesi, bu yazımı yayın takvimine bağlar.

## Kavram

Olay açılınca üç rol yazılır. Yürüten, kararı verir. Kayıt tutan, saati ve deneneni yazar. İletişim, durumu ürün ve desteğe tek kanaldan söyler. Roller bir kişide birleşirse kayıt eksik kalır. Küçük ekiplerde kayıt tutan, yürütenin yanındaki ikinci kişidir. Rol adı, sohbet kanalının başlığındadır.

Zaman çizelgesi, duyu, teşhis, hafifletme ve kapanış saatlerini taşır. Saat, log damgasından kopyalanır. Hafıza saati kaymaz. Etki, kaç istek, hangi segment ve hangi iş metriği diye yazılır. Tutar uydurulmaz. Finansın formülü varsa adı anılır, sayı formülden gelir. Bütçe hesabı, SLO penceresindeki kötü dakika veya kötü istek oranıdır.

Yazım şablonu beş başlıktır. Ne oldu. Kullanıcı ne gördü. Nerede yavaş kaldık. Neyi iyi yaptık. Hangi madde tekrarını önler. Madde, bir sahip ve bir doğrulama cümlesi taşır. Doğrulama, bir sonraki tatbikatta runbook adresinin açılması gibi gözlemlenebilir bir iştir. Kişinin adı, maddenin öznesi olmaz. Öznesi, eksik adres, eksik kapı veya eksik eğitimdir.

Hata bütçesi tükenince yayın politikası değişir. Yeni model, bütçe geri gelene kadar kanarya süresini uzatır veya durur. Politika, olay sırasında icat edilmez. Önceden yazılır. Olay, politikayı uygular. Politika yoksa her olay, yayın tartışmasına döner.

Açık olay ile yazım aynı dosyada durabilir ve durum alanıyla ayrılır. Açıkken dosya müdahale notudur. Kapanınca yazımdır. İki araçta iki metin, saatleri çeliştirir. Tek kayıt, olay kimliğiyle alarm ve eğitime bağlanır.

```mermaid
gantt
  title Olay akisi
  dateFormat HH:mm
  axisFormat %H:%M
  section Mudahale
  Tespit :a1, 09:00, 15m
  Sinirla :a2, after a1, 20m
  GeriAl :a3, after a2, 15m
  Yazi :a4, after a3, 40m
```

Nasıl okunur? Çubuk soldan sağa zamanı gösterir. Tespit, sınırlama ve geri alma müdahaledir. Yazı, etki kapandıktan sonra başlar ve eylem maddesine gider.

![Olay sırasında açılan pano kutuları](../assets/svg/s12-2-grafana.svg)

*Şekil. Pano, runbook adresiyle birlikte olay kaydının ilk dakikasını kısaltır.*

## Uygulama

Yerel fonksiyon, yazım maddesinin sahip ve doğrulama taşımadan kapanmasını reddeder. Kubernetes nesnesi olayın rol alanlarını tutar. Bulut kaydı, bütçe politikasının adını yazar. Sayısal bütçe eşiği, SLO belgesinden gelir. Bu sayfa yüzde uydurmaz. Sürüm pinlerini kursun sürüm tablosundan alın.

=== "Yerel"

    ```python
    def yazi_kapanir(maddeler: list[dict]) -> bool:
        if not maddeler:
            return False
        for madde in maddeler:
            if not madde.get("sahip") or not madde.get("dogrulama"):
                return False
        return True


    if __name__ == "__main__":
        assert yazi_kapanir([{"sahip": "platform", "dogrulama": "adres acilir"}])
        assert not yazi_kapanir([{"sahip": "platform"}])
    ```

=== "Kubernetes"

    ```yaml
    apiVersion: v1
    kind: ConfigMap
    metadata:
      name: olay-12
      namespace: ml-prod
    data:
      durum: acik
      yuruten: nobet
      kayit: ikinci
      iletisim: destek
    ```

=== "Bulut"

    ```yaml
    butce:
      politika: kanarya_uzar
      yazim:
        - ne_oldu
        - etki
        - yavas_kalan
        - iyi_yapilan
        - madde
      suc_cumlesi: yok
    ```


!!! warning "Sık yapılan hata"

- Yazımı bir kişinin yavaşlığına bağlamak. Madde, eksik adresi ve eksik kapıyı hedefler.
- Hafifletme saatini ertesi gün hatırdan yazmak. Saat, log damgasından kopyalanır.

!!! tip "Bulutta yapmak"

Yönetilen olay aracında şablonu depodaki başlıklarla aynı tutun. Araç alanları değişirse dışa aktarım, beş başlığı kaybetmesin. Olay kimliği, alarm notundaki kimlikle aynı olsun.

## Kontrol

- [ ] Üç rolü ve beş yazım başlığını bir kayda koydum.
- [ ] Her maddeye sahip ve gözlemlenebilir doğrulama yazdım.
- [ ] Bütçe tükenince uygulanacak yayın politikasını önceden adlandırdım.

## Daha fazlası

- [Postmortem kültürü](https://sre.google/sre-book/postmortem-culture/)
- [SLO alarmı](https://sre.google/workbook/alerting-on-slos/)
- [Alarm tasarımı](alarm.md)
- [Aksiyon](aksiyon.md)
