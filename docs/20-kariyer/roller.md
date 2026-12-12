---
title: "Modül 20.1 — Rol manzarası"
description: "MLOps, platform, altyapı, LLMOps ve SRE for ML rollerini ilan metninden ayırmak."
tags: [kariyer, rol, platform]
level: giris
duration: 25 dk
---

# Modül 20.1 — Rol manzarası

!!! abstract "Bu bölümde"

    - Unvan yerine istenen sistemi okursunuz.
    - Platform rolü ile model rolünün çıktısını ayırırsınız.
    - LLM ve agent maddelerini çekirdek platformun yanına koyarsınız.

## Neden

Aynı hafta iki ilan 'MLOps' diyordu. Biri Feature Store, drift alarmı ve canary istiyordu. Diğeri GPU kuyruğu, Kubernetes operatörü ve maliyet etiketi istiyordu. Özgeçmiş tek metinse iki ilana da aynı sayfa gitti ve ikisi de zayıf göründü. Rol manzarası, metni ikiye ayırmayı öğretir.

Üçüncü ilan 'AI Platform' diyordu ve iç geliştirici portalı, şablon repo ve golden path istiyordu. Model eğitmek işin kendisi değildi. İş, başkalarının modeli güvenle çıkarmasıydı. Bu ayrım, capstone'da hangi ekseni derinleştireceğinizi seçtirir.

## Kavram

MLOps Engineer tipik olarak veri sözleşmesi, eğitim hattı, Model Registry, yayın ve drift ile konuşur. Kanıtı, uçtan uca bir modelin tekrar edilebilir yayınıdır. ML Platform Engineer, bu yolu self servis hale getirir: şablon, kota, gözlemlenebilirlik ve destek. Kanıtı, ikinci bir ekibin aynı yolu az yardımla yürümesidir. AI Platform Engineer ilanları buna LLM gateway, eval ve sır yönetimini ekleyebilir.

ML Infrastructure, düğüm havuzu, GPU, ağ ve depolama SLO'su konuşur. SRE for ML, hata bütçesi, olay, tatbikat ve geri almayı konuşur. İkisi de model metriğini bilmek zorundadır, çünkü kullanıcı gecikmesi ile eğitim kuyruğu aynı nöbetçiye düşebilir. LLMOps ilanı prompt kaydı, RAG indeksi, guardrails ve token bütçesi ister. Agent maddesi varsa trajectory ve onay da ister.

Şekil, Python, Docker, Kubernetes, CI/CD, bulut ve LLM eksenlerini öğretici bir radar olarak verir. Hedef profil ile tipik başlangıç ayrı çizgidir. Başlangıçta bir eksen derin, diğerleri okunmuş olabilir. İş başvurusunda derin ekseni capstone'dan gösterir, diğerlerini hangi modülde gördüğünüzü söylersiniz. Görmediğinizi gördüm demezsiniz.

İlan taraması bir anket iddiası değildir. Kendi hedef bölgenizden güncel ilan okursunuz. Tekrar eden araç, müfredat çubuklarıyla örtüşüyorsa capstone o aracı görünür kılar. Örtüşmüyorsa ADR'ye bir cümle eklersiniz: neden Feast, neden KServe, neden vLLM. Karar, ilanı kopyalamak değildir. Karar, ilanın sorusuna çalışan bir sistemle cevap vermektir.

```mermaid
flowchart LR
  A["Ilan metni"] --> B["Istenen artefakt"]
  B --> C{"Kim kullanir?"}
  C -->|"ekip"| D["Platform"]
  C -->|"model"| E["MLOps veya LLMOps"]
  C -->|"olay"| F["SRE"]
```

Nasıl okunur? İlan metni istenen artefakta iner. Artefaktı başkası kullanacaksa platform, model yolu ise MLOps veya LLMOps, olay ise SRE kutusu öne çıkar.

![Yetkinlik radarı](../assets/svg/s20-1-radar.svg)

*Şekil. Eksenler ilanlarda tekrar eden temalardır. Çizgiler öğretici profildir.*

## Uygulama

Rol notu, capstone dosyasına bağlanır.

```python
ROL = {
    "mlops": "egitim hatti, registry, drift",
    "platform": "sablon, kota, self servis",
    "llmops": "prompt, eval, gateway",
    "sre": "hata butcesi, tatbikat, geri alma",
}
```

Özgeçmişte tek rol seçilir ve o satırın kanıt yolu yazılır. Diğer roller 'tanışıklık' diye şişirilmez. Tanışıklık, ilgili modülün kontrol listesi maddesidir.

!!! warning "Sık yapılan hata"

    Beş unvanı aynı özgeçmiş başlığına yazmak. Okuyan, hangi sistemin sizin olduğunu ayıramaz.

    İlandaki her aracı production'da işlettim diye kodlamak. İşletmediğiniz aracı tanıdık diye işaretlersiniz.

!!! tip "Bulutta yapmak"

    Şirketlerin kariyer sayfaları güncel unvanı gösterir. Bu modül bulut projesi açtırmaz. Rol kanıtı yerel capstone deposudur.

## Kontrol

- [ ] Hedef unvanın üç artefaktı capstone'da dosya yolu olarak duruyor.
- [ ] Platform ile model rolünün çıktı farkını bir cümleyle ayırabiliyorum.
- [ ] Tanıdık olduğum ama işletmediğim aracı özgeçmişte abartmadım.

## Daha fazlası

Bölge notları ilan dilini, sertifika sayfası resmi kodu konuşur.

- [CNCF sertifika](https://www.cncf.io/training/certification/)
- [Capstone](https://github.com/birdalugur/mlops-engineering-tutorial/tree/main/capstone)
