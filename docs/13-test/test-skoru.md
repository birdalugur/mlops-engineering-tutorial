---
title: "Modül 13.1 — ML Test Score"
description: "Google ML Test Score rubriğiyle üretim hazırlığını ve test piramidini okursunuz."
tags: [rubrik, test, piramit]
level: ileri
duration: 25 dk
---

# Modül 13.1 — ML Test Score

!!! abstract "Bu bölümde"

- Dört bölümlü ML Test Score rubriğinin nasıl puanlandığını okursunuz.
- En zayıf bölümün üretim hazırlığını belirlediğini görürsünüz.
- Rubriği test piramidindeki katmanlarla eşlersiniz.

## Neden

Bir ekip model bölümünü uzun uzun doldurur. Çevrimdışı skor yüksektir, hiperparametre notu vardır, basit bir taban modelle kıyas yazılmıştır. Veri bölümünde şema yoktur. Yeni bir kanal değeri eğitim tablosuna sessizce girer. Sunumdaki özellik kodu eğitimdekiyle ayrışır. Model maddeleri yeşilken sistem hazır sayılır. Arıza, puanı yüksek görünen bölümden çıkmaz. Eksik olan veri sözleşmesinden çıkar.

ML Test Score, üretim hazırlığını ve teknik borcu (ertelenen test otomasyonunun sonradan ödenen yükünü) aynı rubrikte okuyan bir listedir. Liste dört bölümdür: veri, model, altyapı, izleme. Her bölüm yedi maddedir. Madde yoksa sıfır, elle veya kısmen duruyorsa yarım, otomatikse tam puan alır. Bölüm puanı maddelerin toplamıdır. Üretim hazırlığı, dört bölümün en düşüğüyle okunur. Güçlü model bölümü, boş veri bölümünü örtmez. Yorum aralıkları makalenin tablosundadır. Bu sayfa aralık uydurmaz.

## Kavram

Veri maddeleri, özellik beklentisini şemaya yazar, her özelliğin işe yarayıp yaramadığını sorar, maliyeti ve gizlilik sınırını kaydeder, yeni özelliğin hızla eklenmesini ve özellik kodunun testini ister. Model maddeleri, spesifikasyon incelemesini, çevrimdışı ile çevrimiçi metriğin ilişkisini, basit model kıyasını, önemli dilimlerdeki kaliteyi ve kapsayıcılık kontrolünü taşır. Dilim maddesi, bu modüldeki ısı haritasının rubrikteki karşılığıdır.

Altyapı maddeleri eğitimin yeniden üretilebilir olmasını, hattın entegrasyon testini, sunumdan önce kalite doğrulamasını, kanarya ile açılmayı ve geri almayı sorar. İzleme maddeleri bağımlılık değişince haber verilmesini, girdi değişmezlerini, eğitim ile sunum arasındaki kaymayı, modelin bayatlamasını, sayısal kararlılığı, hesap performansını ve tahmin kalitesinin gerilemesini izler. Drift (dağılımın referans pencereden uzaklaşması) izleme bölümünün konusudur. Rubrik, drift grafiğini tek başına hazırlık saymaz. Grafiğin bir sahibi, bir eşiği ve bir tepkisi vardır.

Piramitle eşleme doğrudandır. Şema ve birim testleri veri bölümünü ve altyapının birim maddesini besler. Davranış ve dilim testleri model bölümünü besler. Boru hattı işi entegrasyon maddesini besler. Gölge, kanarya ve geri alma altyapı maddesini besler. Sürekli entegrasyon (CI, her değişiklikte bu testleri otomatik koşan kapı) elle yapılan maddeyi tam puana taşır. Elle çalışan kontrol yarım puanda kalır. Çünkü nöbetçi yokken liste işlemez.

Puanı hesaplarken her bölümü ayrı yazın. Sonra en küçüğü seçin. Bir bölümü boş bırakıp diğerinin ortalamasıyla tek sayı üretmek, rubriğin okuma kuralını bozar. En zayıf bölüm, bir sonraki sprintin iş listesidir. İş listesi sahip ve otomasyon adımı taşır. Otomasyon adımı yoksa madde yarım puanda bekler.

