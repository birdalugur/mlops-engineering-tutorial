---
title: "Modül 20.3 — Sertifikalar"
description: "Sertifika adlarını genel tutup güncel sınav kodunu resmi sayfadan doğrulamak."
tags: [kariyer, sertifika]
level: giris
duration: 25 dk
---

# Modül 20.3 — Sertifikalar

!!! abstract "Bu bölümde"

    - Sertifikayı kanıtın yerine koymadan sıralarsınız.
    - Sınav kodunu ezberlemez, resmi sayfadan doğrularsınız.
    - Hazırlığı capstone'daki araçla eşlersiniz.

## Neden

Aday, eski bir blogdaki sınav kodunu özgeçmişe yazdı. Kod o yıl emekliye ayrılmıştı. Görüşmeci resmi sayfayı açınca konuşma sertifikadan koptu. Kodun kendisi beceri değildi. Güncel kodu resmi sayfadan doğrulamak, bu kazayı keser.

Başka bir aday üç bulutun makine öğrenmesi sertifikasını peş peşe aldı, çalışan bir yayın hattı gösteremedi. Sertifika, ilanın aracı sistemli gördüğünüzü destekler. Hattın yerini doldurmaz. Sıra, capstone'da kullandığınız araçtan başlar.

## Kavram

Konteyner orkestrasyonu için yönetici ve uygulama geliştirici düzeyinde sertifikalar CNCF ailesinde anılır. Adlar ve sınav kodları değişebilir. Güncel kodu CNCF'in resmi sertifika sayfasından doğrulayın. Bu kurs belirli bir kodu kesin diye yazmaz. Hazırlık, Kubernetes nesnelerini capstone manifestosunda açıklayabildiğiniz gündür.

Altyapıyı kod olarak tanımlayan araçlar için associate düzey bir sertifika HashiCorp çizgisinde anılır. Güncel kodu HashiCorp sertifika sayfasından doğrulayın. Capstone Terraform kullanmıyorsa bu sınavı öne almak portfolyoyu güçlendirmez. Kullanıyorsanız, modülün durum dosyası hazırlık malzemesidir.

Üç büyük bulutun makine öğrenmesi mühendisi sertifikaları AWS, Google Cloud ve Azure çizgilerinde anılır. İsimler ve kodlar yenilenir. Güncel kodu ilgili sağlayıcının resmi sertifika sayfasından doğrulayın. Bir sağlayıcı seçmek yeter. Seçim, capstone'u hangi bulutta anlatacağınıza bağlıdır. Üçünü birden aynı aya sıkıştırmak, çalışan sistemi inceltir.

Zaman çizelgesi örnektir. Önce çalışan capstone, sonra bir orkestrasyon sertifikası, sonra seçilen bulutun makine öğrenmesi sertifikası. Tarihleri kendi temponuza göre kaydırırsınız. Sertifika ücretini ve süresini resmi sayfa söyler. Bu metin fiyat yazmaz.

Hazırlık takvimi, resmi sayfadaki konu başlıklarını capstone dosyalarına eşler. Orkestrasyon başlığı manifestonuza, bulut makine öğrenmesi başlığı eval raporunuza denk gelmiyorsa o hafta sınav sorusu çözmek yerine eksiği kapatırsınız. Eşleme tablosu özgeçmişe konmaz. Konan şey, sınava girdiyseniz ailenin adı ve tarihi, girmediyseniz hiçbir koddur. Arkadaşınızın ezberlediği kodu kopyalamak, resmi sayfanın o ayki duyurusuyla çelişebilir. Doğrulama her başvuru döneminden önce bir kez tekrarlanır.

```mermaid
gantt
  title Ornek sertifika sirasi
  dateFormat YYYY-MM-DD
  section Kanit
  Capstone cekirdegi :a1, 2026-01-05, 28d
  section Orkestrasyon
  Resmi sayfadan dogrulanan sinav :a2, 2026-02-02, 28d
  section Bulut
  Secilen saglayici sertifikasi :a3, 2026-03-02, 28d
```

Nasıl okunur? Çizelge önce capstone çekirdeğini, sonra resmi sayfadan doğrulanan bir orkestrasyon sınavını, en son seçilen bulut sertifikasını koyar. Tarihler örnektir.

![On iki haftalık plan, sertifikayı vitrinin ardına koyar](../assets/svg/s20-2-plan.svg)

*Şekil. Vitrin haftaları 11 ve 12'dedir. Sertifika, çalışan sistemin önüne geçmez.*

## Uygulama

Not, kod alanı boş bırakır ve sizi sayfaya yollar.

```python
def sertifika_notu(aile: str, resmi_url: str) -> dict:
    return {"aile": aile, "kod": "resmi sayfadan dogrula", "url": resmi_url}
```

`kod` alanına blogdan kopyalanmış bir değer yazılmaz. Üç aile yeter: orkestrasyon, altyapı olarak kod, seçilen bulutun makine öğrenmesi sertifikası. Özgeçmişte ancak sınava girdiğiniz veya takvimlediğiniz satır durur.

!!! warning "Sık yapılan hata"

    Emekli sınav kodunu özgeçmişe yazmak. Güncel kod resmi sayfadadır.

    Sertifikayı çalışan repo yokken tek kanıt yapmak. İlan artefakt sorar.

!!! tip "Bulutta yapmak"

    Sınavlar çoğu zaman uzaktan gözetmenlidir. Hazırlık için bu kursun deposu ve resmi müfredat yeter. Yeni bir bulut hesabı açmak sınav şartı değildir.

## Kontrol

- [ ] Baktığım sertifika ailesinin resmi URL'si notta duruyor.
- [ ] Özgeçmişte doğrulamadığım sınav kodu yok.
- [ ] Sıralama capstone, orkestrasyon, seçilen bulut şeklinde.

## Daha fazlası

Güncel kodu aşağıdaki resmi sayfalardan doğrulayın. Bu ders belirli bir sınav kodunu kesin söylemez.

- [CNCF sertifika](https://www.cncf.io/training/certification/)
- [HashiCorp sertifika](https://www.hashicorp.com/certification)
