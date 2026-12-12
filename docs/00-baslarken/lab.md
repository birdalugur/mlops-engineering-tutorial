---
title: "Modül 00 — Lab"
description: "make doctor ile ortamı doğrulama ve sentetik veriye ilk bakış."
tags: [lab, doctor]
level: giris
duration: 30 dk
---

# Lab — ortam doktoru

Bu labın başarısı bir model skoru değildir. Başarısı, aynı deponun senin makinede hangi aracı gördüğünün yazılı olmasıdır. Yeşil zorunlu satır, kursa başlama iznidir. Sarı satır, ilgili modülün ertelendiği yerdir.

!!! abstract "Bu bölümde"
    - `make doctor` okumak
    - Sentetik talep dosyasını saymak
    - Eksik aracı not etmek

## Neden

Atölyenin ilk saati kurulum tartışmasıyla biterse kavram konuşulmaz. Doktor, tartışmayı bir tabloya indirir. Tablo yalan söylemez: `docker` yoksa 02. modülün Compose labı o gün çalışmaz. Bunu gizlemek, sonraki hafta "compose patladı" diye geri gelir.

## Kavram

Doktor iki sınıf araç tanır. Zorunlu sınıf Python ve Git'tir. Diğerleri bulunmazsa komut yine de sıfır dönebilir. Çünkü kurs metni, küme olmadan da okunur. Lab sayfası, aracın gerçekten gerektiği yerde durmanı söyler. Bu ayrım, "her şey kurulu olsun" mükemmeliyetçiliğini keser.

Sentetik veri `data/tickets.csv` dosyasındadır. On satırlık destek talebi, öncelik etiketi ve çözüm saati taşır. Kişisel veri yoktur. Sonraki modüller aynı dosyayı sözleşme, özellik ve baseline için kullanır. Veriyi büyütmek bu labın işi değildir.

```mermaid
sequenceDiagram
  participant Sen
  participant Make as Make
  participant Doc as doctor.py
  Sen->>Make: make doctor
  Make->>Doc: python3 tools/doctor.py
  Doc-->>Sen: satir satir arac durumu
```

Nasıl okunur? Make yalnızca betiği çağırır. Karar, betiğin hangi komutu bulduğundadır. Çıktıyı sayfanın kenarına not et.

![Lab bileşenleri](../assets/svg/s00-2-kapak.svg)

*Şekil. Doktorun zinciri: host, Docker, kind, Helm, servisler.*

## Uygulama

Depo kökünde:

```bash
make doctor
python -c "import csv; print(sum(1 for _ in csv.DictReader(open('data/tickets.csv'))))"
python -m pytest -q capstone/starter/tests
```

Beklenen gözlem: CSV satır sayısı 10'dur (başlık hariç). Capstone testi, "500" geçen metni acil önceliğe koyar. Doktor çıktısında `python3` ve `git` sürüm satırı görürsün. `docker` EKSİK ise 02. modülün imaj labını takviminde işaretle, metne devam et.

=== "Yerel"
    Yukarıdaki üç komut yeter.

=== "Kubernetes"
    `kind version` satırı doluysa `kubectl config get-contexts` ile mevcut bağlamı gör. Yanlış kümeye deploy etmemek için bağlam adını yaz.

=== "Bulut"
    Devcontainer içinde aynı `make doctor`. Çıktıyı PR açıklamasına yapıştırman gerekmez. Yerel not yeter.

!!! warning "Sık yapılan hata"
    Doktoru yönetici olarak çalıştırıp izinleri karıştırmak. İkinci hata, EKSİK satırı yok sayıp Compose'u aynı gün zorlamaktır. İmaj çekimi uzun sürer ve ağı meşgul eder.

!!! tip "Bulutta yapmak"
    Şirket proxy'si `docker pull` engelliyorsa doktor bunu söylemez, `docker info` söyler. Ağ hatasını küme hatasından ayır.

## Kontrol

- [ ] Doktor çıktısını okudum ve eksikleri yazdım
- [ ] CSV satır sayısını gördüm
- [ ] Capstone başlangıç testi geçti

## Daha fazlası

- [Kurulum](kurulum.md)
- [Lab kökü](https://github.com/birdalugur/mlops-engineering-tutorial/tree/main/labs)
- [doctor.py](https://github.com/birdalugur/mlops-engineering-tutorial/blob/main/tools/doctor.py)
