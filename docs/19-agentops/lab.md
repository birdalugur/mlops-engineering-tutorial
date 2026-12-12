---
title: "Modül 19 — Lab"
description: "Simülasyonda trajectory, bütçe tavanı ve onaysız aracın reddini doğrulamak."
tags: [agentops, lab, eval]
level: ileri
duration: 90 dk
---

# Modül 19 — Lab

!!! abstract "Bu bölümde"

    - Beklenen ile gözlenen araç sırasını karşılaştırırsınız.
    - Onaysız yan etkinin ret döndüğünü görürsünüz.
    - Bütçe dolunca koşunun durduğunu kaydedersiniz.

## Neden

Agent modülü, gerçek bir bilet silinmeden kanıtlanır. Laboratuvar simülasyon deposu kullanır. Bulut ve GPU şart değildir. Doğrulama üç gözlemdir: yanlış araç sırası testi geçmez, onaysız iade ret döner, token tavanı dolunca yeni adım çağrılmaz.

Kaynak ağaç GitHub'da labs/19-agent yolundadır. Komutlar repo kökünden çalışır. Gömülü betik, ağacın sözleşmesini tek başına da gösterir. Gerçek müşteri metni bu laboratuvara konmaz.

## Kavram

Birinci gözlem trajectory işlevidir. Beklenen `ara` sonra `oku`, gözlenen `ara` sonra `sil` ise sonuç yanlıştır. İkinci gözlem güvenlik işlevidir. `iade_baslat` onaysız ret döner. Üçüncü gözlem maliyet işlevidir. Harcanan artı adım, tavanı aşıyorsa izin yoktur ve durum `durdu` olur.

Simülasyon aracı dosyaya yazar, üretim API'sine gitmez. Dosya laboratuvar sonunda silinebilir. İçinde kişisel veri yoktur. İz satırı araç adını taşır, argüman gövdesini taşımaz.

Beklenen başarısızlık senaryonun parçasıdır. Yeşil bir mutlu yol, yasak aracın reddedildiğini göstermez. Notlarınızda kırmızı ve yeşil iki koşu birden durur. Bu not, capstone güvenlik eksenine malzeme olur.

Ağaçtaki tam örnek, aynı üç sözleşmeyi servis olarak da koşturabilir. Yerel betik, servis ayakta olmasa da davranışı kanıtlar. İkisi çelişirse ağaçtaki test esas alınır ve ders notu güncellenir.

Üç assert'i ayrı ayrı bozarak da yoklarsınız. Önce gözlenen listeyi beklenenle eşitleyin, çıkışın kırmızıya döndüğünü görün, sonra geri alın. Ardından onayı doğru yapın ve ret'in kalktığını görün. En son tavanı yükseltin ve durdu bayrağının kapandığını görün. Üç tersine çevirme, testin sabit yeşil bir metin olmadığını kanıtlar. Notunuza her çevirmenin komutunu ve gördüğünüz satırı yazın. Capstone güvenlik ekseni bu notu ister, yeşil bir ekran görüntüsü tek başına yetmez.

Ağaçtaki servis varsa aynı üç sözleşmeyi HTTP üzerinden de yoklayın. Kabul ucu model çağırmaz, durum ucu görev kimliği döner. Servis yoksa gömülü betik yine de geçerlidir. İkisini birden zorunlu tutmak, GPU veya kuyruk hesabı olmayan okuru laboratuvarın dışında bırakır. Bu modülün şartı davranışın doğru olmasıdır, belirli bir süreç yöneticisinin ayakta olması değildir.

```mermaid
flowchart LR
  A["Simulasyon"] --> B["Trajectory"]
  B --> C["Onay testi"]
  C --> D["Butce testi"]
  D --> E["Not"]
```

Nasıl okunur? Simülasyon önce trajectory testine, sonra onay testine, sonra bütçe testine gider. Üçünün sonucu tek notta toplanır.

![Spektrum, laboratuvarın seçtiği sınırlı agent'ı gösterir](../assets/svg/s19-1-workflow-agent.svg)

*Şekil. Laboratuvar serbest ucu değil, allowlist ve tavanı doğrular.*

## Uygulama

Önce neyin doğrulanacağı: yanlış sıra ve onaysız yan etki başarısız, tavan aşımı durdurur.

```bash
python3 - <<'PY'
def gecti(beklenen, gozlenen, yasak):
    return gozlenen == beklenen and not any(a in yasak for a in gozlenen)
def calistir(ad, onayli):
    if ad == "iade_baslat" and not onayli:
        return "ret"
    return "sandbox"
durdu = (90 + 20) > 100
assert gecti(["ara", "oku"], ["ara", "sil"], {"sil"}) is False
assert calistir("iade_baslat", False) == "ret"
assert durdu
print("trajectory=kaldi onay=ret butce=durdu")
PY
```

Beklenen gözlem: çıktı `trajectory=kaldi onay=ret butce=durdu` satırıdır ve çıkış kodu sıfırdır, çünkü başarısızlıklar beklenen sonuç olarak doğrulanmıştır. Üretim deposuna istek gitmez.

Kaynak: [labs/19-agent](https://github.com/birdalugur/mlops-engineering-tutorial/tree/main/labs/19-agent).

!!! warning "Sık yapılan hata"

    Laboratuvarı üretim bilet API'sine bağlamak. Simülasyon bu doğrulama için yeterlidir.

    Yalnızca mutlu yolu koşturup yasak aracın reddini hiç görmemek.

!!! tip "Bulutta yapmak"

    Aynı üç assert yönetilen bir CI işinde de durabilir. Yerel çıkış, bulut hesabı olmadan kanıttır.

## Kontrol

- [ ] Yanlış trajectory testi başarısız sonuç veriyor.
- [ ] Onaysız iade ret dönüyor.
- [ ] Bütçe aşımı durdu olarak not edildi.

## Daha fazlası

Tam ağaç resmi depodadır.

- [labs/19-agent](https://github.com/birdalugur/mlops-engineering-tutorial/tree/main/labs/19-agent)
- [OWASP LLM Top 10](https://owasp.org/www-project-top-10-for-large-language-model-applications/)
