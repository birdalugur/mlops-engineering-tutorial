---
title: "Modül 00 — Kontrol listesi"
description: "Başlarken modülünün tamamlanmış sayılması için gözlemlenebilir maddeler."
tags: [kontrol, baslangic]
level: giris
duration: 15 dk
---

# Kontrol listesi — Modül 00

Modül bittiğinde ortamın durumu yazılıdır, yolun seçilidir ve capstone'un iki ürününü bir yabancıya anlatabilirsin. Hissetmek yetmez. Aşağıdaki kutular gözlemlenebilir işlerdir.

!!! abstract "Bu bölümde"
    - Tamamlanma ölçütü
    - Ertelenen aracın nasıl not edildiği
    - Sonraki modüle geçen artefakt

## Neden

"Kurulumu anladım" cümlesi bir hafta sonra doğrulanamaz. Doğrulanan şey, doktor çıktısı ve çalışan bir testtir. Kontrol listesi bu ikisini kişisel kayda bağlar. Kutular tarayıcıda kalır. Kanıt, makinedeki komuttur.

## Kavram

Tamamlanmış modülün tek cümlesi şudur: `make doctor` zorunlu satırlarda tamamdır. Docker veya kind eksikse bu, başarısızlık değildir. Eksik, 02 veya 11. modülün önüne yazılmış bir nottur. Notsuz eksik, başarısızlıktır.

Capstone'a bu modülden kalan artefakt bir karar cümlesidir: hangi yolu izleyeceğin ve ilk design doc'ta hangi problemi (destek talebi önceliği) kullanacağın.

```mermaid
stateDiagram-v2
  [*] --> Okuyor
  Okuyor --> Lab
  Lab --> Tamam: doctor zorunlu satirlar yesil
  Lab --> Ertelendi: docker veya kind yok
  Ertelendi --> Tamam: not yazildi
```

Nasıl okunur? Ertelenen araç, notla birlikte tamamlanmış sayılır. Notsuz lab, açık iş olarak kalır.

![Kurs haritası](../assets/svg/s00-1-kurs-haritasi.svg)

*Şekil. Seçtiğin hat, bu listedeki "yol" maddesinin cevabıdır.*

![Konum](../assets/svg/s00-konum.svg)

*Şekil. Sonraki durak, temel bloktaki giriş ve mühendislik modülleridir.*

## Uygulama

Listeyi kapatmadan önce komutları yeniden çalıştır:

```bash
make doctor
python -m pytest -q capstone/starter/tests
```

Çıktıyı bir metin dosyasına yapıştırman istenmez. İstemen, eksik satır varsa yanına modül numarasını yazmandır. Örnek: "kind yok, Modül 11 labı ertelendi."

!!! warning "Sık yapılan hata"
    Tüm kutuları okumadan işaretlemek. İkinci hata, yol seçmeden 04. modüle zıplamaktır. Veri modülü, hangi yolun onu istediğini bilince anlamlıdır.

!!! tip "Bulutta yapmak"
    Doktoru hem yerel hem devcontainer'da çalıştırdıysan ikisini de not et. Fark, genellikle Docker soketinin içeri taşınıp taşınmamasıdır.

## Kontrol

- [ ] Zorunlu doktor satırları tamam
- [ ] Eksik araç varsa hangi modülü ertelediğim yazılı
- [ ] Hızlı, standart veya tam yoldan birini seçtim
- [ ] Capstone demo komutu çalıştı
- [ ] Destek talebi ürününün iki yüzünü anlatabiliyorum

## Daha fazlası

- [Modül 01](../01-giris/index.md)
- [Capstone ilerleme](capstone-ilerleme.md)
- [Nasıl kullanılır](../nasil-kullanilir.md)
