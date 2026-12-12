---
title: "Modül 12 — Kontrol listesi"
description: "İzleme modülünün tamamlanmış sayılması için gözlemlenebilir kapanış maddelerini tutar."
tags: [kontrol, alarm, drift]
level: ileri
duration: 20 dk
---

# Modül 12 — Kontrol listesi

!!! abstract "Bu bölümde"

- Tamamlanma ölçütünü tek cümlelik bir gözleme bağlarsınız.
- Piramidin her katmanı için sahip ve sinyal ararsınız.
- Runbook, tetik ve yazım maddesini kanıtsız işaretlemezsiniz.

## Neden

Modül, pano sayısıyla bitmez. Bitmiş sayılması, enjekte edilen bir kaymanın alarm üretmesi ve boru hattının o alarmdan haberdar olmasıdır. Haberdar olmak, eğitim işinin etiketsiz başlaması değildir. Haberdar olmak, tetik kaydında olay kimliği, kapı adı ve inceleme aksiyonunun durmasıdır. Bu liste, o cümleyi madde madde açar.

Her madde gözlemlenebilir bir kanıt ister. Kanıt, bir dosya, bir metrik adı veya bir yazım başlığıdır. Niyet cümlesi maddeyi kapatmaz. Madde kapanmadan modül, bir sonraki temanın ön şartı olarak işaretlenmez.

## Kavram

Birinci grup servis katmanıdır. Sayaç, histogram ve kuyruk ölçüsü aynı sözlükte durur. Hata oranı kuralında hacim şartı vardır. Runbook adresi kuralın notundadır. Adres açılınca nöbetçinin ilk adımı görünür.

İkinci grup veri ve model katmanıdır. Şema kapısı, dağılım skorundan önce gelir. Dört drift türünün penceresi yazılıdır. PSI bandı kalibrasyon notu taşır. Etiket gecikmesi varsa erken kapı ile geç kapı ayrı adlardadır. Tahmin kaydının allowlist testi kırmızıyı, yasak alan gelince üretir.

Üçüncü grup iş ve aksiyondur. İş metriğinin sahibi ve segmenti vardır. Aksiyon kümesi beş adla sınırlıdır. Eğitim, etiket kapısı olmadan incelemede kalır. Olay yazımı, sahip ve doğrulama taşımayan maddeyle kapanmaz. Laboratuvar tetik dosyası bu üçüncü grubun provasıdır.

Listeyi doldururken kanıtı maddenin yanına yazın. Kanıt yolu, lab dizinindeki tetik dosyası veya depodaki kural dosyasıdır. Ekran görüntüsü yolun yerine geçmez. Yol yoksa kutu boş kalır.

Modülün tamamlanma cümlesi şudur. Enjekte edilen drift bir alarm üretir ve tetik kaydı boru hattına gider. Kayıt, hattın haberdar olduğunu gösterir. Kayıt inceleme der. Runbook yazılmıştır ve alarm notundan açılır. Bu üçü birlikte yoksa liste açık kalır.

```mermaid
mindmap
  root((Tamam))
    Servis
    Sema
    Drift
    Kayit
    Alarm
    Tetik
```

Nasıl okunur? Kök, tamamlanma cümlesidir. Dallar, servisten tetiğe kadar kanıtı olan gruplardır. Dalın adı panoda varsa ve dosyada yoksa madde kapanmaz.

![Kontrol listesinin oturduğu izleme piramidi](../assets/svg/s12-4-izleme-piramidi.svg)

*Şekil. Liste, piramidin her katmanından en az bir gözlemlenebilir kanıt ister.*

## Uygulama

Yerel fonksiyon, kanıtsız maddeyi açık sayar. Kubernetes nesnesi listenin durum alanını tutar. Bulut kaydı, tamamlanma cümlesinin üç parçasını yazar. Sürüm pinlerini kursun sürüm tablosundan alın.

=== "Yerel"

    ```python
    def acik_maddeler(maddeler: list[dict]) -> list[str]:
        return [m["ad"] for m in maddeler if not m.get("kanit")]


    if __name__ == "__main__":
        ornek = [
            {"ad": "tetik", "kanit": "labs/12-monitoring/tetik.json"},
            {"ad": "runbook", "kanit": ""},
        ]
        assert acik_maddeler(ornek) == ["runbook"]
    ```

=== "Kubernetes"

    ```yaml
    apiVersion: v1
    kind: ConfigMap
    metadata:
      name: modul-12-kontrol
      namespace: ml-prod
    data:
      tamam: "false"
      kanit: labs/12-monitoring/tetik.json
    ```

=== "Bulut"

    ```yaml
    tamamlanma:
      drift_alarm: true
      tetik: inceleme
      runbook: yazili
      bulut_zorunlu: false
    ```


!!! warning "Sık yapılan hata"

- Kanıtsız kutuyu niyet cümlesiyle işaretlemek. Madde, dosya veya metrik adı ister.
- Tetik kaydı eğitim diyorsa listeyi kapatmak. Etiket gecikmeli prova, inceleme aksiyonuyla kapanır.

!!! tip "Bulutta yapmak"

Yönetilen bir kontrol panonuz varsa bu maddelerin kanıt yolunu oraya bağlayın. Bağ, listeyi kopyalamasın. Depodaki dosya kaynak kalsın, pano yalnızca yolu göstersin.

## Kontrol

- [ ] Tetik dosyasında inceleme aksiyonunu kanıt olarak yazdım.
- [ ] Runbook adresinin alarm notunda durduğunu kontrol ettim.
- [ ] Şema kapısının dağılım skorundan önce geldiğini listede ayırdım.

## Daha fazlası

- [Lab ağacı](https://github.com/birdalugur/mlops-engineering-tutorial/tree/main/labs/12-monitoring)
- [Postmortem kültürü](https://sre.google/sre-book/postmortem-culture/)
- [Lab](lab.md)
- [Genel bakış](index.md)
