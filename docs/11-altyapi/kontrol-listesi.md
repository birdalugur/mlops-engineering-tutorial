---
title: "Modül 11 — Kontrol listesi"
description: "Yığının tek komutla kalktığını ve destroy ile temizlendiğini gözlemle kapatır."
tags: ["kontrol", "kind", "terraform"]
level: ileri
duration: "15 dk"
---

# Modül 11 — Kontrol listesi

!!! abstract "Bu bölümde"

    - Bitiş ölçütünü kalkış, teşhis ve temizlik olarak bölersiniz.
    - Running pod'u teşhis bilgisi saymamayı kontrol edersiniz.
    - Yerleşim ve fiyat maddelerinde uydurma hüküm olmadığını yoklarsınız.

## Neden

Demo, bir `kubectl get pods` ekranıdır. Soru şudur: küme hangi komutla kalktı, hangi komutla silindi, bozuk pod'un ilk bakışı neydi. Üçü yoksa modül bitmemiştir. Pod listesi bir anlıktır. Yarın aynı komut kalkmıyorsa yığın kişiye bağlıdır. Destroy prod'a gidiyorsa liste, temizlik maddesini tehlikeli biçimde kapatmıştır.

İkinci boşluk yerleşimdir. Bölge adı değer dosyasında yoksa işin nerede koştuğu bilinmez. Üçüncü boşluk fiyattır. Belgede kopyalanmış bir tarife varsa o satır yanlıştır çünkü konsol değişir. Liste, rakamı değil, konsola bırakıldığını ister.

## Kavram

Ölçüt gözlemdir. Kalkış ölçütü, lab hedefinin kind ve Helm release'lerini açması veya küme yoksa derleme ve teşhis betiğinin sıfırlanmasıdır. Teşhis ölçütü, üç durumun doğru etikete düşmesidir. Temizlik ölçütü, lab kümesinin adının silinmesi ve prod state anahtarının dosyada geçmemesidir. Kimlik ölçütü, düğümde uzun ömürlü anahtar olmamasıdır. Yerleşim ölçütü, kova ve küme bölgesinin aynı dize olmasıdır. Fiyat ölçütü, belgede uydurulmuş birim ücret olmamasıdır.

Madde kapanmıyorsa yeni bir dağıtım aracı kurulmaz. Chart sapması [Helm](helm-kustomize.md), pending GPU [ölçekleme](olcekleme.md), olay okunmadan restart [sorun giderme](troubleshooting.md) açılır. Lab komutları [lab](lab.md) sayfasındadır.

Modül, yığın tek komutla kalktığında ve destroy veya kind silme ile temizlendiğinde tamamlanır. Temizlik lab kaynağını hedefler. Hukuki tavsiye bu listenin maddesi değildir. Yerleşim, bölge dizesinin tutarlılığıdır. Aynı komut yarın da aynı release adlarını açıyorsa kalkış kişiye değil depoya bağlıdır.

```mermaid
mindmap
  root(("Kume kaniti"))
    "Kalkis"
      "Helm release"
    "Teshis"
      "Describe olay"
    "Temizlik"
      "Lab state silinir"
```

Nasıl okunur? Kök, küme kanıtıdır. Kalkış dalı release'i, teşhis dalı olayı, temizlik dalı lab state'ini taşır. Prod anahtarı temizlik yaprağında yazmaz.

![Kontrol listesinin nesne maddesi](../assets/svg/s11-1-k8s-nesneleri.svg)

*Şekil. Eğitim Job, servis Deployment olarak durmuyorsa kalkış maddesi kapanmaz.*

## Uygulama

Fonksiyon kalkış, teşhis ve temizlik bayraklarını birlikte ister. Biri eksikse modül bitmez.

```python
def modul_bitti(kalkis: bool, teshis: bool, temizlik: bool) -> bool:
    return bool(kalkis and teshis and temizlik)
```

Üçü doğruysa `True` döner. Küme kurulamadıysa kalkış, derleme ve betiğin sıfırlanmasıyla da doğru olabilir. Temizlik prod state'e dokunduysa bayrak yanlış kalır. Bayraklar komut çıktısından konur, pod listesinin ekran görüntüsünden tek başına konmaz.

!!! warning "Sık yapılan hata"

    - Yalnızca Running pod listesini kanıt saymak. Teşhis etiketleri ve temizlik komutu da kayıtlıdır.
    - Belgeye konsoldan kopyalanmış birim fiyat veya yasa maddesi yazmak. İkisi de bu modülün uydurmayacağı satırlardır.

!!! tip "Bulutta yapmak"

    Sandbox apply isteğe bağlıdır ve kişisel hesapla yapılır. Prod temizliği bu listenin maddesi değildir. Yönetilen kümede aynı üç kanıt, kurulum komutu, olay çıktısı ve lab kaynaklarının silinmesidir. Ücret satırı konsolda kalır.

## Kontrol

- [ ] Lab kümesi belgelenmiş bir komutla kalkar ve belgelenmiş bir komutla silinir.
- [ ] Pending, ImagePullBackOff ve OOMKilled için ilk bakış describe veya önceki logdur.
- [ ] Kova ve küme bölgesi aynı dizgedir, belgede uydurulmuş fiyat veya yasa maddesi yoktur.

## Daha fazlası

- [Lab ağacı](https://github.com/birdalugur/mlops-engineering-tutorial/tree/main/labs/11-k8s)
- [Kubernetes kavramları](https://kubernetes.io/docs/concepts/)
