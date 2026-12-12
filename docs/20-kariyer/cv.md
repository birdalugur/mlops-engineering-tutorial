---
title: "Modül 20.6 — CV ve topluluk"
description: "Özgeçmiş, açık katkı ve topluluğu capstone kanıtıyla aynı çizgide tutmak."
tags: [kariyer, cv, topluluk]
level: giris
duration: 25 dk
---

# Modül 20.6 — CV ve topluluk

!!! abstract "Bu bölümde"

    - Her satırı bir artefakta bağlarsınız.
    - Açık katkıyı küçük ve gerçek tutarsınız.
    - Topluluğu öğrenme kaynağı, vitrin süsü diye kullanmazsınız.

## Neden

Özgeçmiş bir sayfaya sığmıyordu ve her satır 'sorumlu oldum' diyordu. Sorumluluğun çıktısı yoktu. Görüşmeci bir satır seçip repoyu istediğinde bağlantı kırıkdı. CV, iddia listesi değil, kanıt dizinidir.

Açık kaynak katkısı da aynı tuzağa düştü. On typo düzeltmesi 'aktif katkı' diye yazıldı. Bir tane, testiyle birlikte kabul edilmiş küçük bir düzeltme daha inandırıcıdır. Topluluk etkinliği, konuştuğunuz konuyu capstone'da göstermiyorsa satır şişer.

## Kavram

Bir satır üç parçadır: sorun, sizin yaptığınız değişiklik, ölçülen sonuç. 'RAG eval kapısını CI'ya bağladım, faithfulness eşiği altında birleştirme duruyor' bu parçaları taşır. 'Çeşitli ML projelerinde yer aldım' taşımaz. Bağlantı, capstone dizinine veya kabul edilmiş bir pull request'e gider. Kırık bağlantı satırı silinir.

Başlık, hedef role yakındır ve beş unvanı birden taşımaz. Beceriler bölümü, repoda bulunan araçlarla sınırlıdır. Tanıdık araçlar ayrı bir kısa satırdadır. İngilizce çalışıyorsanız özgeçmişin bir kopyası İngilizce olur. Çeviri, yeni iddia eklemez. Aynı üç satır iki dilde durur.

Açık katkı, kullandığınız bir araca küçük ve testli bir iyileştirmedir. Belge düzeltmesi de katkıdır, 'çekirdek geliştirici' diye yazılmaz. İnceleme bekleyen istek, birleşmiş gibi anlatılmaz. Topluluk, yerel veya çevrimiçi bir grupta bir konuyu anlatmaktır. Anlatı, capstone demo'sunun kısaltması olabilir. Slayt, repo ile çelişmez.

Herkese açık profil, aynı README'nin kısasıdır. Gizli hesap, anahtar veya müşteri adı yoktur. Sentetik veri cümlesi profilde de durur. İşe alım yazışması bu kursun konusu değildir. Sizin işiniz, yazışmaya koyduğunuz bağlantının açılmasıdır.

İngilizce kopya, Türkçe satırların birebir karşılığıdır. Yeni bir proje, yeni bir yüzde veya yeni bir unvan çeviri sırasında eklenmez. Bir satır iki dilde de aynı bağlantıyı taşır. Bağlantı özel bir depoya gidiyorsa satır herkese açık özgeçmişte durmaz. Açık katkı yazacaksanız birleşmiş isteğin numarasını ve neyi değiştirdiğini tek cümlede söyleyin. 'Çeşitli projelere katkı' cümlesi silinir. Topluluk satırı da aynı disiplindedir: tarih, konu ve capstone ile ilişkisi. İlişki yoksa satır hobidir ve beceri bölümüne çıkmaz.

```mermaid
flowchart LR
  A["Satir"] --> B["Sorun"]
  B --> C["Degisiklik"]
  C --> D["Olcu"]
  D --> E["Acilan baglanti"]
```

Nasıl okunur? Her satır sorun, değişiklik ve ölçüden geçer. Son ok, açılan bir bağlantıdır. Bağlantı yoksa satır vitrine çıkmaz.

![Araç vurgusu, beceri bölümünün üst sınırıdır](../assets/svg/s20-3-arac-talebi.svg)

*Şekil. Çubuk müfredat önceliğidir. Özgeçmişte yalnızca repoda duran araç kalın yazılır.*

## Uygulama

Satır denetimi, bağlantısız iddiayı eler.

```python
def satir_uygun(metin: str, baglanti: str) -> bool:
    parca = ("sorun" in metin and "olcu" in metin)
    return parca and baglanti.startswith("https://")
```

Bu denetim bir şablondur. Gerçek satırınız Türkçe veya İngilizce düz cümledir. Anahtar kelime zorunluluğu değil, üç parçanın varlığı esastır. Bağlantı capstone veya birleşmiş bir katkıdır.

!!! warning "Sık yapılan hata"

    Ölçüsüz 'sorumlu oldum' satırı bırakmak. Sonuç yoksa satır görev tanımıdır.

    İncelemedeki katkıyı birleşmiş gibi yazmak. Durum, gerçek durumdur.

!!! tip "Bulutta yapmak"

    Profil ve repo herkese açık bir git barındırıcısında durur. Ücretli bir kişisel marka aracı bu modülün şartı değildir.

## Kontrol

- [ ] Üç satırımın her birinde sorun, değişiklik, ölçü ve açılan bağlantı var.
- [ ] Beceri listesi repodaki araçlarla sınırlı.
- [ ] Açık katkı yazdıysam durumu gerçek.

## Daha fazlası

Vitrin ağacı capstone dizinidir.

- [Capstone](https://github.com/birdalugur/mlops-engineering-tutorial/tree/main/capstone)
- [CNCF topluluk ve sertifika](https://www.cncf.io/training/certification/)
