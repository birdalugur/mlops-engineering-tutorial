---
title: "Modül 02.8 — 12-Factor ve sırlar"
description: "Yapılandırma, bağımlılık ve sırrı imajdan ayırıp çalışma anında bağlanan bir sözleşmeye çevirir."
tags: [12-factor, sir, yapilandirma, ortam]
level: temel
duration: "25 dk"
---

# Modül 02.8 — 12-Factor ve sırlar

!!! abstract "Bu bölümde"

    - Parolanın imaj katmanına yazıldığı günün neden geri alınamadığını görürsünüz.
    - On iki faktörün makine öğrenmesi işine düşen yapılandırma, bağımlılık ve günlük maddelerini ayırırsınız.
    - Sırrı çalışma anında bağlayıp kod ile yapılandırmayı ayrı kanallarda tutarsınız.

## Neden

Bir eğitim imajı, nesne deposu anahtarını `ENV` satırıyla katmana yazar. İmaj kayıtta paylaşılır, anahtar log toplayıcısına ve geliştirici makinesine dağılır. Anahtar döndürülünce eski imaj hâlâ eski anahtarı taşır. Ekip imajı yeniden derlemek zorunda kalır ve hangi işlerin sızmış anahtarı kullandığı belirsiz kalır.

On iki faktör, bu bağı sıkılaştırır. Kod bir yerde, yapılandırma başka bir yerde, sır üçüncü bir yerde durur. Aynı imaj, geliştirme ve üretimde aynı kalır; değişen, çalışma anında bağlanan değerlerdir. Günlükler standart çıkışa akar. Süreçler durum tutmaz, durum dış depodadır.

## Kavram

Uygulama, kod ile yapılandırmanın birleşimidir. Kod depoya girer, yapılandırma ortama girer. Ortam, o çalıştırmanın kimliğidir: veri yolu, tohum, kayıt sunucusu adresi, kova adı. Bu değerler imajın içinde derlenmez. Böylece aynı imaj iki kovaya, iki tohumla bakabilir.

Sır, yapılandırmanın gizli alt kümesidir. O da çalışma anında bağlanır ve katmana yazılmaz. Bağlama, dosya veya ortam üzerinden olabilir; kaynak bir sır deposudur. Süreç sırrı yalnız bellekte tutar, günlüğe basmaz, hata mesajına gömmez. Döndürme, imajı yeniden derlemeden yeni bağımlılığı verir.

Bağımlılıklar açık ilan edilir ve sisteme önceden kurulmuş paketlere güvenilmez. Çalışma anı, kilit dosyasındaki ağacı taşır. Günlükler dosyaya değil, standart çıkışa yazılır; toplama işi platformundur. Yönetim işleri, tek seferlik bir süreç olarak aynı imaj ve aynı yapılandırmayla çalışır.

Makine öğrenmesinde bu ilke üç yere özellikle oturur. Veri yolu yapılandırmadır. Model gövdesi imajın içinde derlenmez, artefakt deposundan çekilir. Eğitim ile servis aynı kodu taşıyabilir ama aynı sırra ve aynı kova adına sahip olmak zorunda değildir. Ayrım, çalışma anında bağlanan değerlerle kurulur.

```mermaid
mindmap
  root((OnIkiFaktor))
    Kod
    Bagimlilik
    Yapilandirma
    Sir
    Gunluk
    Surec
```

**Nasıl okunur?** Kök, on iki faktörün bu modülde kullanılan altı maddesini yan yana koyar. Kod, bağımlılık ve süreç imaja aittir. Yapılandırma, sır ve günlük akışı çalışma anında bağlanır.

![Kilit dosyası infografiği](../assets/svg/s02-3-lockfile.svg)

*Şekil. Bağımlılık kilidi imajın parçasıdır; parola ve kova adı bu kilidin içine girmez.*


İlkenin kaynağı 12-factor uygulamasıdır. Kubernetes tarafında sır nesnesi, yapılandırma haritasından ayrı tutulur. İmajın `USER` satırı [Docker](docker.md) sayfasında, yerel yığın [Compose](compose.md) sayfasındadır. Sözlük maddeleri [sözlükte](../ek/sozluk.md) durur.

## Uygulama

Sır dosyadan okunur ve günlüğe yazılmaz. Eksik bağ, işin başında kesilir.

=== "Yerel"

    ```python
    import os
    from pathlib import Path


    def kova_ayari() -> dict[str, str]:
        anahtar_yolu = Path(os.environ["NESNE_ANAHTAR_DOSYASI"])
        anahtar = anahtar_yolu.read_text(encoding="utf-8").strip()
        if not anahtar:
            raise RuntimeError("bos sir")
        return {
            "kova": os.environ["NESNE_KOVA"],
            "anahtar": anahtar,
        }
    ```

=== "Kubernetes"

    ```yaml
    apiVersion: v1
    kind: Pod
    metadata:
      name: egitim
    spec:
      containers:
        - name: egitim
          image: registry.ornek/dolandiricilik-egitim:gitsha
          env:
            - name: NESNE_KOVA
              valueFrom:
                configMapKeyRef:
                  name: egitim-ayar
                  key: NESNE_KOVA
            - name: NESNE_ANAHTAR_DOSYASI
              value: /var/run/secrets/nesne/anahtar
          volumeMounts:
            - name: nesne-sir
              mountPath: /var/run/secrets/nesne
              readOnly: true
      volumes:
        - name: nesne-sir
          secret:
            secretName: nesne-anahtar
    ```

Kova adı ConfigMap'tedir, anahtar Secret'tadır. İkisini aynı nesneye koymak, yapılandırmayı okuyan herkese sırrı da verir. Uygulama anahtarın değerini bilgi günlüğüne basmaz.

!!! warning "Sık yapılan hata"

    `ENV NESNE_ANAHTARI=...` satırını Dockerfile'a yazmak, sırrı katmanın tarihine gömer. Katman silinse bile kayıtta kalan eski imaj anahtarı taşımaya devam eder.

    Sırrı hata ayıklama için standart çıkışa basmak, log toplayıcısını sır deposuna çevirir. Döndürme gününde eski günlükler hâlâ eski anahtarı içerir.

!!! tip "Bulutta yapmak"

    Kısa ömürlü kimlik, dosyadaki uzun ömürlü anahtarın yerini alır. İş yükü bir rol üstlenir, nesne deposu o role kova izni verir, uygulamaya parola verilmez. Yerel yığında dosya bağımlılığı kullanılır çünkü rol mekanizması yoktur. İki ortamda da sır imaja yazılmaz.

## Kontrol

Aşağıdaki maddeler, bu sayfanın tamamlandığını gösteren gözlemlerdir.

- [ ] İmaj katmanında parola, anahtar veya üretim bağlantı dizesi yok.
- [ ] Kova adı ile anahtar ayrı nesnelerden bağlanıyor.
- [ ] Eksik sır, eğitim döngüsü başlamadan süreç çıkış koduyla duruyor.

## Daha fazlası

- [The Twelve-Factor App](https://12factor.net/)
- [Kubernetes Secret belgesi](https://kubernetes.io/docs/concepts/configuration/secret/)
