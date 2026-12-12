---
title: "Modül 13.9 — Chaos engineering"
description: "Özellik gecikmesi, boş değer ve bağımlılık kesintisinde hipotez ile durdurma koşulunu yazarsınız."
tags: [kaos, hipotez, dayaniklilik]
level: ileri
duration: 25 dk
---

# Modül 13.9 — Chaos engineering

!!! abstract "Bu bölümde"

- Özellik gecikmesi, boş değer ve bağımlılık kesintisini ayrı hipotezle yazarsınız.
- Durdurma koşulunu deney başlamadan sayıya bağlarsınız.
- Kapsamı test ad alanıyla sınırlayıp toparlama yolunu önceden açarsınız.

## Neden

Özellik deposu yavaşlayınca servis boş özellik basar ve yine bir öncelik döndürür. Pano yeşildir çünkü HTTP kodu bozulmamıştır. Kuyrukta yanlış bant birikir. Kimse bu boşluğu bilerek denememiştir. Arıza, tatbikatsız yakalanır. Chaos engineering (denetimli bir arızayı dar kapsamda enjekte edip yazılmış hipotezi izleme disiplini) aynı boşluğu tatbikatta görünür kılar.

Tatbikat üç sahneyi geçer. Feature Store (özellik deposu, eğitim ve sunumun aynı özelliği okuduğu katman) gecikir. Boş değer oranı sözleşmenin üstüne çıkar. Model dosyasını veren bağımlılık kesilir. Her sahnenin hipotezi ve durdurma koşulu deneyden önce yazılır. Koşul tetiklenince enjeksiyon biter ve önceki yol geri gelir. Kapsam, müşteri trafiğinin tamamı olamaz.

## Kavram

Hipotez, beklenen davranışı düz cümleyle yazar. Gecikme hipotezi şöyledir: depo yavaşlarsa servis son sağlam özellik değerini kullanır ve ekibin gecikme bütçesini aşmaz. Boş değer hipotezi şöyledir: boş oran sözleşmeyi aşarsa servis o isteği kesin öncelik diye döndürmez, neden kodu yazar. Kesinti hipotezi şöyledir: model bağımlılığı yoksa pod hazır olmaz ve trafik şampiyonda kalır. Cümle yoksa enjeksiyon, rastgele bir arızadır.

Durdurma koşulu sayısaldır. Boş oran ekibin yazdığı çizgiyi aşar, gecikme bütçesi kırılır veya bağımlılık hatası bir pencere boyunca sürerse deney durur. Çizgiler SLO belgesinden ve veri sözleşmesinden okunur. SLO (hizmet seviyesi hedefi) tatbikatın da tavanıdır. Tatbikat, bütçeyi kasıtlı çiğnemek için yapılmaz. Bütçe çiğnenirse bu, hipotezin bozulduğunun kanıtıdır ve enjeksiyon kesilir.

Kapsam bir ad alanıdır ve bir modeldir. Tatbikat, test ad alanında sentetik istek ya da kanaryanın küçük dilimiyle sınırlıdır. Canary (kanarya, küçük trafik dilimi) kullanılacaksa durdurma koşulu daha da sıkı yazılır. Toparlama, son sağlam özelliğe, şampiyon modele ve hazır olma probuna döner. Toparlama adımı deney dosyasında enjeksiyondan önce durur. Adım yoksa deney başlamaz.

Her tatbikat bir kayıt bırakır. Kayıtta hipotez, gözlenen boş oran, gecikme, kesinti olup olmadığı ve durup durmadığı yazar. Kayıt yoksa ekip aynı arızayı bir sonraki gerçek kesintide yeniden şaşırarak yaşar. Kayıt, bir sonraki testin fiiline dönüşür. Örneğin boş oranı sözleşmeye bir birim test olarak eklenir.

Drift (dağılım kayması) tatbikatın yan etkisi olabilir. Rapor, enjeksiyon penceresindeki kaymayı deneyin parçası diye işaretler. İşaret yoksa izleme alarmı tatbikatı gerçek bir veri olayı sanır ve gereksiz bir eğitim işi açar. İşaret, alarmın gerekçesini ayırır.

