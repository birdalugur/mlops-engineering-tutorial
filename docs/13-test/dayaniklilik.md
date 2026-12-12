---
title: "Modül 13.5 — Dayanıklılık"
description: "Bozulma, dağılım dışı örnek, sınır kontrolü ve OOD eşiğiyle savunma testini yazarsınız."
tags: [dayaniklilik, ood, sinir]
level: ileri
duration: 25 dk
---

# Modül 13.5 — Dayanıklılık

!!! abstract "Bu bölümde"

- Bozulmayı ve dağılım dışı örneği etki düzeyine bağlarsınız.
- Sınır kontrolü ile skorun geçerli aralıkta kaldığını doğrularsınız.
- OOD eşiğinin isteği insan kuyruğuna düşürdüğünü görürsünüz.

## Neden

Servis, güven skoru olarak 1.4 döndürür. İzleme panosu isteği başarılı sayar çünkü HTTP kodu yeşildir. Skor, ekibin kabul ettiği aralığın dışındadır. Başka bir istekte özellik vektörü eğitim desteğinin çok uzağındadır ve model yine yüksek bant basar. İki olay da kullanıcıya kesin bir öncelik gibi gider. Savunma testi, bu yanıtı kapıda keser.

OOD (dağılım dışı örnek, eğitim desteğinin dışında kalan girdi) eksik alan, uç sayı, gecikmiş özellik veya eğitimde hiç görülmeyen bir kombinasyon olarak aynı kapıya düşer. Test, sınırı ve mesafe eşiğini doğrular. Etki düzeyi yazılır. Tekil istek reddedilir, dilim bozulursa aday durur, bağımlılık kesilirse trafik şampiyonda kalır.

## Kavram

Bozulma, girdinin küçük veya yapısal olarak değişmesidir. Fazla boşluk bir davranış testinin konusudur. Uç sayı, boş zorunlu alan ve eğitim aralığının dışındaki özellik dayanıklılık testinin konusudur. Test, modelin her gürültüde aynı kalmasını beklemez. Test, sözleşmenin dışındaki girdide tanımlı bir davranış bekler. Tanımlı davranış, skoru kullanıcıya kesin karar diye vermemek ve kaydı insan kuyruğuna düşürmektir.

Sınır kontrolü, skorun ekibin yazdığı alt ve üst değer arasında kaldığını sorar. Aralık dışı skor yanıt olarak çıkmaz. Özellik tarafında da aynı fikir vardır. Sözleşmenin dışındaki sayı, modele ham haliyle girmez. Red, bir hata kodu ve bir neden kodu taşır. Neden kodu panoda sayılır. Sayılmazsa red, sessiz bir kayıp olur.

Mesafe eşiği, girdinin eğitim desteğine uzaklığını tek sayıyla özetler. Eşik, eğitim kümesinde görülen uzaklıkların ekipçe seçilen bir diliminden gelir. Eşik aşılınca karar modelden çıkmaz, kuyruğa gider. Etki üç düzeyde yazılır. Birinci düzey tek isteği reddeder. İkinci düzey bir dilimin kalitesi düşünce adayı durdurur. Üçüncü düzey bağımlılık kesilince podu hazır olmaktan çıkarır ve kullanıcı şampiyonun yanıtını görür. Düzey yazılmadan eşik, tek başına bir düğmedir.

Eşik bir kez seçilip unutulmaz. Eğitim desteği yenilenince uzaklık dağılımı da değişir. Kapı, eşiğin hangi eğitim sürümüne ait olduğunu rapora yazar. Sürüm yazılmazsa eski eşik yeni destek üzerinde ya her şeyi reddeder ya da uç örneği içeri alır. İki sonuç da sözleşmenin dışındadır.

Bu sayfa zararlı girdi üretmez ve istismar adımı vermez. Savunma testi, sınır dışı skoru ve eşiği aşan mesafeyi reddeder. Reddin günlük alanı neden kodunu taşır. Ham metin ayrı bir erişim kuralına bağlıdır.

