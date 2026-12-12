---
title: "Modül 13 — Test ve Kalite"
description: "Test piramidi, kalite kapısı ve laboratuvar akışıyla modülün haritasını çıkarır."
tags: [test, kalite, piramit]
level: ileri
duration: 30 dk
---

# Modül 13 — Test ve Kalite

!!! abstract "Bu bölümde"

- Test piramidinde her katmanın hangi hatayı yakaladığını okursunuz.
- Ortalama skorun zayıf bir dilimi gizlemesini kalite kapısına bağlarsınız.
- Laboratuvar komutuna ve kontrol listesine giden yolu görürsünüz.

## Neden

Destek öncelik servisinde şampiyon, üretimde duran mevcut modeldir. Cuma akşamı adayın tüm küme skoru şampiyonun üstündedir ve telefon kanalı da artmıştır. Kısa metin diliminde aday geridedir. Kısa talep kuyruğun büyük parçasıdır. İnceleme notu ortalamayı över. Pazartesi sabahı kısa fatura cümleleri yanlış banda düşer, gece vardiyasının kuyruğu şişer. Yeşil ortalama, bu gerilemeyi tek başına haber vermez.

Sürekli entegrasyon (CI, her değişiklikte veri, davranış ve dilim testlerini otomatik çalıştıran kapı) bu sahneyi birleştirme isteğinde kırmızı yapar. Canary (kanarya yayını, yeni sürümün önce küçük bir trafik dilimine açılması) piramidin tepesindedir. Taban testleri geçmeden tepe denemesinin okunacak bir anlamı kalmaz. Modül, tabandan tepeye tek bir kalite dili kurar.

## Kavram

Test piramidi dört katmandır. Tabanda şema, aralık ve birim testleri sık ve ucuzdur. Onun üstünde model davranışı durur: değişmezlik, yön beklentisi, dilim ve altın küme regresyonu. Entegrasyon katmanı, eğitim tablosunu üreten boru hattını uçtan uca koşar. Tepede gölge trafik, kanarya ve ayrılmış deney vardır. Üst katman seyrektir çünkü gerçek trafik ve zaman ister. Alt katman her değişiklikte çalışır.

Kalite kapısı bir skor eşiğinden ibaret bir çizgi olarak kalırsa ortalama yine dilimi örter. Kapı, veri sözleşmesini, davranış çiftlerini, zayıf dilimi ve adayın gerilemesini aynı çıkış kodunda toplar. Çıkış kodu sıfırdan farklıysa birleştirme isteği durur. İnsanın notu raporu açıklar. Kararı kod verir. Bu sayede kısa metin satırı, tüm küme artsa bile işi kırmızı tutar.

Modül dokuz konu sayfasına ayrılır. Sıra, rubrikten veri ve model kapısına, oradan adalet ölçümüne, dayanıklılık eşiğine ve üretim deneyine gider. Golden dataset (kilitli değerlendirme kümesi) ölçümü sabitler. Chaos engineering (dar kapsamlı arıza tatbikatı) hipotezi yazar.

Okuma sırası [ML Test Score](test-skoru.md) ile başlar, [veri testleri](veri-testleri.md) ve [model testleri](model-testleri.md) ile tabanı kurar. [Adalet](adalet.md) ve [dayanıklılık](dayaniklilik.md) ölçümün sınırını çizer. [Performans](performans-testleri.md) ve [üretimde test](uretimde-test.md) tepedeki deneyi anlatır. [Golden dataset](golden-set.md) ölçüm kümesini kilitler. [Chaos engineering](chaos.md) dar kapsamlı arızayı dener. Uygulama [lab](lab.md) sayfasında, kapanış [kontrol listesinde](kontrol-listesi.md) durur.

Modülün tamamlanma ölçütü tek cümledir. Zayıf bir alt grupta regresyon, sürekli entegrasyonda yakalanır. Sentetik ısı haritasındaki kısa metin satırı bu ölçütün örneğidir. Tüm küme artarken kısa metin düşer. Kapı, düşen satırın adını yazar ve işi kırmızı bırakır. Ortalama artış kendi başına geçiş gerekçesi olmaz.

```mermaid
flowchart TD
  A["Veri ve birim"] --> B["Model davranışı"]
  B --> C["Hat entegrasyonu"]
  C --> D["Dilim kapısı"]
  D --> E["Gölge ve kanarya"]
  E --> F["Kalite kararı"]
```

