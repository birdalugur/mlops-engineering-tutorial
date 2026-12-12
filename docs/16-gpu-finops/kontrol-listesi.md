---
title: "Modül 16 — Kontrol listesi"
description: "İşin kuyruktan çıktığını, kesilen işin kayıttan sürdüğünü ve maliyet raporunun üretildiğini gözlemler."
tags: [kontrol, kueue, finops]
level: ileri
duration: 20 dk
---

# Modül 16 — Kontrol listesi

!!! abstract "Bu bölümde"

- Tamamlanmayı üç gözlemlenebilir maddeye bağlarsınız.
- Askıda kalan işi, sıfırlanan sayacı ve etiketsiz raporu ayırırsınız.
- Her maddenin sahibini ve kanıt dosyasını yazarsınız.

## Neden

Bir ekip modülü kapattı çünkü YAML dosyaları depodaydı. Kümede iş hâlâ askıdaydı. Kueue etiketi yanlış kuyruğu gösteriyordu. İkinci maddede eğitim yeniden açıldı ve sayaç sıfırdan yürüdü. Ara kayıt yolu podun yerel diskini gösteriyordu ve o disk silinmişti. Üçüncü maddede finans hâlâ tek satır fatura görüyordu. Üç kutu işaretli, üç gözlem boştu. Tamamlanma, dosyanın varlığıyla kapanmaz.

Kontrol listesi bu yüzden davranış ister. İş kuyruktan çıkar. Kesilen iş checkpoint'ten devam eder. Maliyet raporu üretilir. Her cümle bir komutun çıktısına bağlanır. Çıktı yoksa madde açıktır. GPU'suz lab bu çıktıları üretebilir. Bulut faturası maddeyi kapatmaz. Kart-saat tablosu, ekip etiketiyle birlikte, rapordur.

## Kavram

Birinci madde kuyruktur. ClusterQueue kaydı vardır. İş, LocalQueue etiketini taşır ve askıda doğar. Kota uygunsa askı kalkar ve çete üyeleri birlikte Running olur. Yarım grup Running ise madde açıktır. Sığmayan iş bekler. Beklemesi, kuyruğun çalıştığının diğer yarısıdır. Kanıt, kubectl get çıktısı ve işin olay satırıdır. Komut çıktısını değişiklik kaydına yapıştırın.

İkinci madde ara kayıttır. Koşu bir sayaç yazar. Süreç durdurulur. Yeni süreç aynı dosyayı okur ve sayaç artar. Artış, kaydedilen değerin üstüne yeni adımların eklenmesidir. Sıfırdan açılan sayaç, yüklemenin olmadığını gösterir. Dosya dayanıklı depodadır. Kesilebilir düğümün yerel diski kanıt olarak kabul edilmez. Kanıt, iki koşunun basımı ve kaydın yolu. Optimizer ve model aynı dosyada duruyorsa devam yolu tamdır.

Üçüncü madde rapordur. Rapor, ekip ve proje anahtarına kart-saat biriktirir. Satır para birimi taşımaz. Tarife şirketin modelindedir ve bu depoya kopyalanmaz. OpenCost kurulumu isteğe bağlıdır. Kuruluysa tahsis sorgusu aynı etiketi döndürebilir. Maddeyi kapatan şey, satırların ekibe ayrılmasıdır. Etiketsiz tek toplam, fatura satırının kümede tekrar edilmiş halidir ve madde açık kalır.

Liste bir sahiple kapanır. Platform ekibi kuyruk kanıtını, model sahibi ara kayıt kanıtını, FinOps sahibi rapor kanıtını imzalar. Üç imza aynı değişiklik kaydında durur. Biri eksikse modül açıktır. Sonraki modül, bu üç kanıtın üzerine GPU servisini ve bütçeyi kurar. Kanıt yoksa sonraki iş de aynı boş havuzda başlar.

```mermaid
mindmap
  root((Modül tamam))
    Kuyruk
      İş kabul edilir
      Askı kalkar
    Checkpoint
      Sayaç yüklenir
      Adım ilerler
    Maliyet
      Ekip etiketi
      Kart saat raporu
```

Nasıl okunur? Ortadaki kök, modülün tamam sayılması için üç dalın birden dolmasını ister. Her dal, kuyruk, ara kayıt ve maliyet raporunun gözlemlenebilir kanıtını taşır.

![Maliyet maddesinin nitel kapasite çerçevesi](../assets/svg/s16-3-spot-maliyet.svg)

*Şekil. Rapor kart-saat ve etiket taşır. Çubuklar tutar olarak okunmaz.*

## Uygulama

Yerel fonksiyon, üç gözlemi eksik listeye çevirir. Liste boşsa modül tamamdır. Kubernetes örneği, kabul edilmiş bir işin bakılacak alanlarını yorum satırı olmadan etiketler. Bulut örneği, raporun grup anahtarını yazar. Tutar alanı bilinçli olarak yoktur. Kanıtı lab komutlarının çıktısından doldurun.

=== "Yerel"

    ```python
    def eksikler(gozlem):
        missing = []
        if gozlem.get("kuyruk") != "admitted":
            missing.append("kuyruk")
        once = gozlem.get("sayac_once", 0)
        sonra = gozlem.get("sayac_sonra", 0)
        if sonra <= once:
            missing.append("checkpoint")
        rapor = gozlem.get("rapor") or []
        if not rapor or any("team" not in row for row in rapor):
            missing.append("maliyet")
        return missing
    ```

=== "Kubernetes"

    ```yaml
    apiVersion: batch/v1
    kind: Job
    metadata:
      name: cpu-ddp
      namespace: ml-train
      labels:
        kueue.x-k8s.io/queue-name: ekip-a
        team: arastirma
        project: ranker
    spec:
      suspend: false
      parallelism: 2
      completions: 2
      template:
        spec:
          restartPolicy: Never
          containers:
            - name: train
              image: egitim:local
              resources:
                requests:
                  cpu: "1"
                  memory: 1Gi
    ```

=== "Bulut"

    ```yaml
    report:
      group_by:
        - team
        - project
      unit: gpu_hour
      tariff: external
      evidence: allocation-export
    ```


!!! warning "Sık yapılan hata"

- YAML dosyasının depoda durmasını kuyruk maddesinin kanıtı saymak. Kanıt, askısı kalkmış işin çıktısıdır.
- Tek toplam fatura satırını maliyet raporu saymak. Satır ekip ve proje etiketine ayrılınca madde kapanır.

!!! tip "Bulutta yapmak"

Kanıtı bir değişiklik kaydında toplayın. Kuyruk çıktısı, iki sayaç basımı ve kart-saat tablosu aynı kayıtta dursun. Tutarı yapıştırmayın. OpenCost dışa aktarımı varsa onu da ekleyin. Kanıt, etiketli tablodur. Bulut konsolunun ekran görüntüsü bu tablonun yanına not olarak durur.

## Kontrol

- [ ] İş kuyruktan çıktı ve çete üyeleri birlikte Running oldu.
- [ ] Kesilen iş, kayıttaki sayaçtan devam etti ve sayaç arttı.
- [ ] Maliyet raporu ekip ve proje etiketine kart-saat yazıyor.

## Daha fazlası

- [Kueue belgesi](https://kueue.sigs.k8s.io/docs/)
- [OpenCost belgesi](https://www.opencost.io/docs/)
- [Lab](lab.md)
- [Checkpoint](checkpoint.md)
