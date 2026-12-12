# Modül sayfası yazım sözleşmesi

Bu dosya eğitim metninin kalite çubuğudur. Kullanıcıya görünen her cümle Türkçedir. Feature Store, CI/CD/CT, Model Registry, Drift, Canary Deployment, Guardrails, GitOps, SLO gibi yerleşik terimler İngilizce kalır ve ilk geçtiği yerde kısa Türkçe açıklama alır.

## Yasak

- TODO, TBD, yakında, placeholder, lorem, "bu bölüm hazırlanıyor", "içerik eklenecek"
- Boş başlık, tek cümlelik sayfa, madde listesinden ibaret sayfa
- Uydurma sürüm numarası, fiyat, yasa tarihi, sertifika kodu. Sürüm için `../ek/surum-tablosu.md` bağlantısı ver. Hukuki konularda "hukuki tavsiye değildir" de.
- Sayfa dışına `](...html)` veya var olmayan dosyaya göreli link. Bağlantı yalnızca bu depodaki gerçek `.md` dosyalarına veya `https://` resmi dokümantasyona gider.
- Başlık çapasına (`#...`) link verme.
- İngilizce paragraf. Kod, komut, araç adı ve yerleşik terim serbesttir.

## Her sayfa

YAML ön yüz:

```yaml
---
title: "Modül NN.N — Başlık"
description: "Tek cümle, 160 karakteri geçmesin."
tags: [ilgili, etiket]
level: giris
duration: 25 dk
---
```

`level` modülün kataloğundaki değerdir: `giris`, `temel`, `orta`, `ileri`.

Gövde sırası:

1. `#` başlık (title ile aynı anlam)
2. `!!! abstract "Bu bölümde"` ve 3 madde
3. `## Neden` — üretimde kırılan somut bir sahne (en az iki paragraf)
4. `## Kavram` — araçtan bağımsız açıklama (en az üç paragraf)
5. En az bir Mermaid çiti. Düğüm etiketleri çift tırnaklı Türkçe: `A["Veri kapısı"]`. Altına iki cümle "Nasıl okunur?"
6. İlgili SVG, markdown görseli olarak. Modül sayfasından yol `../assets/svg/DOSYA.svg`. Alt metin Türkçe. Hemen altında italik şekil yazısı.
7. `## Uygulama` — çalışan, sözdizimi doğru kod. Sekme gerekiyorsa `=== "Yerel"` / `=== "Kubernetes"` / `=== "Bulut"`.
8. `!!! warning "Sık yapılan hata"` en az iki somut hata
9. `!!! tip "Bulutta yapmak"` bir paragraf
10. `## Kontrol` — en az üç `- [ ]` maddesi
11. `## Daha fazlası` — 2 resmi bağlantı

Kod çitleri hariç en az 450 Türkçe kelime. Cümleler bitmiş, doğal ve teknik olarak doğru olsun. "X değil Y" kalıbını gereksiz yere kullanma; doğru olanı doğrudan söyle.

## Mermaid

Her sayfada en az bir diyagram. Modül toplamında en az üç farklı tür kullan: `flowchart`, `sequenceDiagram`, `stateDiagram-v2`. Uygun sayfada `gitGraph`, `gantt` veya `mindmap` de olabilir. `end` düğüm adı kullanma. Stil satırı (`style`, `classDef`) yazma.

```mermaid
flowchart LR
  A["Veri"] --> B["Kapı"]
  B --> C["Model"]
```

Nasıl okunur? Ok, verinin kapıdan geçmeden modele gitmediğini gösterir.

## SVG

Her modülün `index.md` dosyasında şu üç görsel olsun:

- `sNN-banner.svg`
- `sNN-konum.svg`
- modüle ait en az bir `sNN-1-...svg` (dosya `docs/assets/svg/` altında duruyor)

Diğer sayfalar konuya uyan SVG'yi tekrar kullanabilir. Yeni SVG dosyası üretme.

## Lab sayfası

`lab.md` komutları repo kökünden çalışır. İlgili dizin `labs/` altındadır. Önce neyin doğrulanacağını, sonra komutları, sonra beklenen gözlemi yaz. Bulut şart koşma.

## Kontrol listesi sayfası

Modülün "tamamlandı sayılır" ölçütünü aç. Her madde gözlemlenebilir olsun.

## Bağlantı haritası

Modüller `docs/<dizin>/` altındadır. Kardeş sayfa: `kurulum.md`. Başka modül: `../04-veri/index.md`. Ek: `../ek/surum-tablosu.md`. Sözlük: `../ek/sozluk.md`.

Lab'lere site içi göreli link verme. GitHub ağacı kullan:

`https://github.com/birdalugur/mlops-engineering-tutorial/tree/main/labs/02-temeller`

## İş bitimi

Yalnızca kendi modül dizinlerindeki `.md` dosyalarını yaz. `mkdocs.yml`, `README.md`, `docs/index.md`, `docs/ek`, `labs`, `tools` dosyalarına dokunma. İş ağacı kullan, `/workspace` dalını değiştirme, push yapma.
