---
title: "Modül 12.7 — İş metriği"
description: "Onay, zarar ve gelir gibi iş sonucunu model değeri ve deney sonucuyla izler."
tags: [is-metrigi, deger, deney]
level: ileri
duration: 25 dk
---

# Modül 12.7 — İş metriği

!!! abstract "Bu bölümde"

- İş metriğini servis yeşilinden ve model skorundan ayırırsınız.
- Model değerini bir karşı olgu cümlesiyle yazarsınız.
- Deney sonucunu izleme panosuna tek bir karar olarak bağlarsınız.

## Neden

Skor servisi haftalarca hedefin altında gecikmeyle döndü ve çevrimdışı AUC yerinde durdu. Finans, aynı haftalarda onaylanan kredinin beklenen getirisinin düştüğünü yazdı. Model ekibi AUC'ye bakıp değişiklik olmadığını söyledi. Getiri, eşik ve karışım değişmişti. Hacmin büyüdüğü yeni segmentte model, eski segmente göre daha zayıf sıralıyordu. Ortalama AUC bunu örtüyordu. İş metriği örtmedi.

İş metriği, modelin kuruluş için ürettiği sonuçtur. Onay oranı, zarar tutarı, iptal, dönüşüm ve birim maliyet bu sınıftadır. AUC ve doğruluk, bu sonucun vekilleridir. Vekil yerinde dururken sonuç bozulabilir. Çünkü eşik, trafik karışımı ve maliyet değişir. İzleme piramidinin tepesi bu sonucu okur. Tepenin geç gelmesi, alt katmanların boş kalması için gerekçe değildir.

## Kavram

Model değeri, modelin yokluğunda veya bir önceki modelde oluşacak sonuçla farktır. Fark, bir deneyden veya dikkatle yazılmış bir karşı olgudan okunur. Karşı olgu, herkese aynı kararı vermek veya basit bir kural kullanmaktır. Cümle yazılmazsa değer, bir slayt sıfatı olarak kalır. Cümle, pencere, segment ve sahip taşır.

Deney sonucu, gölge, kanarya veya ayrılmış testten gelir. İzleme, deneyin bitiş kararını saklar. Karar, kazandı, kaybetti veya belirsiz diye üç değerden biridir. Belirsiz, örneklem yetmedi demektir ve eşik değiştirmek için kullanılmaz. Kazandı, yeni eşiğin iş metriği tanımıyla birlikte kayda geçer. Kaybetti, geri almayı başlatır. Pano, üç değeri renk diye değil metin diye gösterir.

İş metriği gecikir ve gürültülüdür. Bu yüzden alarm eşiği, servis gecikmesinden daha geniş bir pencere kullanır. Günlük gürültü için sayfa açılmaz. Haftalık sapma, inceleme açar. Sapmanın sahibi ürün ve model arasında yazılıdır. İkisi birden sahip olursa kimse aranmaz. Tek sahip, diğerini danışman diye çağırır.

Segment kırılımı, ortalama iş metriğinin de bir dilimi gizlemesini önler. Yeni kampanya segmenti ayrı bir seridir. Seri sayısı az tutulur. Segment sözlüğü, ürünün kendi adlarıyla yazılır. Modelin iç kümesi, ürün diline çevrilmeden panoya konmaz.

Değer hesabı bir muhasebe kaydı değildir. Bu sayfa tutar uydurmaz. Hesap, finansın tanımladığı formülle yapılır ve formülün adı rapordadır. Formül değişince eski pencere eski formülle okunur.

```mermaid
flowchart LR
  A["Segment sonucu"] --> B["İş metriği"]
  C["Deney kararı"] --> B
  B --> D["İnceleme"]
  D --> E["Eşik veya geri alma"]
```

Nasıl okunur? Segment sonucu ve deney kararı aynı iş metriğinde buluşur. İnceleme, eşiği veya geri almayı seçer. Ortalama AUC bu akışta karar kutusu değildir.

![Tepesinde iş metriği duran izleme piramidi](../assets/svg/s12-4-izleme-piramidi.svg)

*Şekil. İş metriği en geç gelen ve en değerli sinyaldir.*

## Uygulama

Yerel fonksiyon, segment sonuçlarını ayrı tutar ve ortalamanın zayıf segmenti gizlemesini test eder. Kubernetes kaydı segment sözlüğünü bir nesnede tutar. Bulut kaydı, değer cümlesinin alanlarını yazar. Tutar alanı yoktur. Sürüm pinlerini kursun sürüm tablosundan alın.

=== "Yerel"

    ```python
    def zayif_segment(satirlar: list[tuple[str, float]], taban: float) -> list[str]:
        return [ad for ad, deger in satirlar if deger < taban]


    if __name__ == "__main__":
        satir = [("eski", 0.12), ("kampanya", 0.03)]
        assert zayif_segment(satir, 0.08) == ["kampanya"]
    ```

=== "Kubernetes"

    ```yaml
    apiVersion: v1
    kind: ConfigMap
    metadata:
      name: is-segment
      namespace: ml-prod
    data:
      segmentler: |
        eski
        kampanya
    ```

=== "Bulut"

    ```yaml
    deger:
      karsi_olgu: basit_kural
      pencere: haftalik
      sahip: urun
      tutar_yok: true
      karar:
        - kazandi
        - kaybetti
        - belirsiz
    ```


!!! warning "Sık yapılan hata"

- AUC yerinde diye iş sonucunun da yerinde olduğunu söylemek. Eşik ve karışım sonucu değiştirir.
- Belirsiz deneyi, eşik yükseltmek için kazandı diye okumak. Belirsiz, örneklemin yetmediğidir.

!!! tip "Bulutta yapmak"

Yönetilen deney hizmetinde bitiş kararını depodaki bir dosyaya da yazın. Konsoldaki rozet, hizmet değişince kaybolur. Dosya, pencere ve segment listesini taşır. Pano o dosyanın adresini gösterir.

## Kontrol

- [ ] İş metriği için sahip, pencere ve segment listesi yazdım.
- [ ] Değer cümlesini bir karşı olgu ile kurdum.
- [ ] Deney kararını üç değerle sınırladım.

## Daha fazlası

- [SLO alarmı](https://sre.google/workbook/alerting-on-slos/)
- [Google SRE: Monitoring](https://sre.google/sre-book/monitoring-distributed-systems/)
- [Aksiyon](aksiyon.md)
- [Etiket gecikmesi](etiket-gecikmesi.md)
