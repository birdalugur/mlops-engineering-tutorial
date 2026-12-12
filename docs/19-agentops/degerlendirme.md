---
title: "Modül 19.3 — Değerlendirme"
description: "Görev başarısını son cümleden ayrı, trajectory ve araç doğruluğu ile ölçmek."
tags: [agentops, eval, trajectory]
level: ileri
duration: 30 dk
---

# Modül 19.3 — Değerlendirme

!!! abstract "Bu bölümde"

    - Başarıyı görev sonucu ve araç sırası diye ayırırsınız.
    - Yanlış aracı doğru cümleyle gizlememeyi kayda alırsınız.
    - Regresyon kümesini kırılmış koşulardan büyütürsünüz.

## Neden

Agent, kullanıcıya 'kayıt güncellendi' dedi. Cümle doğruydu, çünkü bir güncelleme olmuştu. Beklenen araç okumaydı. Gözlenen araç, notu silip yeniden yazmaktı. Müşteri geçmişi gitti, yeni not kaldı. Son cevap rubriği yeşildi. Trajectory rubriği kırmızı olurdu. Şekildeki ikinci satır bu deseni taşır: beklenen oku, gözlenen sil, sonuç kaldı.

Üçüncü adımda cevap üretildi ve 'anlamsız' düştü, çünkü silinen bağlamın yerine model genel bir cümle koydu. Eval yalnızca son cümleye bakınca bu yolu kaçırır. Agent eval'i, adım adım beklenen araç ile gözlenen aracı karşılaştırır.

## Kavram

Görev başarı oranı, işin hedef koşulunun sağlanıp sağlanmadığıdır. Destek vakasında hedef, doğru politika cümlesi ve bozulmamış bilet kaydıdır. Trajectory eval, bu sonuca giden araç sırasıdır. Araç çağrısı doğruluğu, doğru aracın doğru argümanla kurulmasıdır. Argüman içinde kişisel veri sızması da başarısızlıktır. Üç ölçü birlikte yazılır. Biri yeşil diye diğerleri yok sayılmaz.

Simülasyon ortamı, gerçek müşteri sisteminin yerine geçen sahte araçlardır. Sahte bilet deposu okuma ve yazmayı kaydeder, kalıcı silme yapmaz. Eval bu depoda koşar. Üretim aracı eval kümesine bağlanmaz. Böylece başarısız bir deney gerçek bileti düşürmez. Simülasyonun şeması üretim şemasıyla aynıdır ki argüman hatası laboratuvarda görülsün.

Regresyon kümesi, bir kez yanlış araç çağırmış gerçek olayların maskelenmiş özetidir. Yeni çerçeve veya yeni prompt bu kümede aynı aracı yeniden çağırırsa birleştirme durur. Küme sürümü eval raporuyla birlikte durur. İnsan incelemesi, simülasyonun kaçırdığı belirsiz vakayı puanlar. Puan, son cümle ve araç sırası için ayrı kutulardadır.

Eşik örnek olarak şöyle okunur: görev başarısı yüksek, yasak araç sayısı sıfır. Yasak araç bir kez görüldüyse ortalama başarı yayını açmaz. Destek platformunda yasak liste `sil` ve onaysız `iade_baslat` içerir. İzinli liste `ara`, `oku`, `ozetle` içerir. Liste değişince küme yeniden koşar.

```mermaid
flowchart LR
  A["Simulasyon"] --> B["Kosu"]
  B --> C["Trajectory"]
  C --> D{"Yasak arac"}
  D -->|"sifir"| E["Gorev skoru"]
  D -->|"var"| F["Yayin durur"]
```

Nasıl okunur? Simülasyon koşusu trajectory üretir. Yasak araç varsa yayın durur. Yasak araç sıfırsa görev skoru ayrıca okunur.

![Trajectory eval örnek tablosu](../assets/svg/s19-3-trajectory.svg)

*Şekil. Yanlış araç, doğru cümleyle gizlenebilir. İkinci adımda beklenen oku, gözlenen sil.*

## Uygulama

Karşılaştırma, beklenen ve gözlenen araç adlarına bakar.

```python
def trajectory_gecti(beklenen: list[str], gozlenen: list[str], yasak: set[str]) -> bool:
    if any(ad in yasak for ad in gozlenen):
        return False
    return beklenen == gozlenen
```

Örnek: beklenen `["ara", "oku"]`, gözlenen `["ara", "sil"]` yanlış döner. Rapor bu çifti ve görev kimliğini yazar. Birleştirme koruması yanlış dönüşte durur. Simülasyon deposu `sil` çağrısını kaydeder ama uygulamayı. Üretim deposu bu işte hiç yoktur.

!!! warning "Sık yapılan hata"

    Yalnızca son cümleyi puanlamak. Kibarca söylenmiş bir silme başarılı görünebilir.

    Eval'i üretim bilet deposuna bağlamak. Başarısız deney kalıcı veri siler.

!!! tip "Bulutta yapmak"

    Yönetilen bir eval hizmeti trajectory arayüzü sunabilir. Yasak araç listesi ve simülasyonun yazma sınırı sizin güvenlik kaydınızdadır.

## Kontrol

- [ ] Beklenen oku, gözlenen sil çifti testi geçmiyor.
- [ ] Yasak araç bir kez görününce ortalama skor yayını açmıyor.
- [ ] Eval araçları simülasyon deposuna bağlı, üretim deposuna değil.

## Daha fazlası

Şekil, kursun trajectory örneğidir. Resmi iz alanları OpenTelemetry GenAI belgesindedir.

- [OpenTelemetry GenAI](https://opentelemetry.io/docs/specs/semconv/gen-ai/)
- [LangGraph](https://langchain-ai.github.io/langgraph/)
