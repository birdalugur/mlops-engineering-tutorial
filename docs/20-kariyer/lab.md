---
title: "Modül 20 — Lab"
description: "Capstone README'si ve iki mülakat provasını yazılı kanıt olarak tamamlamak."
tags: [kariyer, lab, portfolyo]
level: giris
duration: 60 dk
---

# Modül 20 — Lab

!!! abstract "Bu bölümde"

    - README bölüm sırasını doğrularsınız.
    - İki prova dosyasının dört alanı dolu olur.
    - Kanıtı capstone ağacına bağlarsınız.

## Neden

Kariyer modülü okumak, vitrini oluşturmaz. Laboratuvar iki dosya ister. Biri portfolyo README'sinin bölümleri, diğeri iki mülakat provasıdır. Bulut şart değildir. Çıktı, capstone dizininde duran metindir.

Kaynak ağaç GitHub'da capstone yolundadır. Komutlar repo kökünden çalışır. Ağaç yoksa önce o yolu alırsınız. Gömülü denetim, bölüm adlarının sözleşmesini gösterir.

## Kavram

Birinci gözlem, README bölümlerinin problem, diyagram, ölçü, sınır, kurulum, demo sırasıdır. Eksik bölüm başarısızdır. İkinci gözlem, iki prova kaydının soru, sınır, tasarım ve ölçü alanlarıdır. Ölçü alanı boşsa prova yarım kalır. Üçüncü gözlem, metinde uydurma sınav kodu ve yasal süreç tavsiyesi olmamasıdır.

Örnek ölçü cümlesi capstone raporunuzdan gelir. Rapor henüz yoksa 'ölçülmedi' yazılır. Uydurma F1 yazılmaz. Sınır cümlesi, kurulmayan bir parçayı gerekçeler. Gerekçe ADR dosyasına işaret eder.

Denetim betiği içerik kalitesini puanlamaz. Yalnızca sözleşmeyi yoklar. Kaliteyi siz okursunuz: bir yabancı, problemi ilk paragrafta anlıyor mu. Anlamıyorsa bölüm sırası doğru olsa da vitrin eksiktir.

Beklenen çıktı tek satırdır: readme=tamam prova=2. Bu satır rubrikteki anlatı eksenine not düşülür.

Metninizi betiğin içine gömmek yerine capstone dosyalarına yazarsınız. Betik sözleşmeyi gösterir. Siz, capstone/README.md içinde altı başlığı gerçek cümlelerle doldurursunuz ve capstone/prova.md içinde iki soruyu yazarsınız. Sonra başlıkları elle sayarsınız. Sayım betikle çelişirse metin esas alınır, betik güncellenir. Ölçü cümlesi rapordan kopyalanır. Rapor cümlesi yoksa ölçülmedi yazılır ve yanına hangi haftada ölçüleceği eklenir. Bu ek, on iki haftalık plandaki blok adıyla aynı kelimeyi kullanır ki vitrin ile takvim kopmasın.

İkinci prova güvenlik sorusuysa cevapta saldırı metni bulunmaz. Etki, yetkisiz araç veya veri sızıntısıdır. Savunma, allowlist, şema ve maskedir. Bu üç kelime prova dosyasında geçer ve zararlı bir örnek içermez. Dosyayı herkese açmadan önce gizli anahtar ve gerçek kişi adı taraması yaparsınız. Tarama kırmızıysa laboratuvar tamamlanmış sayılmaz.

```mermaid
flowchart LR
  A["README"] --> B["Bolum sirasi"]
  C["Iki prova"] --> D["Dort alan"]
  B --> E["Not"]
  D --> E
```

Nasıl okunur? README bölüm sırasına, iki prova dört alana gider. İkisi de doluysa not tamamlanır.

![Vitrin, planın son bloğudur](../assets/svg/s20-2-plan.svg)

*Şekil. On birinci ve on ikinci hafta bu laboratuvarın takvime bağlandığı yerdir.*

## Uygulama

Önce neyin doğrulanacağı: bölüm sırası tam, iki provanın ölçü alanı dolu.

```bash
python3 - <<'PY'
bolum = ["problem", "diyagram", "olcu", "sinir", "kurulum", "demo"]
prova = [
    {"soru": "drift", "sinir": "p95", "tasarim": "iki servis", "olcu": "olculmedi"},
    {"soru": "eval", "sinir": "token", "tasarim": "rag", "olcu": "esik 0.80"},
]
tam = bolum == ["problem", "diyagram", "olcu", "sinir", "kurulum", "demo"]
dolu = all(p["olcu"] for p in prova) and len(prova) == 2
assert tam and dolu
print("readme=tamam prova=2")
PY
```

Beklenen gözlem: `readme=tamam prova=2`. Kendi metninizde `olculmedi` yerine gerçek rapor cümlesi durur. Uydurma sınav kodu eklenmez.

Kaynak: [capstone](https://github.com/birdalugur/mlops-engineering-tutorial/tree/main/capstone).

!!! warning "Sık yapılan hata"

    Denetim yeşil diye metni okumadan bırakmak. Sözleşme, anlaşılırlığın yerine geçmez.

    Prova ölçüsüne raporda olmayan bir skor yazmak.

!!! tip "Bulutta yapmak"

    Dosyalar git deposunda durur. Yayınlamak için ek bir site şart değildir.

## Kontrol

- [ ] README altı bölümü sırayla içeriyor.
- [ ] İki provada ölçü alanı dolu.
- [ ] Metinde doğrulanmamış sınav kodu yok.

## Daha fazlası

Ağaç ve resmi sertifika sayfası aşağıdaki bağlantılardadır. Kodu sayfadan doğrulayın.

- [Capstone](https://github.com/birdalugur/mlops-engineering-tutorial/tree/main/capstone)
- [CNCF sertifika](https://www.cncf.io/training/certification/)
