---
title: "Modül 12.9 — Aksiyon"
description: "İnceleme kaydını yeniden eğitim, geri alma, durdurma ve insan onayına bağlar."
tags: [aksiyon, rollback, retraining]
level: ileri
duration: 30 dk
---

# Modül 12.9 — Aksiyon

!!! abstract "Bu bölümde"

- Alarmın hangi aksiyonu açmaya yetkili olduğunu yazarsınız.
- Geri alma, durdurma ve yeniden eğitimi ayrı kapılarda tutarsınız.
- İnsan döngüsünün nerede zorunlu olduğunu kayda bağlarsınız.

## Neden

PSI runbook bandına çıkınca bir iş, etiket beklemeden eğitimi başlattı ve yeni modeli doğrudan trafiğin tamamına aldı. Kampanya bitince dağılım eski haline döndü. Yeni model, kampanya haftasının karışımını öğrenmişti ve onay oranı dalgalandı. Geri alma dosyası vardı, otomatik yol onu çağırmıyordu. Tek aksiyon, ileriye eğitmekti.

Aksiyon, alarmın açtığı kaydın sonucudur. Sonuç kümesi dardır: izle, incele, geri al, durdur, eğit. Her sonucun bir kapısı vardır. Eğitim kapısı, etiket penceresi ve şema yeşili olmadan açılmaz. Geri alma kapısı, bir önceki imzalı sürüm duruyorsa açılır. Durdurma, trafiği güvenli bir kurala veya insana verir. İzle, kaydı kapatır. Küme dışına çıkan bir otomasyon, gece yeni bir olay üretir.

## Kavram

Geri alma, sunulan modeli bir önceki sürüme döndürmektir. Sürüm, kayıt defterinde durur ve imzası doğrulanır. Geri alma, eğitimin bitmesini beklemez. Bu yüzden servis bozulunca ilk aksiyon çoğu zaman geri almadır. Eğitim, sonraki pencerenin işidir. İkisini aynı düğmeye bağlamak, yavaş olanı hızlı olanın önüne koyar.

Durdurma anahtarı, model skorunu karar yolundan çıkarır. Yerine yazılı bir kural veya kuyruk gelir. Anahtar, bir süre ve bir sahip taşır. Süre bitince model kendi kendine dönmez. Dönüş, ayrı bir onaydır. Anahtar, özellik bayrağı olarak depoda durur. Kümenin içindeki bir ortam değişkeni, unutulan bir açık anahtar haline gelir.

İnsan döngüsü, sonucun parasal veya hak etkisi büyükse zorunludur. Otomasyon kaydı açar, kanıtı dizer ve öneriyi yazar. İnsan onaylar veya reddeder. Onay, kimlik ve saat taşır. Küçük bir geri alma, önceden yazılmış bir yetkiyle insansız gidebilir. Yetkinin sınırı, hangi metrik ve hangi süre olduğunu söyler. Sınır yoksa otomasyon, her kırmızı testte modeli değiştirir.

Yeniden eğitim bir boru hattıdır. Hat, veri kapısını, değerlendirme kapısını ve kayıt defterini geçer. Aksiyon sayfası hattı tetikler, hattın içindeki kapıları atlamaz. Tetik, bir mesajdır. Mesaj, olay kimliğini taşır ki eğitim işi hangi alarmdan doğduğunu bilsin.

Her aksiyonun geri dönüşü yazılır. Geri alma, ileri sürüme dönmeyi de tanımlar. Durdurma, yeniden açmayı tanımlar. Eğitim, adayın geri alınmasını tanımlar. Dönüşü olmayan aksiyon, bir değişiklik kaydı ister ve gece otomasyonuna verilmez.

```mermaid
sequenceDiagram
  participant A as "Alarm"
  participant K as "Kayıt"
  participant I as "İnsan"
  participant G as "Geri alma"
  participant E as "Eğitim hattı"
  A->>K: olay kimliği
  K->>I: öneri ve kanıt
  I->>G: onaylı geri alma
  I->>E: etiket kapısı yeşilse tetik
```

Nasıl okunur? Alarm kaydı açar. İnsan öneriyi görür. Geri alma onayı sunumu döndürür. Eğitim tetiği, etiket kapısı yeşilse hatta gider. Kapı atlanmaz.

![Aksiyonun bağlandığı izleme katmanları](../assets/svg/s12-4-izleme-piramidi.svg)

*Şekil. Alt katman servisi geri alır. Üst katman, etiket geldikten sonra eğitimi konuşur.*

## Uygulama

Yerel fonksiyon, izin verilen aksiyon kümesini uygular ve eğitim için etiket kapısını sorar. Kubernetes örneği, durdurma bayrağını bir nesnede tutar. Bulut kaydı, yetki sınırını yazar. Sürüm pinlerini kursun sürüm tablosundan alın.

=== "Yerel"

    ```python
    IZIN = {"izle", "incele", "geri_al", "durdur", "egit"}


    def karar(ad: str, etiket_kapisi: bool) -> str:
        if ad not in IZIN:
            raise ValueError("aksiyon yok")
        if ad == "egit" and not etiket_kapisi:
            return "incele"
        return ad


    if __name__ == "__main__":
        assert karar("egit", False) == "incele"
        assert karar("geri_al", False) == "geri_al"
    ```

=== "Kubernetes"

    ```yaml
    apiVersion: v1
    kind: ConfigMap
    metadata:
      name: skor-anahtar
      namespace: ml-prod
    data:
      durum: acik
      yerine: yazili_kural
      sahip: risk-model
    ```

=== "Bulut"

    ```yaml
    yetki:
      gerialma_insansiz: onceki_imzali_surum
      egitim_insansiz: false
      durdurma_suresi: kayitli
      donus: ayri_onay
    ```


!!! warning "Sık yapılan hata"

- Etiket kapısı kırmızıyken eğitimi otomatik başlatmak. Kapı, kampanya gürültüsünü modele yazmasın diye durur.
- Durdurma anahtarını süre ve sahip olmadan açmak. Anahtar unutulursa model karardan çıkmış kalır.

!!! tip "Bulutta yapmak"

Yönetilen yayın hattında geri alma ile eğitimi iki ayrı iş kimliği yapın. Tek iş, yavaş eğitimi hızlı geri almanın önüne koyar. İş kimliği, alarmın olay numarasıyla etiketlenir.

## Kontrol

- [ ] Beş aksiyon adını ve eğitim kapısını yazdım.
- [ ] Geri almanın eğitimden önce gelebildiğini runbook'a koydum.
- [ ] Durdurma anahtarına süre, sahip ve dönüş onayı ekledim.

## Daha fazlası

- [Alertmanager](https://prometheus.io/docs/alerting/latest/alertmanager/)
- [Google SRE: Monitoring](https://sre.google/sre-book/monitoring-distributed-systems/)
- [Alarm tasarımı](alarm.md)
- [Olay yönetimi](olay.md)
