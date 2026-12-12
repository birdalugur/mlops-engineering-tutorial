---
title: "Modül 08.7 — Promotion kapıları"
description: "Metrik, dilim, gecikme kapıları ve insan onayını champion hareketinin önüne koyar."
tags: ["promotion", "kapı", "onay"]
level: orta
duration: "25 dk"
---

# Modül 08.7 — Promotion kapıları

!!! abstract "Bu bölümde"

    - Tek bir AUC sayısının dilimi gizlediği bir terfiyi görürsünüz.
    - Otomatik kapı listesini ve insan onayının yerini yazarsınız.
    - Kırmızı kapının alias'ı hareket ettirmediğini fonksiyonda görürsünüz.

## Neden

Gece eğitimi AUC 0,84 ile biter. Eşik 0,80 olduğu için iş challenger'ı champion yapar. Sabah bir bölge diliminde AUC 0,61'dir. Ortalama, o dilimi örtmüştür. Gecikme p95 de 90 ms'dir, SLO (hizmet düzeyi hedefi) 50 ms yazıyordu ama kapı gecikmeyi okumamıştır. İnsan onayı yoktur çünkü otomatik işin hizmet hesabı champion alias'ını kendisi taşır.

Terfi, tek sayının coşkusu değildir. Kapılar sırayla kapanır: genel metrik, seçilen dilim, gecikme veya bellek, sonra insan. Biri kırmızıysa alias challenger'da kalır veya hiç oluşmaz. Champion hareketi bir kimlik ister. Bu kimlik, metriğin sahibi olan kişinin veya nöbetçinin hesabıdır.

## Kavram

Otomatik kapı ölçülebilir bir eşiktir. Genel AUC veya işin seçtiği asıl metrik birinci kapıdır. Dilim kapısı, ürünün önemsediği bir grupta metriğin ayrı bir eşiğin üstünde olmasını ister. Eşik, hukuki bir kota olarak bu sayfada uydurulmaz. Ürün sahibi eşiği karar kaydına yazar. Gecikme kapısı, paket servis edilerek ölçülür. Dosya küçük diye servis hızlı sayılmaz. Yük testi veya en az bir duman ölçümü p95 yazar. Adalet ölçümü bir dilim metriğidir. Ayrıntılı çerçeve bu kursun test modülündedir. Burada gereken, kırmızı dilimin terfiyi durdurmasıdır.

İnsan kapısı, otomatik liste boşaldıktan sonra açılır. Onaylayan, eğitim işinin hizmet hesabı olamaz. Onay olayı saat, kimlik, sürüm numarası ve kapı raporunun URI'sini taşır. Red de bir olaydır ve challenger'da bekleyen numarayı champion yapmaz. Acil bir düzeltme yine aynı kapılardan geçer. Kapıyı atlayan bir yönetici kısayolu, ertesi denetimde iz bırakmadığı için kapalıdır.

Kapı raporu registry sürümüne yazılır. Servis bu raporu okumaz, alias'ı okur. Alias'ın hareket etmiş olması, raporun yeşil olduğunu gösterir. Rapor kayıpsa hareket geçersiz sayılır ve [rollback](rollback.md) önceki numaraya döner. Orkestrasyon modülündeki kalite kapısı bu listenin ilk halkasıdır. Bu sayfa halkaları çoğaltır ve insanı ekler.

```mermaid
flowchart LR
  A["Genel metrik"] --> B["Dilim"]
  B --> C["Gecikme"]
  C --> D["İnsan onayı"]
  D --> E["Champion"]
```

Nasıl okunur? Kapılar soldan sağa sırayla kapanır. İnsan onayı champion'dan hemen öncedir. Dilim kutusunu atlayan bir ok yoktur.

![Terfi gerekçesinin kartta durması](../assets/svg/s08-2-model-card.svg)

*Şekil. Onay, karttaki sınır cümlesiyle çelişen bir kullanımı champion yapmaz.*

## Uygulama

Fonksiyon kırmızı kapıların adlarını döndürür. Liste boş değilse alias güncellenmez. Eşikler örnektir, ürün kararınızdaki sayılarla değiştirilir.

```python
def kirmizi_kapilar(olcum: dict) -> list[str]:
    red = []
    if olcum["auc"] < 0.80:
        red.append("auc")
    if olcum["dilim_auc"] < 0.75:
        red.append("dilim")
    if olcum["p95_ms"] > 50:
        red.append("gecikme")
    return red
```

AUC 0,84, dilim 0,61, p95 40 ise dönüş `['dilim']` olur ve champion çağrısı yapılmaz. Üç eşik de geçilirse liste boştur ve insan onayı istenir. Onaylayan boşsa champion fonksiyonu [registry](registry.md) sayfasındaki gibi reddeder. Hizmet hesabı onaylayan alanına yazılmaz.

!!! warning "Sık yapılan hata"

    - Yalnızca ortalama AUC ile champion taşımak. Dilim ve gecikme kapısı aynı rapordadır. Biri kırmızıysa liste boş değildir.
    - Eğitim işinin kimliğini onaylayan yapmak. Onay olayı insan hesabı, saat ve rapor URI'si taşır.

!!! tip "Bulutta yapmak"

    Bulutun model kaydı onay akışı sunuyorsa insan kapısı orada durur, otomatik kapılar yine sizin işinizdedir. Sunmuyorsa MLflow alias'ını bir CI ortam koruması (environment protection) ile kilitleyin. Ortam koruması bulut hesabı açmadan da GitHub üzerinde kurulabilir. Ayrıntı CI modülündedir.

## Kontrol

- [ ] Dilim metriği kırmızı olan bir sürümün champion alias'ı değişmez.
- [ ] Champion olayında onaylayan bir insan kimliğidir ve rapor URI'si doludur.
- [ ] Gecikme ölçümü paket servis edilerek alınmıştır, dosya boyutundan tahmin edilmemiştir.

## Daha fazlası

- [MLflow Model Registry](https://mlflow.org/docs/latest/ml/model-registry/)
- [GitHub ortam koruması](https://docs.github.com/en/actions/deployment/targeting-different-environments/using-environments-for-deployment)