Rubrik bir sertifika kodu vermez. Ekibin kendi sistemine tuttuğu aynadır. Madde cümlelerini destek öncelik servisinin şema, dilim, kanarya ve izleme kayıtlarına çevirin. Çeviri yoksa puan bir tablo süsü olarak kalır.

```mermaid
flowchart LR
  A["Veri bölümü"] --> E["En zayıf bölüm"]
  B["Model bölümü"] --> E
  C["Altyapı bölümü"] --> E
  D["İzleme bölümü"] --> E
  E --> F["Üretim hazırlığı"]
```

Nasıl okunur? Dört bölüm aynı kutuya akar. Kutunun değeri, gelen puanların en küçüğüdür ve hazırlık cümlesi oradan yazılır.

![Rubriğin oturduğu test piramidi](../assets/svg/s13-2-test-piramidi.svg)

*Şekil. Taban maddeleri sık koşar. Kanarya ve geri alma piramidin tepesine yakındır.*

## Uygulama

Yerel fonksiyon, bölüm puanını toplar ve hazırlığı en zayıf bölümle verir. Örnek sayılar bir servisin iç değerlendirmesidir. Makale tablosundaki aralıklar ayrıca okunur. Kubernetes işi aynı hesabı test ad alanında koşar. Bulut kaydı, elle duran maddeyi yarım puan diye işaretler.

=== "Yerel"

    ```python
    def bolum_puani(maddeler: list[float]) -> float:
        return float(sum(maddeler))


    def hazirlik(bolumler: dict[str, list[float]]) -> tuple[str, float]:
        puanlar = {ad: bolum_puani(maddeler) for ad, maddeler in bolumler.items()}
        zayif = min(puanlar, key=puanlar.get)
        return zayif, puanlar[zayif]


    if __name__ == "__main__":
        ornek = {
            "veri": [1, 0.5, 0, 1, 1, 0.5, 0],
            "model": [1, 1, 1, 0.5, 1, 1, 0.5],
            "altyapi": [1, 1, 0.5, 1, 0.5, 0.5, 0],
            "izleme": [0.5, 1, 0.5, 0, 1, 0.5, 0.5],
        }
        ad, puan = hazirlik(ornek)
        print(ad, puan)
    ```

=== "Kubernetes"

    ```yaml
    apiVersion: batch/v1
    kind: Job
    metadata:
      name: rubrik-hesap
      namespace: ml-test
    spec:
      backoffLimit: 0
      template:
        spec:
          restartPolicy: Never
          containers:
            - name: rubrik
              image: skor-test:yerel
              command: ["python", "rubrik.py"]
    ```

=== "Bulut"

    ```yaml
    rubrik:
      bolumler: [veri, model, altyapi, izleme]
      puan: [0, 0.5, 1]
      ozet: en_zayif_bolum
      elle_madde: yarim
    ```


!!! warning "Sık yapılan hata"

- Dört bölümün ortalamasını alıp tek hazırlık sayısı ilan etmek. Rubrik en zayıf bölümü okur.
- Maddeyi toplantı notunda işaretleyip otomasyon yazmamak. Elle duran madde yarım puanda kalır.

!!! tip "Bulutta yapmak"

Rubrik tablosunu yönetilen bir doküman hizmetinde tutabilirsiniz. Puanın kaynağı yine depodaki testin çıkış kodudur. Konsoldaki tik, testi çalıştırmıyorsa madde yarım puanda kalır. Tabloyu ortamlar arasında kopyalarken bölüm adlarını değiştirmeyin ki en zayıf bölüm kaybolmasın.

## Kontrol

- [ ] Dört bölümü ayrı puanladım ve özeti en zayıf bölümle yazdım.
- [ ] En az bir elle maddeyi otomasyon işine çevirdim.
- [ ] Piramitteki bir katmanı rubrikteki bir maddeyle eşledim.

## Daha fazlası

- [The ML Test Score](https://research.google/pubs/the-ml-test-score-a-rubric-for-ml-production-readiness-and-technical-debt-reduction/)
- [pytest belgesi](https://docs.pytest.org/)
- [Veri testleri](veri-testleri.md)
- [Kontrol listesi](kontrol-listesi.md)
