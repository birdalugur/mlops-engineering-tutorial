---
title: "Modül 02 — Mühendislik Temelleri"
description: "Üretim ML kodunu paket, kilit dosyası, test ve konteynerle tekrarlanabilir bir komuta bağlar."
tags: [temeller, python, docker, git]
level: temel
duration: "20 dk"
---

# Modül 02 — Mühendislik Temelleri

!!! abstract "Bu bölümde"

    - Aynı veri ve aynı kodun neden başka bir makinede başka metrik ürettiğini somut bir sahnede görürsünüz.
    - Kod, ortam ve yürütme sözleşmelerinin sonraki veri ve deney modüllerine nasıl zemin olduğunu bağlarsınız.
    - Modül sonunda klonlanan repodan tek komutla aynı metriğin alınması hedefini netleştirirsiniz.

## Neden

Cuma akşamı dolandırıcılık ekibi notebook'ta F1 skorunu iki puan yukarı taşımış görünür. Pazartesi sabahı aynı CSV, başka bir geliştiricinin makinesinde farklı bir skor basar. Hücrelerin çalışma sırası kayıtlı değildir, rastgelelik tohumu yalnız bir kütüphanede sabittir, bağımlılıklar kilitlenmemiştir. Üretim imajı elle kurulduğu için her derleme farklı bir tekerlek çözer. Ekip, farkın modelden mi yoksa ortamdan mı geldiğini ayıramaz ve yayın durur.

Bu modül o boşluğu kapatır. Kaynak ağacı kurulabilir bir paket olur, bağımlılıklar kilit dosyasına yazılır, testler birleşmeden önce kapı olur, imaj katmanları önbelleğe uygun sıralanır ve eğitim tek bir komuta iner. Amaç daha parlak bir skor göstermekten çok, aynı girdiyle aynı artefaktı üreten bir taban kurmaktır. Veri sözleşmesi, Feature Store (eğitim ile servisin paylaştığı özellik deposu) ve deney kaydı bu tabanın üstüne oturur.

## Kavram

Tekrarlanabilir bir öğrenme sistemi üç sözleşmeye dayanır. Kod sözleşmesi giriş noktalarını, yapılandırmayı ve saf hesap fonksiyonlarını ayırır. Keşif yüzeyi serbest kalabilir; üretim yolu ise tek bir komut satırından yürür. Ortam sözleşmesi yorumlayıcıyı, sistem kitaplıklarını ve derleme araçlarını birlikte kilitler. Yürütme sözleşmesi süreçlerin gizli dosyalara değil, açık kapılara ve ortam değişkenlerine konuşmasını ister.

Bu üçü eksikken metrik karşılaştırması yorumlanamaz. İki deneme farklı sayısal kitaplık derlemesi, farklı iş parçacığı sayısı veya farklı dosya yoluyla eğitildiyse aradaki farkın modele ait olduğu söylenemez. Denetim de zayıflar: hangi komutun hangi artefaktı ürettiği, sürecin hangi kullanıcıyla yürüdüğü ve sırların imaja gömülü olup olmadığı kayıt dışında kalır.

Mühendislik temeli, sonraki yaşam döngüsünün taşıyıcısıdır. Veri sürümü bir komutla çekilir, özellik tablosu aynı imajda üretilir, deney kaydı aynı ortam değişkenleriyle yazılır, sürekli entegrasyon aynı testleri kapıda çalıştırır. CI/CD/CT (sürekli entegrasyon, sürekli dağıtım ve sürekli eğitim) zinciri, bu komutlar kararlı değilse her koşuda elle tamir edilir.

Konteyner, paketlemenin işletim sistemi sınırını çizer. Sayısal kitaplıklar, hızlandırıcı kullanıcı alanı ve yorumlayıcı aynı katman yığınında durur. Seyrek değişen taban alta, sık değişen kod üste yazılır. Süreç ayrıcalıksız bir kullanıcıyla yürür. Dosya sistemi, yazılması gerekmeyen yollarda salt okunur tutulur. Sırlar imaj katmanına değil, çalışma anında bağlanan bir depoya konur.

```mermaid
flowchart LR
  A["Kaynak ağacı"] --> B["Kilitli ortam"]
  B --> C["Test kapısı"]
  C --> D["İmaj"]
  D --> E["Eğitim komutu"]
  E --> F["Aynı metrik"]
```