```mermaid
stateDiagram-v2
  [*] --> Kabul
  Kabul --> Sinir: skor geldi
  Sinir --> Red: sinir disi
  Sinir --> Mesafe: sinir ici
  Mesafe --> Red: esik asildi
  Mesafe --> Kabul: esik ici
  Red --> Kuyruk: kayit dustu
  Kuyruk --> [*]
```

Nasıl okunur? Skor önce sınır kontrolüne girer, sınır içindeki istek mesafe eşiğine bakar. Red, insan kuyruğunda biter.

![Savunma testinin piramitteki yeri](../assets/svg/s13-2-test-piramidi.svg)

*Şekil. Sınır ve mesafe kontrolleri davranış katmanında sık koşar. Üretim deneyi tepede ayrı durur.*

## Uygulama

Yerel fonksiyonlar skor aralığını ve mesafe eşiğini denetler. Eşik parametredir, evrensel bir sabit olarak sunulmaz. Kubernetes örneği eşiği ortam değişkeninde taşır ve hazır olma probunu açık tutar. Bulut kaydı üç etki düzeyini listeler.

=== "Yerel"

    ```python
    def sinir_ici(skor: float, alt: float = 0.0, ust: float = 1.0) -> bool:
        return alt <= skor <= ust


    def ood_karar(mesafe: float, esik: float) -> str:
        if mesafe > esik:
            return "insan_kuyrugu"
        return "model"


    def etki(red_orani: float, bagimlilik_kesik: bool) -> str:
        if bagimlilik_kesik:
            return "sampiyon"
        if red_orani > 0.05:
            return "aday_durur"
        return "tekil_red"


    if __name__ == "__main__":
        assert sinir_ici(0.4)
        assert not sinir_ici(1.4)
        assert ood_karar(0.8, 0.35) == "insan_kuyrugu"
    ```

=== "Kubernetes"

    ```yaml
    apiVersion: apps/v1
    kind: Deployment
    metadata:
      name: skor-servisi
      namespace: ml-prod
    spec:
      replicas: 2
      selector:
        matchLabels:
          app: skor-servisi
      template:
        metadata:
          labels:
            app: skor-servisi
        spec:
          containers:
            - name: skor
              image: skor-servisi:yerel
              env:
                - name: OOD_ESIK
                  value: "0.35"
              readinessProbe:
                httpGet:
                  path: /health
                  port: 8080
                periodSeconds: 5
    ```

=== "Bulut"

    ```yaml
    dayaniklilik:
      sinir: [0, 1]
      ood_esik: egitim_surumune_bagli
      etki:
        - tekil_red
        - aday_durur
        - sampiyon_trafik
      saldiri_kodu: yok
    ```


!!! warning "Sık yapılan hata"

- Aralık dışı skoru yeşil HTTP koduyla başarılı saymak. Sınır kontrolü yanıtı kullanıcıya bırakmaz.
- Eşiği eğitim sürümünden kopuk bir sabite çevirmek. Destek değişince eşik raporda yeniden yazılır.

!!! tip "Bulutta yapmak"

Eşiği yönetilen yapılandırmada tutun ve değerin yanına eğitim sürümünün kimliğini yazın. Hazır olma probu, eşik yüklenmeden trafiği almasın. Günlükte neden kodu kalsın. Ham talep metnini aynı satıra koyup erişim sınırını genişletmeyin.

## Kontrol

- [ ] Aralık dışı bir skoru reddeden testi çalıştırdım.
- [ ] Mesafe eşiğini aşan örneğin insan kuyruğuna gittiğini gördüm.
- [ ] Üç etki düzeyinin hangisinde durulacağını yazdım.

## Daha fazlası

- [scikit-learn aykırı değer araçları](https://scikit-learn.org/stable/modules/outlier_detection.html)
- [pytest assert](https://docs.pytest.org/en/stable/how-to/assert.html)
- [Kubernetes probes](https://kubernetes.io/docs/tasks/configure-pod-container/configure-liveness-readiness-startup-probes/)
- [Performans testleri](performans-testleri.md)
