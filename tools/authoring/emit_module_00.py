#!/usr/bin/env python3
"""Modül 00 sayfalarını yazar."""

from pathlib import Path

ROOT = Path(__file__).resolve().parents[2] / "docs" / "00-baslarken"

PAGES = {}

PAGES["index.md"] = r'''---
title: "Modül 00 — Başlarken"
description: "Kursun haritası, lab ortamı ve capstone'a nasıl bağlanacağın."
tags: [baslangic, lab, capstone]
level: giris
duration: 30 dk
---

# Modül 00 — Başlarken

Bu modül yeni bir model öğretmez. Öğrenmenin geri kalanının hangi sırayla, hangi makinede ve hangi teslimle ilerleyeceğini kilitler. Haritasız başlayan kişi altıncı modülde Feature Store kurar, üçüncü modüldeki gecikme bütçesini hiç yazmamış olur.

!!! abstract "Bu bölümde"
    - Eğitimin kime göre yazıldığı ve hangi bilginin varsayıldığı
    - Üç öğrenme yolunun capstone ile ilişkisi
    - Lab ortamının parçaları ve `make doctor`

## Neden

Bir ekip, "MLOps'a geçiyoruz" diye aynı hafta MLflow, Airflow ve Kubernetes kurdu. Üç ay sonra kimse hangi run'ın üretimde olduğunu gösteremiyordu. Eksik olan araç değildi. Eksik olan, her aracın hangi soruya cevap verdiğinin baştan yazılmasıydı. Bu modül o cümleyi kursun ilk saatinde kurar.

İkinci sahne daha sessizdir. Aday, portfolyosuna on notebook koyar ve mülakatta "bunu başkası nasıl çalıştırır" sorusunda durur. Kursun tamamlanmış hali, başkasının klonlayıp aynı sağlık ucunu aldığı bir capstone'dur. Onun iskeleti bugün repoda durur.

## Kavram

Kurs yirmi iki modüldür. 00-03 temeli, 04-08 veri ve model hattını, 09-14 işletmeyi, 15-16 platformu, 17-19 LLM katmanını, 20 kariyeri, 21 capstone'u taşır. Olgunluk dili Google'ın Level 0/1/2 ayrımını kullanır ve platform ile LLM için dördüncü bir basamak ekler. Ayrıntı [Modül 01](../01-giris/olgunluk.md) içindedir.

Lab, bulut hesabı istemez. Docker, modeli ve yan servisleri yerel süreçler haline getirir. kind, tek makinede Kubernetes kümesi açar. uv, Python bağımlılığını kilitler. Make, bu komutların ezberlenmesini engeller. Bir araç yoksa doktor onu söyler; kursun tamamı kilitlenmez, yalnızca o aracı isteyen lab ertelenir.

```mermaid
flowchart LR
  A["Host"] --> B["Docker"]
  B --> C["kind"]
  C --> D["Helm paketleri"]
  D --> E["MLflow ve MinIO"]
```

Nasıl okunur? Üstteki kutu olmadan alttaki ayağa kalkmaz. Host'ta Docker yoksa kind de yoktur. Servisler kümenin veya Compose'un üstünde çalışır, dizüstü dosya sistemine dağınık süreç olarak değil.

![Modül 00 kapak şeridi](../assets/svg/s00-banner.svg)

*Şekil. Modül 00, giriş düzeyindedir ve yaklaşık iki saat sürer.*

![Kurs haritası](../assets/svg/s00-1-kurs-haritasi.svg)

*Şekil. Hızlı yol daha az istasyonda durur. Tam yol her numaraya uğrar.*

![Bu modülün yaşam döngüsündeki yeri](../assets/svg/s00-konum.svg)

*Şekil. Başlarken, temel bloktadır. Veri ve sunum modülleri daha sonra gelir.*

## Uygulama

Kök dizinde:

```bash
uv sync
make doctor
make serve
```

Doktor, Python ve Git'i zorunlu sayar. Docker, kubectl, Helm, kind ve uv bulunmazsa satırda EKSİK yazar ve komut zorunlu olanlar tamamsa yine de sıfırla çıkar. `make serve` Material for MkDocs derlemesini yerelde açar. Canlı sürüm `main` dalına push ile GitHub Actions üzerinden Pages'e gider.

=== "Yerel"
    `make doctor` ve `python -m pytest -q labs capstone` yeter. Ağır imaj çekilmez.

=== "Kubernetes"
    kind bu modülde kurulur, iş yükü [Modül 11](../11-altyapi/index.md) ile gelir.

=== "Bulut"
    Aynı doktor bir devcontainer içinde çalışır. GPU ve yönetilen registry bu modülün konusu değildir.

!!! warning "Sık yapılan hata"
    Kursu araç kurulum günlüğü gibi okuyup design doc yazmadan model eğitmek. İkinci hata, `site/` klasörünü commit etmektir. Site CI'da üretilir.

!!! tip "Bulutta yapmak"
    GitHub Codespaces veya benzeri bir ortamda Docker-in-Docker açıksa Compose labı aynı `compose.yml` ile çalışır. Şirket vekili imaj çekmeyi keserse labı ertele, metni bitir.

## Kontrol

- [ ] `make doctor` çıktısındaki zorunlu satırlar tamam
- [ ] Üç yoldan birini seçtim
- [ ] Capstone'un iki ürününü (öncelik modeli ve RAG) adlandırabiliyorum

## Daha fazlası

- [Nasıl kullanılır](../nasil-kullanilir.md)
- [uv belgesi](https://docs.astral.sh/uv/)
- [kind hızlı başlangıç](https://kind.sigs.k8s.io/docs/user/quick-start/)
'''

# Remaining pages are filled by the same writer below.

def write() -> None:
    ROOT.mkdir(parents=True, exist_ok=True)
    for name, body in PAGES.items():
        (ROOT / name).write_text(body.lstrip("\n"), encoding="utf-8")
    print(f"{len(PAGES)} sayfa")


if __name__ == "__main__":
    write()