**Nasıl okunur?** Ok soldan sağa, kaynak ağacının kilitli ortam ve test kapısından geçerek imaja, oradan eğitim komutuna bağlandığını gösterir. Aynı metrik, bu halkanın her adımı sabit kaldığında beklenen çıktıdır.

![Modül 02 kapak görseli](../assets/svg/s02-banner.svg)

*Şekil. Mühendislik temelleri paket, kalite kapısı ve konteyneri tek hatta toplar.*

![Modülün kurstaki yeri](../assets/svg/s02-konum.svg)

*Şekil. Modül 02, girişin hemen ardından durur; sistem tasarımı, veri ve deney modülleri bu temele oturur.*

![Docker katman önbelleği](../assets/svg/s02-1-docker-katman.svg)

*Şekil. Seyrek değişen taban katmanları altta, sık değişen uygulama kodu üstte durur; önbellek bozulan katmandan itibaren yeniden kurulur.*


Sayfalar bu sözleşmeyi parçalara ayırır. [Python proje yapısı](python-proje.md) kurulabilir ağacı, [kod kalitesi](kod-kalitesi.md) kapıyı, [Docker](docker.md) imajı, [Docker Compose](compose.md) ise deney sunucusuyla nesne deposunu aynı makinede ayağa kaldırır. Sürüm pinlerinin dökümü [sürüm tablosundadır](../ek/surum-tablosu.md). Terimler için [sözlüğe](../ek/sozluk.md) bakabilirsiniz. Modülün kapanış ölçütü [kontrol listesinde](kontrol-listesi.md) durur.

## Uygulama

Depo kökünden eğitim, tek giriş noktasıyla çağrılır. Aşağıdaki fonksiyon veri yolunu ve tohumu ortamdan okur; dosya yoksa çağırana açık bir hata bırakır.

=== "Yerel"

    ```python
    import os
    from pathlib import Path


    def egitim_ayari() -> dict[str, str]:
        veri = os.environ["EGITIM_VERISI"]
        tohum = os.environ.get("TOHUM", "42")
        if not Path(veri).is_file():
            raise FileNotFoundError(veri)
        return {"veri": veri, "tohum": tohum}
    ```

=== "Kubernetes"

    ```yaml
    apiVersion: v1
    kind: ConfigMap
    metadata:
      name: egitim-ayar
      labels:
        app: dolandiricilik-egitim
    data:
      TOHUM: "42"
      EGITIM_VERISI: "/veri/egitim.parquet"
    ```

ConfigMap sır tutmaz. Parola ve erişim anahtarı ayrı bir Secret nesnesinde, imaj katmanının dışında kalır. Yerel çalıştırmada aynı anahtarlar kabuğun ortamında durur; değerler depoya yazılmaz.

!!! warning "Sık yapılan hata"

    Notebook hücresindeki kurulum satırı kilit dosyasına geçmez. Ertesi gün çözücü başka bir sürüm indirir ve metrik sessizce kayar.

    İmajın son katmanına tüm kaynak ağacını kopyalamak, tek satırlık bir değişiklikle taban katmanların önbelleğini de düşürür. Derleme süresi uzar, ekip önbelleği kapatmaya başlar.

!!! tip "Bulutta yapmak"

    Aynı Dockerfile ve aynı kilit dosyası, yönetilen bir derleme hizmetinde de yürür. Katman önbelleği uzak bir kayıtta durur, imaj küme düğümüne oradan çekilir. Yerelde doğruladığınız eğitim komutunu bulutta aynı ortam değişkenleriyle çalıştırın. Metrik sapması görürseniz önce tohumu, iş parçacığı sayısını ve veri dosyasının özetini karşılaştırın.

## Kontrol

Aşağıdaki maddeler, bu sayfanın tamamlandığını gösteren gözlemlerdir.

- [ ] Başka bir makine repoyu klonlayıp kilit dosyasından aynı ortamı kurabiliyor.
- [ ] Eğitim komutu tek giriş noktasından metriği yazıyor ve ikinci çalıştırmada aynı sayıyı veriyor.
- [ ] İmaj ayrıcalıksız kullanıcıyla açılıyor ve sırlar imaj katmanında görünmüyor.
- [ ] Biçim ve tip kontrolü, birleşmeden önce sürekli entegrasyon kapısında çalışıyor.

## Daha fazlası

- [Python paketleme kılavuzu](https://packaging.python.org/en/latest/)
- [Docker çok aşamalı derleme](https://docs.docker.com/build/building/multi-stage/)