```mermaid
stateDiagram-v2
  [*] --> Hipotez
  Hipotez --> Enjeksiyon: kapsam dar
  Enjeksiyon --> Gozlem: gecikme bosluk kesinti
  Gozlem --> Durdur: kosul tetiklendi
  Gozlem --> Surdur: kosul saglam
  Durdur --> Toparla: onceki yol
  Surdur --> Hipotez: sonraki tur
  Toparla --> [*]
```

Nasıl okunur? Hipotez yazılmadan enjeksiyon başlamaz. Gözlem durdurma koşulunu görürse önceki yola döner, görmezse bir sonraki tura geçer.

![Tatbikatın test piramidindeki yeri](../assets/svg/s13-2-test-piramidi.svg)

*Şekil. Kaos tatbikatı seyrek tepe deneyine yakındır. Sözleşme testleri tabanda her işte koşar.*

## Uygulama

Yerel fonksiyon üç sinyali durdurma kuralına çevirir. Çizgiler parametredir. Kubernetes kaydı hipotezi ve kapsamı test ad alanında tutar. Bulut kaydı enjeksiyonu üretim trafiğinin tamamına açmaz. Zararlı komut ve istismar adımı yoktur.

=== "Yerel"

    ```python
    def kaos_karari(bos_oran: float, gecikme_ms: float, kesinti: bool, bos_sinir: float, gecikme_sinir: float) -> str:
        if kesinti or bos_oran > bos_sinir or gecikme_ms > gecikme_sinir:
            return "durdur"
        return "surdur"


    if __name__ == "__main__":
        assert kaos_karari(0.05, 100, False, 0.2, 800) == "surdur"
        assert kaos_karari(0.3, 100, False, 0.2, 800) == "durdur"
        assert kaos_karari(0.0, 100, True, 0.2, 800) == "durdur"
    ```

=== "Kubernetes"

    ```yaml
    apiVersion: v1
    kind: ConfigMap
    metadata:
      name: kaos-hipotez
      namespace: ml-test
    data:
      hipotez: "Depo gecikirse servis son saglam ozelligi kullanir."
      kapsam: "ml-test"
      durdurma: "bos oran, gecikme butcesi veya kesinti"
      toparlama: "onceki yol"
    ```

=== "Bulut"

    ```yaml
    kaos:
      sahneler: [ozellik_gecikmesi, bos_deger, bagimlilik_kesintisi]
      kapsam: ml-test
      uretim_tamami: kapali
      durdurma: sayisal
      kayit: zorunlu
    ```


!!! warning "Sık yapılan hata"

- Hipotez cümlesi yazmadan boş değer basmak. Enjeksiyon, rastgele arızaya döner.
- Durdurma koşulunu üretim trafiğinin tamamında denemek. Kapsam test ad alanı veya küçük dilimdir.

!!! tip "Bulutta yapmak"

Tatbikat kaydını yönetilen yapı deposunda tutun. Kapsam etiketini ml-test dışında bir ad alanına genişletmeyin. Alarm kuralına tatbikat penceresinin işaretini ekleyin ki gerçek veri kaymasıyla aynı kuyruğa düşmesin. Toparlama komutu, enjeksiyon komutundan önce gözden geçirilsin.

## Kontrol

- [ ] Üç sahne için hipotez cümlesini deneyden önce yazdım.
- [ ] Boş oran, gecikme veya kesintide durdurma kararının testini geçirdim.
- [ ] Toparlama adımını ve kapsamı ml-test ad alanıyla sınırladım.

## Daha fazlası

- [Principles of Chaos Engineering](https://principlesofchaos.org/)
- [Kubernetes pod disruptions](https://kubernetes.io/docs/concepts/workloads/pods/disruptions/)
- [Lab](lab.md)
- [Dayanıklılık](dayaniklilik.md)
