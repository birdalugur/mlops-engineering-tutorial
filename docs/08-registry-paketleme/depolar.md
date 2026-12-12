---
title: "Modül 08.6 — Artefakt depoları"
description: "Nesne deposu, OCI registry ve ömür politikasını champion baytını silmeyecek şekilde kurar."
tags: ["minio", "oci", "harbor", "saklama"]
level: orta
duration: "25 dk"
---

# Modül 08.6 — Artefakt depoları

!!! abstract "Bu bölümde"

    - Yaşam süresi kuralının champion dosyasını sildiği bir geceyi görürsünüz.
    - Nesne deposu ile OCI registry'nin hangi baytı tuttuğunu ayırırsınız.
    - Saklama kuralını alias'a bağlı yazarsınız.

## Neden

MinIO kovasında otuz günü geçen nesneleri silen bir yaşam kuralı vardır. Kural, deney artefaktlarını ucuz tutmak için konmuştur. Champion modelin ONNX dosyası aynı kovadadır ve altmış gündür alias değişmemiştir. Kural dosyayı siler. Registry hâlâ sürüm numarasını ve URI'yi gösterir. Servis pod'u yeniden başlayınca indirme 404 döner. Rollback denemesi de aynı 404'tür çünkü önceki sürüm daha da eskidir.

Depo, registry'nin gösterdiği baytın gerçekten durduğu yerdir. Ömür politikası deney çöpünü silebilir. Politikayı alias'ın gösterdiği önekten ayırmayan kural, prod'u da çöp sayar. Harbor veya GHCR üzerindeki imaj için aynı ayrım etiket bazında yapılır. Etiketsiz katmanlar temizlenir, `champion` etiketli katman temizlenmez.

## Kavram

Üç depo tipi yan yanadır. Nesne deposu (S3 veya MinIO) büyük ve sık değişen eğitim artefaktını tutar. OCI registry (Harbor, GHCR) imaj ve ORAS katmanını tutar. Nexus veya Artifactory, hem paket hem imaj için kurumsal vekil olabilir. Registry metadatasındaki URI, bu üçünden birine işaret eder. URI duruyor diye bayt duruyor sayılmaz. Sağlık kontrolü, champion URI'sine HEAD atar ve boyutu sıfırdan büyük mü diye bakar.

Saklama iki kümedir. Sicak küme, champion, challenger ve onların bir önceki numaralarıdır. Soğuk küme, alias'ı olmayan deney çıktısıdır. Soğuk kümenin gün sınırı ekip kararıdır ve bu sayfa bir gün sayısı uydurmaz. Sıcak kümenin kuralı gün sayısı değildir. Alias çözümü oraya bakıyorsa nesne silinmez. İmaj tarafında çekilmeyen ve etiketsiz katmanlar çöp sayılır. Çöp toplama işi, alias listesini okuyup o özetleri koruma listesine yazar, sonra temizler.

Şifreleme ve erişim deponun işidir. Prod kovası genel okumaya açık değildir. Servis hesabı yalnızca `champion/` önekini okur, deney önekine yazamaz. Eğitim hesabı deney önekine yazar, prod alias'ını kendisi değiştirmez. Bu kimlik ayrımı [terfi kapıları](promotion.md) ile aynı sınırdır.

```mermaid
flowchart LR
  A["Eğitim artefaktı"] --> B["Soğuk önek"]
  C["Champion URI"] --> D["Sıcak önek"]
  B --> E["Gün bazlı temizlik"]
  D --> F["Alias koruması"]
```

Nasıl okunur? Eğitim artefaktı soğuk öneke gider ve gün bazlı temizlik onu silebilir. Champion URI sıcak önektedir ve temizlik oku ona değmez.

![Depodaki dosyanın yükleme riski](../assets/svg/s08-3-pickle.svg)

*Şekil. Saklama kuralı dosyayı tutar. Dosya pickle ise tutmak, yüklemeyi güvenli yapmaz.*

## Uygulama

Fonksiyon, alias'ın gösterdiği URI'leri koruma kümesine alır. Temizlik adayı bu kümede varsa listeden düşer. Gün sayısı parametredir, fonksiyonun içinde gömülü bir kurumsal politika yoktur.

```python
def silinecekler(adaylar: list[str], korunan: set[str]) -> list[str]:
    kalan = []
    for uri in adaylar:
        if uri in korunan:
            continue
        kalan.append(uri)
    return kalan
```

Champion URI aday listesinde olsa bile `korunan` kümesindeyse dönüşe girmez. Deney URI'si kümeye yoksa dönüştedir ve silme işi yalnızca bu listeyi alır. Liste boşsa silme komutu çalışmaz. HEAD kontrolü bu fonksiyondan önce champion URI'sinin hâlâ 200 döndüğünü görür.

!!! warning "Sık yapılan hata"

    - Tek yaşam kuralını kovanın tamamına uygulamak. Alias öneki kuralın dışındadır. Deney öneki gün bazlı temizlenir.
    - URI kayıtta diye baytın durduğunu varsaymak. Sağlık işi champion URI'sine periyodik HEAD atar ve 404'ü alarm eder.

!!! tip "Bulutta yapmak"

    Bulut nesne deposunun yaşam döngüsü aynı ayrımı önek ile yapar. OCI tarafında bulutun konteyner registry'si etiketsiz katmanı süpürür. Koruma listesini süpürmeden önce alias API'sinden üretin. Depolama sınıfının ücreti bölgeye göre değişir, bu sayfa fiyat yazmaz.

## Kontrol

- [ ] Champion URI'sine HEAD isteği 200 döner ve gövde uzunluğu sıfır değildir.
- [ ] Temizlik listesinde alias'ın çözdüğü URI yoktur.
- [ ] Prod servis hesabı deney önekine yazamaz.

## Daha fazlası

- [ORAS belgeleri](https://oras.land/docs/)
- [Harbor](https://goharbor.io/docs/)
