---
title: "Modül 02.4 — Git"
description: "Trunk tabanlı akış, conventional commit, Git LFS ve depo sınırıyla model kodunu izlenebilir tutar."
tags: [git, lfs, trunk, commit]
level: temel
duration: "30 dk"
---

# Modül 02.4 — Git

!!! abstract "Bu bölümde"

    - Model dosyasının ve veri dökümünün depoyu neden şişirdiğini ve tarihi neden bozduğunu görürsünüz.
    - Kısa ömürlü dal, tek ana hat ve anlamlı commit mesajının inceleme düzenini öğrenirsiniz.
    - Büyük artefaktı işaretçiyle ayırıp kod tarihini küçük ve geri alınabilir tutarsınız.

## Neden

Ekip, kazanan modeli `model.pkl` adıyla depoya iter. Üç hafta sonra klon yarım saat sürer, birleştirme isteği on bin satırlık ikili fark gösterir ve inceleme yapılamaz. Biri geçmişi temizlemek için zorla yeniden yazar; üretim imajının bağlı olduğu commit kaybolur. Hangi kodun o dosyayı ürettiği de kayıttan düşer.

Kod deposu kaynak ve yapılandırma içindir. Ağır artefakt işaretçiyle ya da ayrı bir sürüm deposuyla tutulur. Dallar kısa ömürlüdür, ana hat her gün kurulabilir kalır, commit mesajı niyeti taşır. Böylece bir metrik kaydı, üretildiği commit ile tek adımda eşleşir.

## Kavram

Sürüm kontrolü, metin halindeki niyetin tarihidir. Her commit, önceki ağaca göre denetlenebilir bir farktır. İkili dosya bu farkı anlamsızlaştırır: satır satır inceleme yoktur, depo boyutu her denemeyle büyür, klon ve sürekli entegrasyon yavaşlar. Ağır dosya, kod tarihinin yanında bir kimlik taşır; gövdesi başka bir depoda durur.

Ana hat, her an kurulabilir olan çizgidir. Özellik çalışması kısa bir dalda durur, küçük parçalar halinde ana hatta birleşir, uzun ömürlü paralel hatlar açılmaz. Yayın, ana hattan etiketle kesilir. Acil düzeltme de ana hattan çıkar ve aynı gün geri birleşir. Böylece eğitim işi, rastgele bir kişisel dalı değil, bilinen bir çizgiyi alır.

Commit mesajı bir günlük cümlesidir. Tür, kapsam ve niyet aynı satırda okunur. Mesaj, yapılanın özetini ve gerekçesini taşır. İnceleyici, diff'in niyetle uyuşup uyuşmadığına bakar. Otomatik günlük, bu satırlardan üretilir.

Depo sınırı da bir karardır. Tek depo, sözleşmelerin aynı incelemeden geçmesini kolaylaştırır. Ayrı depolar, ekip ve sürüm takvimini böler. Sınır, değişim hızına ve sahipliğe göre çizilir. Model kodu, özellik tanımı ve yayın manifestosu aynı incelemede görünüyorsa aynı depoda durmaları işi sadeleştirir.

```mermaid
gitGraph
  commit id: "ana-hat"
  branch ozellik
  checkout ozellik
  commit id: "ozellik-kodu"
  checkout main
  merge ozellik id: "birlestir" tag: "egitim"
  commit id: "duzeltme"
```

**Nasıl okunur?** Çizgi ana hatta başlar, kısa ömürlü özellik dalında bir commit alır ve yeniden ana hatta birleşir. Etiket, eğitimin bağlandığı noktayı işaretler; kişisel dal uzun süre ana hattan ayrı yaşamaz.

![Git komut özeti](../assets/svg/cs-git.svg)

*Şekil. Sık kullanılan Git komutları, dal ve birleştirme akışının yanında duran kısa bir referanstır.*


Büyük dosya için Git LFS, metin tarihini yerinde bırakıp gövdeyi nesne deposuna taşır. Veri sürümlemenin tam hali [veri versiyonlama](../04-veri/versiyonlama.md) sayfasındadır. Commit ile deney kaydının eşlenmesi [deney takibi](../06-deney-takibi/lineage.md) modülünde bağlanır. Conventional Commits kuralı resmi sitede tanımlıdır.

## Uygulama

Aşağıdaki öznitelikler ağır uzantıları işaretçiye çevirir. Commit mesajı tür ve kapsam taşır.

=== "Yerel"

    ```text
    model/*.pkl filter=lfs diff=lfs merge=lfs -text
    data/*.parquet filter=lfs diff=lfs merge=lfs -text
    *.mp4 filter=lfs diff=lfs merge=lfs -text
    ```

=== "Komut"

    ```bash
    git switch -c ozellik/esik-40
    git add src/dolandiricilik/ozellik.py
    git commit -m "feat(ozellik): tutar esigini yapilandirmaya tasi"
    git switch main
    git merge --no-ff ozellik/esik-40
    ```

İkili model dosyası bu commit'e girmez. Model gövdesi deney kaydının artefakt deposunda durur; commit yalnız onu üreten kodu taşır. `--no-ff` birleştirmesi, özellik dalının ana hatta ayrı bir düğüm olarak görünmesini sağlar.

!!! warning "Sık yapılan hata"

    `model.pkl` dosyasını bir kez normal commit ile almak, LFS kuralı sonradan gelse bile o gövdeyi geçmişte bırakır. Kural, bir sonraki eklemede işler.

    Haftalarca açık kalan bir dal, ana hattan kopar. Birleştirme günü çatışma, eğitim komutunun iki farklı yapılandırmasını aynı anda içeri alır.

!!! tip "Bulutta yapmak"

    Uzak depo, kod tarihini tutar. LFS gövdeleri aynı sağlayıcının nesne deposunda veya ayrı bir kovada durur. Derleme işi klonlarken yalnız ihtiyaç duyduğu işaretçileri çeker. Eğitim işi model dosyasını kod deposundan değil, deney kaydının artefakt adresinden indirir.

## Kontrol

Aşağıdaki maddeler, bu sayfanın tamamlandığını gösteren gözlemlerdir.

- [ ] Ağır model ve veri dosyaları kod commit'lerinde gövde olarak durmuyor.
- [ ] Özellik dalları kısa ömürlü ve ana hat her birleşmede kurulabilir.
- [ ] Commit mesajı tür, kapsam ve niyet taşıyor; deney kaydı commit kimliğini yazıyor.

## Daha fazlası

- [Pro Git kitabı](https://git-scm.com/book/en/v2)
- [Conventional Commits](https://www.conventionalcommits.org/en/v1.0.0/)
