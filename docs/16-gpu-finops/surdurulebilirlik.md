---
title: "Modül 16.9 — Sürdürülebilirlik"
description: "Eğitim işinin karbon kaydını CodeCarbon ve bölge seçimi üzerinden işletme kararına bağlar."
tags: [karbon, codecarbon, bolge]
level: ileri
duration: 25 dk
---

# Modül 16.9 — Sürdürülebilirlik

!!! abstract "Bu bölümde"

- Eğitim işinin enerji kaydını araç çıktısı olarak tutarsınız.
- Şebeke katsayısını CodeCarbon veri kaynağından okur, metne gömmezsiniz.
- Bölge seçimini veri ikameti ve şebeke yoğunluğuyla birlikte yaparsınız.

## Neden

Ekip, iki bölgede aynı eğitimi koşabiliyordu. Veri, her iki bölgede de ikamet kuralına uyuyordu. Seçim, ofise yakın olan bölgeye göre yapıldı. Şebeke yoğunluğu hiç okunmadı. İş bittiğinde enerji kaydı da yoktu. Finans karbon sorusunu sorunca ekip ekran kartının adını yazdı. Ad, enerji miktarını ve şebekenin katsayısını taşımaz. Kayıt, iş koşarken tutulur.

İkinci koşuda bir hesap tablosuna sabit bir katsayı yapıştırıldı. Katsayı başka bir yılın blog yazısındandı. Bölge de değişmişti. Rapor, aracın veri kümesiyle uyuşmadı. CodeCarbon, bölgenin katsayısını kendi veri kaynağından okur. Bu sayfa katsayı uydurmaz ve örnek kilogram yazmaz. Karar, aracın ürettiği raporu ve ikamet kuralını yan yana koyar.

## Kavram

Karbon ayak izi, bu modülde eğitim işinin tükettiği enerji ile şebekenin karbon yoğunluğunun birlikte okunmasıdır. Enerji, kartın güç sayacı ve süreden birikir. Yoğunluk, bölgenin elektrik üretim karışımına bağlıdır ve zamanla değişir. Gömülü karbon, donanımın üretimindeki pay, ayrı bir muhasebedir. İşletme kaydı önce enerji ve bölgeyi dürüst tutar. Gömülü payı şirket standardı yazıyorsa onu da aracın dışındaki rapora ekler. İkisini aynı sayıda eritmeyin.

CodeCarbon, süreci izleyip enerji tahmini ve emisyon çıktısı üreten açık araçtır. İzleyici, proje adıyla başlar ve iş bitince durur. Çıktı dosyası, süre, enerji ve aracın seçtiği katsayıyla birlikte yazılır. Katsayıyı elle CSV'ye yapıştırmak, aracın veri kümesini baypas eder. Bölge kodu yanlışsa yoğunluk da yanlış bölgeden gelir. Kümenin coğrafi bölgesini izleyiciye açıkça verin. Varsayılanın hangi bölgeyi seçtiğini aracın belgesinden okuyun.

Bölge seçimi iki kilidi birlikte çözer. Veri ikamet kuralı, işin hangi coğrafyada kalacağını söyler. Kuralın çizdiği küme içinde, yayımlanmış şebeke yoğunluğu daha düşük olan bölge tercih edilir. Yoğunluk sayısı bu dersin cümlesi olmaz. Sayı, CodeCarbon çıktısında ve bölgenin güncel kaynağında durur. Gecikme ve veri aktarım bedeli de seçimi etkiler. Veriyi uzak bölgeye taşımak, eğitimin kendisinden geniş bir aktarım üretebilir. Aktarımı da kayda yazın.

Sürdürülebilirlik raporu, FinOps raporunun yanına oturur. İkisi aynı etiketi kullanır. Ekip, proje ve bölge. Kart saati maliyeti tarifeyle, enerji kaydı araçla okunur. İki kayıt aynı etiketi paylaşır ve ayrı sütunlarda durur. Boşta kalan havuz hem kart saati hem enerji yazar. Ölçeği sıfıra indirmek, ikisini birden keser. Bu yüzden sürdürülebilirlik runbook'u, olay adımları, boş havuz alarmıyla aynı sahibi paylaşabilir.

