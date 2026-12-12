---
title: "Modül 20 — Kariyer"
description: "Rol, portfolyo ve mülakat hazırlığını capstone kanıtına bağlayan kariyer çerçevesi."
tags: [kariyer, portfolyo, mulakat]
level: giris
duration: 25 dk
---

# Modül 20 — Kariyer

!!! abstract "Bu bölümde"

    - İlanlardaki tekrar eden yetkinlikleri rol adına göre okursunuz.
    - Capstone'u portfolyo kanıtı olarak yazarsınız.
    - Sertifika kodunu resmi sayfadan doğrulamayı alışkanlık yaparsınız.

## Neden

Aday, üç yıllık notebook arşivini özgeçmişe 'MLOps deneyimi' diye yazdı. İlan ise Python, Docker, Kubernetes, CI ve bir bulut bekliyordu. Görüşmede promptun nasıl sürümlendiği sorulunca klasör adı dışında kanıt çıkmadı. Eksik olan zekâ değildi. Eksik olan, başkasının açıp çalıştırabildiği bir sistemdi.

Bu modül o sistemi vitrine çevirir. Destek Talepleri Zekâ Platformu capstone'u, rol konuşmasının malzemesidir. Sertifika adları genel tutulur. Sınav kodu zamanla değişir. Güncel kodu resmi sayfadan doğrularsınız. Bölge notları, ilan dili ve tekrar eden beceri içindir. Bu kurs çalışma izni veya göç süreci anlatmaz.

## Kavram

Rol adları şirketlere göre kayar. MLOps Engineer, modeli üretime alma ve izleme ağırlıklıdır. ML Platform Engineer ve AI Platform Engineer, ekibin kullandığı yolu ürün gibi işletir. ML Infrastructure, GPU, küme ve ağ ağırlıklıdır. LLMOps, prompt, RAG, eval ve sunum işletir. SRE for ML, hata bütçesi ve olay müdahalesini modele taşır. İlan metni, unvandan daha çok şey söyler. Unvanı ezberlemek yerine istenen artefaktı okursunuz: registry, pipeline, gösterge paneli, runbook.

Şekil, ilanlarda tekrar eden eksenleri müfredat önceliği olarak çizer: Python, Docker, Kubernetes, CI/CD, bulut ve LLM. Dipnot açıktır. Bu bir anket değildir. Çubuklar, kursun neden bu sırayla kurulduğunu hatırlatır. Derinlik bir eksende, farkındalık diğerlerinde yeter. Her eksende aynı yıl tecrübe iddiası, inandırıcı bir portfolyo üretmez.

Kanıt hiyerarşisi şöyledir. Çalışan repo ve mimari diyagram en üstte durur. Yazılı tasarım kararı ve eval raporu onu destekler. Sertifika, eksik kanıtın yerine geçmez. Boş bir sertifika da zararlı değildir. Yeri, ilanın istediği aracı sistemli gördüğünüzü göstermektir. Kod güncelliği resmi sayfaya aittir.

On iki haftalık plan, tempoyu size bırakır. Capstone her blokta büyür. Mülakat, bu büyümeyi sözlü anlatma provasıdır. Anlatı, ne yaptığınız, hangi eşiğin yayını durdurduğu ve neyi bilerek kurmadığınızdır. Kurulmayan agent, ADR'de gerekçeliyse eksik sayılmaz.

```mermaid
mindmap
  root(("Kariyer kaniti"))
    Rol
      Ilan metni
      Artefakt
    Portfolyo
      Capstone
      ADR
    Mulakat
      Tasarim
      Olcum
    Sertifika
      Resmi sayfa
```

Nasıl okunur? Kök, kariyer kanıtıdır. Dalları rol, portfolyo, mülakat ve sertifikadır. Sertifika dalı resmi sayfada biter, ezber bir kodda değil.

![Modül 20 kapak görseli: Kariyer](../assets/svg/s20-banner.svg)

*Şekil. Modül, rol, portfolyo ve mülakat hazırlığını kapsar.*

![Modül 20'nin kurs haritasındaki yeri](../assets/svg/s20-konum.svg)

*Şekil. Kariyer, teknik modüllerden sonra ve capstone ile birlikte kapanır.*

![Yetkinlik radarı](../assets/svg/s20-1-radar.svg)

*Şekil. Derinlik bir eksende, farkındalık diğerlerindedir. Ölçek öğreticidir.*

## Uygulama

İlan okuma notu, istenen artefaktı listeye döker.

```python
def ilan_ozeti(metin: str) -> dict:
    anahtarlar = ("python", "docker", "kubernetes", "mlflow", "rag")
    bulunan = [a for a in anahtarlar if a in metin.lower()]
    return {"artefakt_adayi": bulunan, "kanit": "capstone"}
```

Bu işlev bir işe alım vaadi değildir. Çıktı, özgeçmiş satırını capstone dosyasına bağlamadan önce hangi kelimenin geçtiğini görmenizi sağlar. Özgeçmişte geçip repoda durmayan kelime listeden çıkar.

!!! warning "Sık yapılan hata"

    Unvanı kanıt sanmak. MLOps yazması, registry ve eval kapısı göstermez.

    Sınav kodunu ezberleyip resmi sayfayı atlamak. Kod değişince ezber yanlış kalır.

!!! tip "Bulutta yapmak"

    İş ilanı siteleri ve şirket kariyer sayfaları güncel metnin kaynağıdır. Bulut hesabı bu modül için şart değildir. Kanıt, açık repodur.

## Kontrol

- [ ] Hedef rolün ilanından beş artefakt çıkardım ve repoda karşılığını işaretledim.
- [ ] Sertifika için bakacağım resmi sayfanın adresini not ettim.
- [ ] Capstone'un bir cümlelik anlatısı var.

## Daha fazlası

Planın haftalık posteri bir sonraki sayfalarda açılır.

- [CNCF sertifika sayfası](https://www.cncf.io/training/certification/)
- [Capstone ağacı](https://github.com/birdalugur/mlops-engineering-tutorial/tree/main/capstone)
