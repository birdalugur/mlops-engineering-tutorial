---
title: "Modül 02.7 — Docker Compose"
description: "Deney kaydı, ilişkisel depo ve nesne deposunu tek komutla yerel bir yığında ayağa kaldırır."
tags: [compose, mlflow, minio, postgres]
level: temel
duration: "30 dk"
---

# Modül 02.7 — Docker Compose

!!! abstract "Bu bölümde"

    - Dosya sistemine yazan bir deney kaydının neden ekipçe paylaşılamadığını görürsünüz.
    - Kayıt sunucusu, ilişkisel depo ve nesne deposunun görev ayrımını kurarsınız.
    - Sağlık kapısından geçen yığını tek komutla açıp eğitim istemcisini ona bağlarsınız.

## Neden

İki geliştirici aynı hafta eğitim çalıştırır. Biri skorları kendi dizüstü diskindeki bir klasöre yazar, diğeri başka bir klasöre. Cuma günü hangi çalıştırmanın kazandığı dosya adından okunamaz. Nesne deposu da yoktur; model dosyası makine kapanınca kaybolur. Üretim, 'notebook'taki o skor' cümlesine bağlanır.

Yerel yığın bu üçlüyü tek komutta açar. Kayıt sunucusu metadatasını ilişkisel depoya, artefaktı nesne deposuna yazar. İstemci yalnız sunucu adresini bilir. Makine yeniden açılınca aynı tanım aynı servisleri kaldırır. Böylece ekip, daha sonra kümede kuracağı düzenin küçük bir kopyasında çalışır.

## Kavram

Çok süreçli bir yığın, her sürecin tek işi olduğu bir sözleşmedir. Kayıt sunucusu çalıştırma metadatasını kabul eder. İlişkisel depo o metadatanın sorgulanabilir halini tutar. Nesne deposu ağır dosyaları tutar. Hiçbiri diğerinin disk düzenini bilmez; aralarında adres ve kapı vardır.

Açılış sırası sağlığa bağlıdır. İlişkisel depo bağlantı kabul etmeden kayıt sunucusu şemasını kuramaz. Nesne kovası oluşmadan artefakt yazılamaz. Sağlık koşulu, sürecin başlamasını değil, kapının cevap vermesini bekler. Eğitim istemcisi ancak bu kapılar açıkken çalıştırma açar.

Ağ adı, servis adıdır. İstemci `localhost` üzerinden değil, yığın içindeki servis adı üzerinden konuşur. Kapı yayınlanacaksa yalnız geliştirici makinesine yayınlanır. Sırlar tanım dosyasında düz metin üretim parolası olarak durmaz; yerel geliştirme parolası ayrı bir dosyadan gelir ve depoya giren örnek, üretim sırrı değildir.

Tek komut, yığının istenen halidir. Komut kalkışı, sağlığı ve kapanışı aynı tanımdan yürütür. Tanım değişince yığın bilinçli olarak yeniden kurulur. Elle açılmış artık süreçler tanımın dışında kaldığı için eğitim istemcisi onları kullanmaz.

```mermaid
flowchart LR
  A["Eğitim istemcisi"] --> B["Kayıt sunucusu"]
  B --> C["İlişkisel depo"]
  B --> D["Nesne deposu"]
  E["Sağlık kapısı"] --> B
```

**Nasıl okunur?** İstemci yalnız kayıt sunucusuna konuşur. Sunucu metadatasını ilişkisel depoya, artefaktı nesne deposuna yazar. Sağlık kapısı, istemcinin sunucuya gitmesinden önce bu iki bağımlının hazır olduğunu doğrular.

![Docker komut özeti](../assets/svg/cs-docker.svg)

*Şekil. İmaj derleme ve konteyner çalışma komutları, Compose yığınının yanında duran kısa referanstır.*


Aralık 2026 çizgisinde kayıt sunucusu MLflow 3.18.1 olabilir; pin [sürüm tablosunda](../ek/surum-tablosu.md) durur. İmaj etiketini bu sayfada uydurmayın, tablodaki satırı kullanın. İzlenen alanların anlamı [deney takibi](../06-deney-takibi/mlflow-tracking.md) modülündedir. Ağ sağlığı [Linux ve ağ](linux.md) sayfasındaki uçlarla aynı sözleşmeyi taşır.

## Uygulama

Aşağıdaki tanım üç servisi sağlık koşuluyla kaldırır. İmaj etiketleri ortamdan gelir.

=== "Yerel"

    ```yaml
    services:
      postgres:
        image: ${POSTGRES_IMAGE}
        environment:
          POSTGRES_USER: mlflow
          POSTGRES_PASSWORD_FILE: /run/secrets/db
        healthcheck:
          test: ["CMD-SHELL", "pg_isready -U mlflow"]
          interval: 5s
          timeout: 3s
          retries: 10
      nesne:
        image: ${NESNE_IMAGE}
        command: ["server", "/data", "--console-address", ":9001"]
      tracking:
        image: ${TRACKING_IMAGE}
        depends_on:
          postgres:
            condition: service_healthy
        environment:
          MLFLOW_BACKEND_STORE_URI: postgresql+psycopg2://mlflow@postgres:5432/mlflow
        ports:
          - "127.0.0.1:5000:5000"
    ```

=== "Komut"

    ```bash
    docker compose -f labs/02-temeller/compose.yaml up -d
    curl -fsS http://127.0.0.1:5000/health | jq .
    docker compose -f labs/02-temeller/compose.yaml ps
    ```

Komutlar repo kökünden çalışır. `TRACKING_IMAGE` değeri MLflow 3.18.1 satırından gelir. Sağlık gövdesi dönmeden `egit` komutu çalıştırılmaz. Kapanış `docker compose -f labs/02-temeller/compose.yaml down` ile yapılır; veri birimini silmek ayrı ve bilinçli bir komuttur.

!!! warning "Sık yapılan hata"

    Kayıt sunucusunu SQLite dosyasına ve artefaktı konteyner içindeki yerel diske bağlamak, konteyner silinince hem metadatasını hem modeli yok eder.

    `depends_on` koşulunu sağlık yerine yalnız başlama anına bağlamak, veritabanı henüz bağlantı kabul etmezken sunucunun açılıp hemen kapanmasına yol açar.

!!! tip "Bulutta yapmak"

    Aynı üç rol yönetilen hizmetlere taşınır: ilişkisel hizmet, nesne kovası ve kayıt sunucusunun çalıştığı iş yükü. İstemcideki adres değişir, sözleşmenin kendisi değişmez. Kimlik, yerel parola dosyasının yerine kısa ömürlü bir rol alır. Yerelde sağlık ucu yeşil olmadan küme adresine geçmeyin.

## Kontrol

Aşağıdaki maddeler, bu sayfanın tamamlandığını gösteren gözlemlerdir.

- [ ] Üç servis tek tanımla kalkıyor ve kayıt sunucusu veritabanı sağlıklı olmadan hazır olmuyor.
- [ ] İstemci metadatasını ilişkisel depoya, model dosyasını nesne deposuna yazıyor.
- [ ] İmaj etiketleri sürüm tablosundan geliyor ve `latest` ile sabitlenmiyor.

## Daha fazlası

- [Docker Compose belgesi](https://docs.docker.com/compose/)
- [MLflow belgesi](https://mlflow.org/docs/latest/)
