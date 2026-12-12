---
title: "Modül 09.2 — GitHub Actions"
description: "Lint, birim testi, veri testi, duman eğitim ve imaj derlemesini önbellekli bir CI işinde toplar."
tags: ["github-actions", "ci", "pytest", "cache"]
level: orta
duration: "25 dk"
---

# Modül 09.2 — GitHub Actions

!!! abstract "Bu bölümde"

    - Önbelleksiz her push'un neden on dakika sürdüğünü görürsünüz.
    - CI işinin adımlarını ve duman eğitimin sınırını yazarsınız.
    - Çalışan bir workflow iskeletini kendi deponuza uyarlarsınız.

## Neden

Her pull request bağımlılığı baştan indirir, imajı katmansız derler ve on iki dakika sürer. Geliştirici testi yerelde atlar çünkü CI zaten koşacaktır, sonra CI kuyruğu şişer. Biri süreyi kısaltmak için veri testini siler. Şema kırığı birleşir. Süre kısalmıştır, kapı da kalkmıştır. Önbellek ve iş seçimi süreyi düşürür. Testi silmek süreyi yanlış yerden düşürür.

İkinci sorun izinlerdir. Workflow `contents: write` ile açılmıştır çünkü biri yorum yazmak istemiştir. İş, deponun tamamına yazabilir. CI'nın ihtiyacı okuma, paket önbelleği ve pull request olayıdır. Fazla izin, ele geçirilen bir bağımlılığın dalı değiştirmesine yol açar.

## Kavram

Workflow dosyası `.github/workflows` altındadır ve pull request olayında uyanır. Adımlar sırayla durur: checkout, Python kurulumu, önbellek, kurulum, lint, pytest, veri testi, duman eğitim, imaj derlemesi. Önbellek anahtarı kilit dosyasının özetidir. Kilit değişmeden bağımlılık yeniden inmez. İmaj derlemesi de katman önbelleği kullanır. Önbellek, testi atlamaz. Önbellek, aynı kilit için aynı tekerleği yeniden indirmez.

Duman eğitim, sabit bir küçük dosyayla bir epoch veya bir sklearn uydurmasıdır. Çıktısı bir metrik dosyasıdır, champion alias değildir. Veri testi, şema ve satır sayısı sözleşmesini o küçük dosyada da, prod şema dosyasında da kontrol eder. Şema dosyası depodadır. Tam veri depoda değildir. Böylece CI, veriye ihtiyaç duymadan sözleşmeyi kıran pull request'i kırmızı yapar.

İzinler en dar hâldedir. `contents: read` çoğu CI için yeter. Yorum yazan CML işi ayrı bir workflow'da `pull-requests: write` alır. İmaj iten iş ayrıdır ve bu sayfada itmez. İtme [CD](cd.md) sayfasındadır. Sır, `GITHUB_TOKEN` dışındaki uzun ömürlü anahtar olarak dosyaya yazılmaz. Üçüncü parti action sabit bir commit özüyle bağlanır. Dal etiketi, action'ın yarın değişmesine izin verir.

```mermaid
flowchart LR
  A["Checkout"] --> B["Önbellek"]
  B --> C["Lint ve test"]
  C --> D["Veri sözleşmesi"]
  D --> E["Duman eğitim"]
  E --> F["İmaj derle"]
```

Nasıl okunur? Adımlar tek yönde ilerler. Veri sözleşmesi duman eğitimden öncedir. İmaj derlemesi en sondadır ve alias güncellemez.

![CI çıktısının pull request üzerinde özetlenmesi](../assets/svg/s09-2-cml-rapor.svg)

*Şekil. Duman metriği iş günlüğünde kaybolmaz, yorumda da durur. Yorumun ayrıntısı CML dersindedir.*

## Uygulama

İskelet pull request'te uyanır, pip önbelleği kullanır ve pytest çalıştırır. İmaj itme adımı bu dosyada yoktur. Action sürümleri örnek pin'dir, deponuzdaki öz ile sıkılaştırılır.

=== "Yerel"

    ```yaml
    name: ci
    on:
      pull_request:
    permissions:
      contents: read
    jobs:
      test:
        runs-on: ubuntu-latest
        steps:
          - uses: actions/checkout@v4
          - uses: actions/setup-python@v5
            with:
              python-version: "3.12"
              cache: pip
          - run: python -m pip install -e ".[dev]"
          - run: python -m pytest -q
          - run: python -m hat.duman
    ```

İş yeşilse checkout, kurulum, pytest ve duman adımı bitmiştir. `hat.duman` küçük dosyayla metrik yazar, registry çağırmaz. Kırmızı pytest'te duman adımı çalışmaz. Önbellek anahtarı kilit dosyası değişince yenilenir. Labdaki dosya bu iskeletin lint ve veri testi eklenmiş halidir.

!!! warning "Sık yapılan hata"

    - Süreyi kısaltmak için veri sözleşmesi adımını silmek. Sözleşme, duman eğitimden ucuzdur ve şema kırığını birleşmeden yakalar.
    - Action'ı hareketli bir dal etiketine bağlamak. Pin, commit özüdür. Dal, yarın başka bir kodu çalıştırır.

!!! tip "Bulutta yapmak"

    GitHub barındırılan runner küçük CI için yeterlidir. Tam eğitim ve GPU bu workflow'a konmaz. Kurumsal self-hosted runner ayrı bir etikettedir ve [maliyet](maliyet-hiz.md) sayfasında seyrek işlere ayrılır. Bulut kimliği bu CI dosyasında istenmez. OIDC, itme işinin workflow'undadır.

## Kontrol

- [ ] Pull request işi `contents: read` izniyle açılır ve champion alias çağırmaz.
- [ ] Kilit dosyası değişmeden ikinci iş bağımlılığı önbellekten kurar.
- [ ] Şema bozulunca veri sözleşmesi adımı kırmızıdır, imaj derlenmez.

## Daha fazlası

- [GitHub Actions önbelleği](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#jobsjob_idstepscache)
- [actions/setup-python](https://github.com/actions/setup-python)