Nasıl okunur? Yukarıdan aşağı ok, veri testinden kalite kararına inen sırayı gösterir. Dilim kapısı, ortalama skor ile karar arasına girer.

![Modül 13 test ve kalite kapağı](../assets/svg/s13-banner.svg)

*Şekil. Modül, test piramidini ve adalet ölçümünü aynı kalite dilinde toplar.*

![Modül 13'ün kurs haritasındaki yeri](../assets/svg/s13-konum.svg)

*Şekil. Test ve kalite, sunumdan sonraki güven durağında yer alır.*

![Dilim performansını gösteren sentetik ısı haritası](../assets/svg/s13-1-heatmap.svg)

*Şekil. Sentetik tabloda kısa metin dilimi adayda geriler. Tüm kümenin artışı bu satırı örtmez.*

![Ucuz testten üretim deneyine piramit](../assets/svg/s13-2-test-piramidi.svg)

*Şekil. Veri ve birim testleri tabanda sıklaşır. Üretim deneyi tepede seyrek kalır.*

![Örneklem büyüdükçe istatistiksel güç eğrisi](../assets/svg/s13-3-ab-guc.svg)

*Şekil. Sentetik eğri, küçük bir bağıl farkın ancak örneklem büyüyünce ayrıldığını gösterir.*

## Uygulama

Aşağıdaki kayıt, kapılar yeşil kalmadan adayı durdurur. Üç sekme aynı listeyi yerel süreçte, küme işinde ve derleme kaydında taşır. Sürüm pinlerini kursun sürüm tablosundan alın. Bu sayfa sürüm numarası uydurmaz.

=== "Yerel"

    ```python
    KAPILAR = ("veri", "davranis", "dilim", "aday")


    def kapi_acik(sonuclar: dict[str, bool]) -> bool:
        return all(sonuclar.get(ad) for ad in KAPILAR)


    if __name__ == "__main__":
        ornek = {"veri": True, "davranis": True, "dilim": False, "aday": True}
        raise SystemExit(0 if kapi_acik(ornek) else 1)
    ```

=== "Kubernetes"

    ```yaml
    apiVersion: batch/v1
    kind: Job
    metadata:
      name: kalite-kapisi
      namespace: ml-test
    spec:
      backoffLimit: 0
      template:
        spec:
          restartPolicy: Never
          containers:
            - name: pytest
              image: skor-test:yerel
              command: ["python", "-m", "pytest", "-q", "labs/13-test"]
    ```

=== "Bulut"

    ```yaml
    kapı:
      tetik: birlestirme_istegi
      komutlar:
        - python -m pytest -q labs/04-veri/tests
        - python -m pytest -q labs/13-test
      gecer: cikis_kodu_sifir
      bulut_zorunlu: false
    ```


!!! warning "Sık yapılan hata"

- Yalnızca tüm küme skoruna bakıp kısa metin dilimini rapora yazmamak. Ortalama artış, düşen satırı örtbas eder.
- Kanarya trafiğini taban testleri kırmızıyken açmak. Kanarya, şema ve davranış kapısı yeşilken açılır.

!!! tip "Bulutta yapmak"

Yönetilen derleme hizmetinde aynı pytest komutunu ve aynı çıkış kodunu kullanın. Etiket olarak takım, model adı ve ortam yeter. Kullanıcı kimliğini veya ham talep metnini etiket yapmayın. Eşik değerini konsoldan ele değiştirip depodaki kapıdan ayırmayın. Depodaki liste, ortamlar arasında taşınan sözleşmedir.

## Kontrol

- [ ] Piramidin dört katmanı için bir sinyal ve bir sahip yazdım.
- [ ] Kısa metin gerilemesinin ortalama artışla gizlendiği sahneyi kapıya bağladım.
- [ ] Lab komutunu ve kontrol listesindeki tamamlanma ölçütünü eşledim.

## Daha fazlası

- [The ML Test Score](https://research.google/pubs/the-ml-test-score-a-rubric-for-ml-production-readiness-and-technical-debt-reduction/)
- [pytest belgesi](https://docs.pytest.org/)
- [Lab ağacı](https://github.com/birdalugur/mlops-engineering-tutorial/tree/main/labs/13-test)
- [ML Test Score sayfası](test-skoru.md)
- [Lab](lab.md)
- [Kontrol listesi](kontrol-listesi.md)