```mermaid
flowchart LR
  A["Eğitim işi"] --> B["Enerji sayacı"]
  B --> C["Bölge şebekesi"]
  C --> D["CodeCarbon raporu"]
  D --> E["Bölge kararı"]
```

Nasıl okunur? Soldan sağa ok, işin enerji sayacının bölge şebekesiyle birleşip CodeCarbon raporuna düştüğünü gösterir. Son ok, raporun bölge kararını beslediğini ve kararın ikamet kuralıyla birlikte okunduğunu anlatır.

![Boş şeritlerin enerji kaydına da yansıyan doluluk ısısı](../assets/svg/s16-4-gpu-isi.svg)

*Şekil. İş üretmeyen saat, hem kapasite hem enerji kaydında durur.*

## Uygulama

Yerel örnek, CodeCarbon izleyicisini proje adıyla başlatır ve durdurur. Katsayı kodda yoktur. Çıktı dosyası aracın yazdığı kayıttır. Kubernetes örneği, aynı kaydı bir volume üzerine bırakır ve bölge kodunu ortam değişkeniyle verir. Bulut örneği, ikamet kümesini ve düşük yoğunluk tercihini yazar. Yoğunluk sayısı alan olarak durmaz.

=== "Yerel"

    ```python
    from codecarbon import EmissionsTracker

    tracker = EmissionsTracker(
        project_name="egitim",
        output_file="/tmp/emissions.csv",
    )
    tracker.start()
    total = sum(range(100000))
    emissions = tracker.stop()
    print({"rows": total, "report": emissions})
    ```

=== "Kubernetes"

    ```yaml
    apiVersion: v1
    kind: Pod
    metadata:
      name: karbon-kaydi
      namespace: ml-train
      labels:
        team: arastirma
        project: ranker
    spec:
      restartPolicy: Never
      containers:
        - name: train
          image: egitim:local
          env:
            - name: CODECARBON_REGION
              valueFrom:
                configMapKeyRef:
                  name: cluster-region
                  key: region
          volumeMounts:
            - name: rapor
              mountPath: /rapor
      volumes:
        - name: rapor
          emptyDir: {}
    ```

=== "Bulut"

    ```yaml
    regionPolicy:
      residency: eu
      preferLowerGridIntensity: true
      coefficientSource: codecarbon-dataset
      copyTariffIntoRepo: false
    ```


!!! warning "Sık yapılan hata"

- Blog yazısındaki şebeke katsayısını rapora yapıştırmak. Katsayı, aracın veri kaynağında ve işin bölgesindedir.
- İkamet kuralını yok sayıp yalnızca yoğunluğa göre bölge seçmek. Veri, kuralın çizdiği kümenin içinde kalır.

!!! tip "Bulutta yapmak"

Yönetilen kümede bölge etiketini hem maliyet aracına hem CodeCarbon çıktısına aynı kodla yazın. Çıktı dosyasını ara kayıt kovasına, ekip önekiyle bırakın. Katsayı tablosunu imaja gömmeyin. Araç sürümünü sürüm tablosundan seçin.

## Kontrol

- [ ] Enerji kaydı iş koşarken üretildi ve bölge kodu çıktıda görünüyor.
- [ ] Katsayıyı metne veya depoya sabit sayı olarak yazmadım.
- [ ] Bölge kararı ikamet kuralı ile şebeke yoğunluğunu birlikte anıyor.

## Daha fazlası

- [CodeCarbon](https://codecarbon.io/)
- [CodeCarbon belgesi](https://docs.codecarbon.io/)
- [GPU bulutları](gpu-bulut.md)
- [FinOps](finops.md)
