---
title: "Modül 02.6 — Docker"
description: "Çok aşamalı, önbelleğe uygun ve ayrıcalıksız bir eğitim imajının katman düzenini kurar."
tags: [docker, imaj, cuda, guvenlik]
level: temel
duration: "35 dk"
---

# Modül 02.6 — Docker

!!! abstract "Bu bölümde"

    - Her derlemede baştan inen devasa bir imajın eğitim takvimini nasıl kilitlediğini görürsünüz.
    - Katman sırası, çok aşamalı derleme ve yok sayma dosyasının önbelleği nasıl koruduğunu öğrenirsiniz.
    - Ayrıcalıksız kullanıcı ve hızlandırıcı tabanı ile çalıştırılabilir bir imaj üretip boyutunu ölçersiniz.

## Neden

Gece derlemesi kırk dakika sürer. Dockerfile, önce kaynak kodunu kopyalar, sonra bağımlılığı kurar. Tek satırlık bir yorum, bağımlılık katmanını da geçersiz kılar ve ağır sayısal tekerlekler her seferinde iner. İmaj sekiz gigabayta yaklaşır çünkü derleme araçları ve paket önbelleği son katmanda kalmıştır. Süreç kök kullanıcıyla açılır; bir bağımlılık açığı, düğümün tamamına yazabilir.

İyi bir imaj, değişim hızına göre sıralanır. Seyrek değişen taban ve kilitli bağımlılık alta, sık değişen kaynak üste konur. Derleme araçları son imaja taşınmaz. Çalışma kullanıcısı ayrıcalıksızdır. Hızlandırıcı gereken iş, kullanıcı alanı sürücüsüyle uyumlu bir taban seçer; gerekmeyen iş o tabanı taşımaz.

## Kavram

İmaj, üst üste binen salt okunur katmanların adıdır. Her talimat yeni bir katman üretir. Önbellek, talimat ve o talimatın bağlamı değişmedikçe katmanı yeniden kullanır. Bağlam, yok sayma dosyasıyla daraltılır. Veri dökümü, sanal ortam ve defter çıktısı bağlama girmez.

Çok aşamalı derleme iki imajı ayırır. Birinci aşama bağımlılığı ve gerekirse derlenen uzantıyı kurar. İkinci aşama yalnız çalışma anında gereken dosyaları kopyalar. Derleyici, başlık dosyaları ve paket önbelleği ikinci aşamada yoktur. Sonuç hem küçük hem de saldırı yüzeyi dar bir imajdır.

Kullanıcı ve dosya sistemi çalışma anının parçasıdır. Süreç, imajın içinde kök olmayan bir kimlikle başlar. Yazılabilir yol yalnız geçici dizin ve açıkça bağlanan bir birimdir. Sır, imaj katmanına `ENV` ile yazılmaz; çalışma anında bağlanır. Katman herkese dağıtılan bir dosyadır, sır ise değildir.

Hızlandırıcı tabanı ayrı bir karardır. Eğitim işi aygıt kütüphanesine ihtiyaç duyuyorsa taban imaj o kullanıcı alanını taşır. Skor servisi aynı kütüphaneyi taşımıyorsa daha ince bir taban seçer. İki imaj aynı kilit dosyasından kurulur; tabanları farklı olabilir. Böylece servis düğümü eğitim düğümünün ağırlığını çekmez.

```mermaid
flowchart LR
  A["Taban imaj"] --> B["Kilitli bağımlılık"]
  B --> C["Kaynak kod"]
  C --> D["Çalışma aşaması"]
  D --> E["Ayrıcalıksız kullanıcı"]
  E --> F["Çalışan süreç"]
```

**Nasıl okunur?** Ok, taban imajın üstüne önce kilitli bağımlılığın, sonra kaynak kodun geldiğini gösterir. Çalışma aşaması derleme araçlarını bırakır ve süreç ayrıcalıksız kullanıcıyla açılır.

![Docker katman önbelleği](../assets/svg/s02-1-docker-katman.svg)

*Şekil. Bağımlılık katmanı kaynak kodun altında durur; kod değişince yalnız üst katman yeniden kurulur.*


Derleme komutları Docker Engine içindir. Aynı dosya, kök kullanıcı yerine bir `USER` satırı ve çok aşamalı `FROM` ile yürür. Çok servisli yerel yığın [Compose](compose.md) sayfasındadır. Hızlandırıcı kullanıcı alanı için NVIDIA Container Toolkit belgeleri resmi kaynaktır. Sürüm pinleri [sürüm tablosunda](../ek/surum-tablosu.md) durur.

## Uygulama

Aşağıdaki dosya bağımlılığı ayrı katmanda kurar, çalışma aşamasına yalnız ortamı taşır ve süreci ayrıcalıksız başlatır.

=== "Yerel"

    ```dockerfile
    FROM python:3.11-slim AS derleme
    WORKDIR /app
    COPY pyproject.toml uv.lock ./
    RUN pip install --no-cache-dir uv && uv sync --frozen --no-dev

    FROM python:3.11-slim AS calisma
    WORKDIR /app
    RUN useradd --create-home --uid 10001 egitim
    COPY --from=derleme /app/.venv /app/.venv
    COPY src ./src
    ENV PATH="/app/.venv/bin:${PATH}"
    USER egitim
    CMD ["egit"]
    ```

=== "Kubernetes"

    ```yaml
    apiVersion: v1
    kind: Pod
    metadata:
      name: egitim-deneme
    spec:
      securityContext:
        runAsNonRoot: true
        runAsUser: 10001
      containers:
        - name: egitim
          image: registry.ornek/dolandiricilik-egitim:gitsha
          command: ["egit"]
    ```

`python:3.11-slim` bu deponun taban çizgisidir; yama etiketi [sürüm tablosundan](../ek/surum-tablosu.md) seçilir. `.dockerignore` içinde `.venv`, `data/` ve `**/*.ipynb` dışarıda kalır. İmaj etiketi `latest` değil, commit kimliğidir.

!!! warning "Sık yapılan hata"

    `COPY . .` satırını bağımlılık kurulumundan önce koymak, her kaynak değişiminde tekerlek katmanını da baştan indirir.

    Kök kullanıcıyı bırakıp `USER` satırını yazmamak, süreç tablosunda uid 0 bırakır. Küme `runAsNonRoot` istiyorsa iş hiç açılmaz.

!!! tip "Bulutta yapmak"

    Yönetilen derleme, aynı Dockerfile'ı uzak önbellekle çalıştırır. Taban imaj kurum kayıt aynasından çekilir. Hızlandırıcı gereken iş tanımı, aygıt sayısını ve uyumlu tabanı birlikte ister. Servis imajı eğitim imajından ayrı etiketlenir; ikisi de commit kimliği taşır.

## Kontrol

Aşağıdaki maddeler, bu sayfanın tamamlandığını gösteren gözlemlerdir.

- [ ] Kaynak kodundaki tek satır değişiklik, bağımlılık katmanını yeniden indirmiyor.
- [ ] Çalışan sürecin kullanıcı kimliği 0 değil.
- [ ] Son imajda derleyici ve paket önbelleği yok; etiket commit kimliği taşıyor.

## Daha fazlası

- [Docker çok aşamalı derleme](https://docs.docker.com/build/building/multi-stage/)
- [NVIDIA Container Toolkit](https://docs.nvidia.com/datacenter/cloud-native/container-toolkit/latest/index.html)
