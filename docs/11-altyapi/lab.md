---
title: "Modül 11 — Lab"
description: "Kind üzerinde yığın kurar, isteğe bağlı Terraform dener ve bozuk pod'ları teşhis eder."
tags: ["lab", "kind", "helm", "terraform"]
level: ileri
duration: "50 dk"
---

# Modül 11 — Lab

!!! abstract "Bu bölümde"

    - Tek komutla kalkan ve temizlenen bir labın gözlemini adlandırırsınız.
    - Bozuk pod'larda describe sırasını uygularsınız.
    - Bulut hesabı olmadan çekirdeğin kapandığını görürsünüz.

## Neden

Lab iki kanıt ister. Birincisi kind kümesinin ve Helm ile kurulan MLflow ile MinIO'nun ayağa kalkması, iş bitince silinebilmesidir. İkincisi, bilerek bozulmuş pod'ların durumunun describe ile doğru adlandırılmasıdır. Pending, ImagePullBackOff ve OOMKilled aynı komutla iyileştirilmez. Terraform apply bulut hesabı ister ve isteğe bağlıdır. Hesap yoksa sözdizimi denetimi ve kind yeter. Bulut, labın ön koşulu değildir.

Temizlik de kanıttır. `kind delete cluster` veya labın kendi hedefi kaynak bırakmaz. Prod state anahtarına işaret eden bir destroy komutu labda yoktur. State git'e yazılmaz.

## Kavram

Komutlar repo kökünden çalışır. Dizin `labs/11-k8s` altındadır. Önce Python derlenir, sonra teşhis betiği üç durumu doğru kovaya koyar. Kind kuruluysa labın kurulum hedefi kümeyi açar, Helm MLflow ve MinIO chart'larını kurar, bir duman isteği MLflow sağlık ucuna değer. Kurulu değilse derleme ve teşhis betiği çekirdeği kapatır. Beş bozuk örnek, betiğin ve varsa kümedeki manifestlerin konusudur. Her biri için ilk bakış describe veya önceki logdur.

Terraform veya OpenTofu dosyası varsa `fmt` ve `validate` çalışır. `apply` yalnızca kişisel bir sandbox hesabınız varsa ve state uzak veya yerel lab dizinindeyse çalışır. State dosyası commit edilmez. Destroy, o lab state'ine yöneliktir.

Beklenen gözlem: derleme sıfırdır, betik üç durum için üç doğru etiket basar, kind varsa `kubectl get pods` MLflow ve MinIO'yu Running gösterir, temizlikten sonra küme adı kalmaz. Running, teşhis alıştırmasının yerine geçmez. Bozuk pod hâlâ yanlış adlandırılıyorsa lab kapanmaz.

```mermaid
flowchart LR
  A["Derle"] --> B["Teşhis betiği"]
  B --> C["Kind ve Helm"]
  C --> D["Temizlik"]
```

Nasıl okunur? Derleme teşhis betiğinden önce biter. Kind ve Helm, betik doğruysa pekiştirir. Temizlik en sondadır. Bulut apply oku bu çizimde yoktur.

![Labdaki bozuk pod'ların karar ağacı](../assets/svg/s11-3-troubleshooting.svg)

*Şekil. Her bozuk örnek ağacın bir dalıdır. Dal, describe çıktısıyla seçilir.*

## Uygulama

Gözlem: üç durum üç etikete düşer, temizlik prod state'e dokunmaz. Ağaç: [labs/11-k8s](https://github.com/birdalugur/mlops-engineering-tutorial/tree/main/labs/11-k8s).

```python
def etiket(durum: str) -> str:
    tablo = {
        "Pending": "olay",
        "ImagePullBackOff": "imaj",
        "OOMKilled": "limit",
    }
    if durum not in tablo:
        raise ValueError("ornek disi")
    return tablo[durum]


def _demo() -> None:
    assert etiket("Pending") == "olay"
    assert etiket("ImagePullBackOff") == "imaj"
    assert etiket("OOMKilled") == "limit"
    print("olay")
    print("imaj")
    print("limit")


if __name__ == "__main__":
    _demo()
```

Repo kökünden:

```bash
python3 -m compileall -q labs/11-k8s
python3 labs/11-k8s/kapi.py
```

Beklenen gözlem: derleme sıfırla biter. Betik `olay`, `imaj` ve `limit` basar. Kind kuruluysa lab hedefi kümeyi açar, Helm release'leri Running olur, temizlik küme adını siler. Kurulu değilse ilk iki komut çekirdeği kapatır. Terraform apply bu labın zorunlu adımı değildir.

!!! warning "Sık yapılan hata"

    - Kind olmadığı için teşhis betiğini de atlamak. Betik, describe sırasının sözleşmesidir ve kümesiz koşar.
    - Lab destroy komutunu prod state anahtarıyla çalıştırmak. Lab state'i ayrıdır ve prod anahtarı dosyada yazmaz.

!!! tip "Bulutta yapmak"

    İsteğe bağlı apply kişisel bir sandbox içindir. Prod hesabı lab kimliğiyle açılmaz. OIDC veya kişisel profil kullanılır, anahtar depoya yazılmaz. Ücret oluşursa sandbox bütçenizden okunur, bu sayfa bir tavan uydurmaz.

## Kontrol

- [ ] Teşhis betiği Pending, ImagePullBackOff ve OOMKilled için doğru etiketi basar.
- [ ] Kind varsa MLflow ve MinIO Running olur ve temizlik küme adını bırakmaz.
- [ ] State dosyası git durumuna girmez.

## Daha fazlası

- [Lab ağacı](https://github.com/birdalugur/mlops-engineering-tutorial/tree/main/labs/11-k8s)
- [kind](https://kind.sigs.k8s.io/docs/user/quick-start/)
