---
title: "Modül 18 — Kontrol listesi"
description: "Gateway arkasında ölçülmüş TTFT ve birim maliyet ile modülün tamamlanma kanıtı."
tags: [llmops, kontrol, vllm]
level: ileri
duration: 20 dk
---

# Modül 18 — Kontrol listesi

!!! abstract "Bu bölümde"

    - Ölçülmüş TTFT ve throughput kaydını gösterirsiniz.
    - Gateway bütçesi ve yedek rotayı kanıtlarsınız.
    - Birim maliyet hesabının girdilerini yazarsınız.

## Neden

Modül, vLLM kuruldu diye tamamlanmaz. Tamamlanma, gateway arkasında ölçülmüş TTFT ve throughput ile yazılmış bir birim maliyet hesabıdır. Sayı yoksa sunucu bir deneme olarak kalır. Sayı, SLO ile yan yana durmuyorsa kapasite kararı da eksiktir.

Destek Talepleri Zekâ Platformunda bu kanıt asistanın üretim yoludur. Klasik modelin CPU gecikmesi ayrı maddedir. İkisini tek grafikte eritmek, bu listenin dışında bırakılır. Her madde çıkış, metrik veya rapor satırı olarak gösterilir.

## Kavram

Gözlem birincisi, belirli bir model kimliği ve vLLM 0.35.0 pin'i ile alınmış TTFT ve TPOT satırıdır. İkincisi, aynı anda en az bir eşzamanlılık değerinde throughput veya açıkça 'ölçülmedi' notudur. Uydurma üretim sayısı yazılmaz. Üçüncüsü, gateway'de iki ekip anahtarının ayrı token sayacı ve bir yedek rotanın çalıştığı kayıttır.

Maliyet maddesi, token izi, GPU saati, doluluk ve saat fiyatının tarihini içerir. Göreli grafik bu maddenin yerine geçmez. Başabaş notu üç senaryo ve SLO cümlesi taşır. Eksik fiyat, 'bilinmiyor' diye yazılır, sıfır diye yazılmaz.

Küme maddesi, hazır olma yoklamasının model ucuna baktığını ve ağırlığın her podda yeniden indirilmediğini gösterir. Nicemleme maddesi, yayınlanan bit genişliğinin eval eşiğini geçtiğini bağlar. Bölge maddesi, bölge içi kiracının dış hedefe düşmediğini rota testiyle gösterir. Bu madde hukuki görüş değildir.

Eksik madde capstone sunumunda açık söylenir. Özellikle ölçülmemiş throughput, güvenilirlik puanında gerekçe ister. Gizlenen eksik, rubrikte anlatı eksenini de zayıflatır çünkü demo ile kayıt çelişir.

Her madde, kanıtı ilk görüldüğü gün işaretlenir ve bağlantısı notta kalır. Bağlantı bir hafta sonra açılmıyorsa madde yeniden açıktır. Tamamlanma, hâlâ duran bir kaydın adresidir. Destek platformunun sunum provasında bu notlar demo cümlesinin yanında okunur.

```mermaid
stateDiagram-v2
  [*] --> UcuAyaga
  UcuAyaga --> Olculdu: "TTFT kaydi"
  Olculdu --> GatewayGecti: "butce ve yedek"
  GatewayGecti --> MaliyetYazildi: "birim girdi"
  MaliyetYazildi --> Tamam: "SLO yaninda"
```

Nasıl okunur? Uç ayağa kalktıktan sonra TTFT kaydı, gateway kanıtı ve birim maliyet girdileri sırayla gelir. SLO yanında durmayan sayı tamam sayılmaz.

![Nicemleme boyutu, eval ile birlikte tamamlanır](../assets/svg/s18-3-quantization.svg)

*Şekil. Göreli boyut tek başına tamamlanma kanıtı değildir. Eval eşiği de gerekir.*

## Uygulama

Kanıt sözlüğü eksik anahtarda tamam sayılmaz.

```python
GEREKLI = ("model", "ttft_ms", "gateway_yedek", "doluluk", "saat_fiyati_tarihi")


def tamam_mi(kanit: dict) -> bool:
    for anahtar in GEREKLI:
        if kanit.get(anahtar) in (None, "", 0):
            print(f"eksik {anahtar}")
            return False
    return True
```

`ttft_ms` sıfırsa ölçüm yok sayılır. Throughput ölçülmediyse ayrı bir `throughput_notu` alanı 'ölçülmedi' yazar. Bu alan zorunlu listede değildir, uydurma sayı yazmamak için vardır. vLLM pin'i `model` ile birlikte notta durur.

!!! warning "Sık yapılan hata"

    Dizüstü sohbet gecikmesini TTFT kaydı sanmak. Kayıt, eşzamanlılık ve bağlam boyunu da yazar.

    Saat fiyatı yokken birim maliyeti sıfır göstermek. Bilinmeyen girdi, bilinmeyen sonuçtur.

!!! tip "Bulutta yapmak"

    Kanıt bağlantıları yönetilen metrik ekranından da gelebilir. Yerel JSON, aynı alanları bulutsuz taşır.

## Kontrol

- [ ] Gateway arkasında model kimliği, TTFT ve mümkünse throughput yazıyor.
- [ ] Yedek rota ve ayrı ekip bütçesi kanıtlandı.
- [ ] Birim maliyet girdisi doluluk ve fiyat tarihi içeriyor, bölge içi rota testi geçiyor.

## Daha fazlası

Sürüm pinleri [sürüm tablosundadır](../ek/surum-tablosu.md).

- [vLLM 0.35.0](https://docs.vllm.ai/en/v0.35.0/)
- [labs/18-vllm](https://github.com/birdalugur/mlops-engineering-tutorial/tree/main/labs/18-vllm)
