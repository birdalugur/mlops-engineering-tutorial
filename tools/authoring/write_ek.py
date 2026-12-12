#!/usr/bin/env python3
"""Ek sayfalarını ve şekil dizinini yazar."""

from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DOCS = ROOT / "docs"


def put(rel: str, text: str) -> None:
    path = DOCS / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text.lstrip("\n"), encoding="utf-8")


FRONT = """---
title: "{title}"
description: "{desc}"
tags: [ek]
level: giris
duration: 20 dk
---
"""


def page(title: str, desc: str, body: str) -> str:
    return FRONT.format(title=title, desc=desc) + "\n" + body.lstrip("\n")


def main() -> None:
    put(
        "ek/surum-tablosu.md",
        page(
            "Ek-G — Sürüm tablosu",
            "Kurs yazılırken doğrulanan araç sürümleri ve Zensical kararının gerekçesi.",
            """
# Sürüm tablosu

Bu tablo 12 Aralık 2026'da PyPI ve yayın notlarından kontrol edilmiştir. Çeyrekte bir güncellenmesi gerekir. Sabit sürüm, ekran görüntüsü kadar çabuk bayatlar. Bu yüzden dersler çizim kullanır, arayüz fotoğrafı kullanmaz.

!!! abstract "Bu bölümde"
    - Doğrulanan çekirdek sürümler
    - Site aracının neden Material for MkDocs olduğu
    - Lab imajlarını bu tabloya bağlama

## Neden

"En son Airflow" diye yazılan bir komut, bir ay sonra başka bir bayrağa taşınır. Okur hatayı kendinde arar. Tablo, hangi günde hangi sürümün doğru kabul edildiğini söyler. Ders metni sürüm uydurmaz. Emin değilse bu sayfaya yollar.

## Kavram

Doğrulama, `pip index` veya PyPI JSON ucu ve resmi sürüm notasıdır. Blog yazısı sürüm kanıtı değildir. Ön sürüm, kararlı diye yazılmaz. KServe 0.22.0-rc1 Aralık 2026'da ön sürümdür. Kararlı hat için bir önceki kararlı sürüm esas alınır.

Site aracı önce Zensical 0.1.6 ile denendi. Arayüz dili Türkçe geliyor ve Mermaid çiti çiziliyor. Arama ise `normalize("NFKD").toLowerCase()` kullanıyor. Bu katlama, Türkçe `I` harfini noktalı `i` yapıyor. `ığdır` ile `Iğdır` aynı jetona düşmüyor. `İstanbul` ile `istanbul` da ayrılıyor. Material for MkDocs 9.8.2, `lunr` Türkçe kök bulucusuyla bu ayrımı kapatıyor. Bu yüzden yayın hattı pinlenmiş Material'dır. Zensical haftalık uyumluluk işinde ayrıca derlenir. Material'ın bakım penceresi 5 Mayıs 2027'de daralır. O tarihten önce arama katlaması düzelirse geçiş `mkdocs.yml` ile mümkündür.

```mermaid
flowchart LR
  A["Zensical 0.1.6"] --> B{"Turkce I/İ aramasi"}
  B -->|Katlamada kopuk| C["Material 9.8.2"]
  B -->|Duzelirse| D["Yeniden degerlendir"]
```

Nasıl okunur? Karar, arayüz güzelliğine değil, arama deneyine bağlıdır. Kopuk dal bugün yayınlanan daldır.

![Araç manzarası](../assets/svg/s01-2-arac-manzarasi.svg)

*Şekil. Kategoriler durur. Sürümler bu tabloda yaşar.*

## 12 Aralık 2026

| Araç | Sürüm | Not |
| --- | --- | --- |
| Python (lab) | 3.12 | 3.11 ve üzeri kabul |
| mkdocs-material | 9.8.2 | Yayın hattı, pinli |
| Zensical | 0.1.6 | Uyumluluk işi, arama katlaması yetersiz |
| MLflow | 3.18.1 | 9 Aralık 2026 yaması |
| Feast | 0.69.0 | 4 Aralık 2026 |
| Apache Airflow | 3.4.1 | 11 Aralık 2026 |
| Dagster | 1.13.33 | PyPI |
| Prefect | 3.9.8 | PyPI |
| DVC | 3.67.1 | PyPI |
| Evidently | 0.7.23 | PyPI |
| BentoML | 1.4.40 | PyPI |
| vLLM | 0.35.0 | PyPI |
| KServe | 0.22.0-rc1 | Ön sürüm. Kararlı için önceki etiketi doğrula |

## Uygulama

Lab imajını bu tabloya bağla. Etiket değişince önce bu sayfa, sonra Compose değişir.

```yaml
image: ghcr.io/mlflow/mlflow:v3.18.1
```

İmajın gerçekten o etiketi taşıdığını çekmeden varsayma. Etiket yoksa tabloyu düzelt, dersi değil.

!!! warning "Sık yapılan hata"
    `latest` etiketini üretim Compose'una yazmak. İkinci hata, ön sürümü kararlı diye lab belgesine koymaktır.

!!! tip "Bulutta yapmak"
    Yönetilen hizmetin sürümü bu tabloyla aynı olmak zorunda değildir. Farkı design doc'a yaz. "Vertex, eşdeğer eğitim işi" gibi bir cümle yeter.

## Kontrol

- [ ] Yayın hattının Material olduğunu gerekçesiyle biliyorum
- [ ] Bir sürümü PyPI'den doğrulama yolunu biliyorum
- [ ] `latest` etiketini labda neden kullanmadığımı söyleyebiliyorum

## Daha fazlası

- [Material for MkDocs](https://squidfunk.github.io/mkdocs-material/)
- [Zensical arama notu](https://zensical.org/docs/setup/search/)
- [MLflow sürümleri](https://github.com/mlflow/mlflow/releases)
""",
        ),
    )

    sheets = [
        ("docker", "Docker", "cs-docker.svg", "İmaj katmanı, Compose ve root olmayan kullanıcı."),
        ("kubectl", "kubectl", "cs-kubectl.svg", "Pod durumu, olay ve yayın ilerlemesi."),
        ("helm", "Helm", "cs-helm.svg", "Kur, şablonla bas, geçmişe bak, kaldır."),
        ("git", "Git", "cs-git.svg", "Kısa dal, parça parça sahne, sık birleşme."),
        ("mlflow", "MLflow", "cs-mlflow.svg", "Sunucu, run, metrik ve model kaydı."),
        ("feast", "Feast", "cs-feast.svg", "Apply, materialize, historical ve online okuma."),
        ("dvc", "DVC", "cs-dvc.svg", "Veriyi izle, uzağa it, yerine çek."),
        ("airflow", "Airflow", "cs-airflow.svg", "DAG listesi, tek görev testi, TaskFlow."),
        ("terraform", "Terraform", "cs-terraform.svg", "Biçim, plan dosyası, apply, destroy."),
        ("vllm", "vLLM", "cs-vllm.svg", "OpenAI uyumlu sunucu, bağlam uzunluğu, TTFT."),
    ]
    index_rows = []
    for slug, title, svg, blurb in sheets:
        index_rows.append(f"- [{title}]({slug}.md) — {blurb}")
        put(
            f"ek/cheatsheets/{slug}.md",
            page(
                f"Cheat sheet — {title}",
                blurb,
                f"""
# {title} kısa kart

Bu sayfa ezber kartıdır. Komutun ne işe yaradığını söyler. Bayrakların tamamını dökmez. Bayrak, sürüm tablosundaki sürüme göre değişir.

!!! abstract "Bu bölümde"
    - Beş komutun işi
    - Komutu çalıştırmadan önce bakılacak yer
    - Kartın dersin yerine geçmediği

## Neden

Nöbette sekme aramak, olayı uzatır. Kart, doğru alt komutu hatırlatır. Yanlış kümede `apply` yapmak kartın hatası değildir. Bağlamı sen seçersin. `kubectl config current-context` bu yüzden kubectl kartının öncesidir.

## Kavram

{blurb} Karttaki her satır bir yan etki taşır. `uninstall`, `destroy` ve `push` geri alınması zor olanlardır. Onları üretimde alışkanlıkla çalıştırma. Önce kuru çalıştırma veya plan vardır.

```mermaid
flowchart LR
  A["Baglam"] --> B["Plan veya test"]
  B --> C["Komut"]
  C --> D["Gozlem"]
```

Nasıl okunur? Komut, bağlam ve gözlem arasında durur. Gözlemsiz komut, kartı uygulamış sayılmaz.

![{title} komut kartı](../../assets/svg/{svg})

*Şekil. {title} için beş komut ve Türkçe karşılığı.*

## Uygulama

Kartı kendi ortamında, üretim kimliği olmadan dene. Örnek isimler `mlops` ve `dev` olsun.

```bash
# once baglam
pwd
```

Beklenen gözlem, komutun yardım satırının açılması veya yerel bir kaynağın listelenmesidir. Yetki hatası alırsan kartı değil, kimliği düzelt.

!!! warning "Sık yapılan hata"
    Karttaki komutu üretim bağlamında kopyalamak. İkinci hata, sürüm değişince bayrağın durduğunu varsaymaktır. ` --help ` bir kez okunur.

!!! tip "Bulutta yapmak"
    Yönetilen denetim düzleminde aynı alt komutlar geçerlidir. Kimlik, kubeconfig dosyası değil, kısa ömürlü belirteçtir.

## Kontrol

- [ ] Beş komutun hangisinin yıkıcı olduğunu işaretledim
- [ ] Bağlamı komuttan önce kontrol ediyorum
- [ ] Sürüm farkını sürüm tablosuna bakarak kapatırım

## Daha fazlası

- [Sürüm tablosu](../surum-tablosu.md)
- [Cheat sheet dizini](index.md)
- [Sözlük](../sozluk.md)
""",
            ),
        )
    put(
        "ek/cheatsheets/index.md",
        page(
            "Ek-B — Cheat sheet'ler",
            "Docker, kubectl, Helm, Git, MLflow, Feast, DVC, Airflow, Terraform ve vLLM kartları.",
            """
# Cheat sheet'ler

On kart, nöbet ve lab için kısa komut hafızasıdır. Her kart bir SVG poster ve beş satırlık açıklama taşır. Poster `make visuals` ile yeniden üretilir.

!!! abstract "Bu bölümde"
    - Hangi kartın hangi modüle ait olduğu
    - Yıkıcı komutların neden ayrı durduğu
    - Kartı ders gibi okumama

## Neden

Uzun modül, komutun yerini unutturur. Kart, modülün yerine geçmez. Modül nedeni anlatır. Kart, nedeni bildikten sonra eli hızlandırır. Nedeni bilmeden kart koşturmak, yanlış kümede release siler.

## Kavram

Kartlar iki gruptadır. Yerel geliştirme: Git, Docker, DVC. Küme ve yayın: kubectl, Helm, Terraform, Airflow. Model ve servis: MLflow, Feast, vLLM. Grup, öğrenme yoluyla hizalanır. Hızlı yol ilk ve üçüncü gruptan birer kart seçer. Tam yol onunu da bir kez çalıştırır.

```mermaid
flowchart LR
  A["Yerel"] --> B["Kume"]
  B --> C["Model servisi"]
```

Nasıl okunur? Soldan sağa yetki ve yıkıcılık artar. Terraform destroy, Docker build'den daha pahalı bir hatadır.

![Docker kartı](../../assets/svg/cs-docker.svg)

*Şekil. Kartların yerleşimi aynıdır. Komut solda, iş sağdadır.*

## Kartlar

{rows}

## Uygulama

Bir kart seç ve komutun yardımını aç. Çıktıyı ezberleme. Hangi alt komutun yazma yaptığını işaretle.

```bash
docker --help
```

!!! warning "Sık yapılan hata"
    Kartı üretim runbook'u sanmak. Runbook belirti, etki ve geri alma içerir. Kart içermez. İkinci hata, SVG'yi elle çevirip betiği unutmaktır.

!!! tip "Bulutta yapmak"
    Aynı kartlar bir bastion veya Cloud Shell içinde de geçerlidir. Kimlik dosyasını dizüstüne indirme.

## Kontrol

- [ ] On kartın grubunu söyleyebiliyorum
- [ ] Bir yıkıcı komut adlandırdım
- [ ] Kart ile runbook farkını biliyorum

## Daha fazlası

- [Runbook şablonu](https://github.com/birdalugur/mlops-engineering-tutorial/blob/main/templates/runbook.md)
- [Sürüm tablosu](../surum-tablosu.md)
- [Modül 02](../02-temeller/index.md)
""".format(rows="\n".join(index_rows)),
        ),
    )

    matrices = [
        ("deney-takibi", "Deney takibi", "MLflow, W&B, Neptune, Comet, ClearML.", "s06-1-paralel-koordinat.svg"),
        ("orkestrasyon", "Orkestrasyon", "Airflow, Prefect, Dagster, Kubeflow, Flyte.", "s07-1-orkestrasyon-radar.svg"),
        ("serving", "Serving", "FastAPI, BentoML, KServe, Triton, Ray Serve.", "s10-3-serving-harita.svg"),
        ("feature-store", "Feature Store", "Feast, Tecton, Hopsworks ve yönetilen mağazalar.", "s05-3-feature-yasam.svg"),
        ("vektor-db", "Vektör veritabanı", "pgvector, Qdrant, Milvus, Weaviate.", "s17-1-rag.svg"),
        ("llm-observability", "LLM gözlemlenebilirliği", "MLflow tracing, Langfuse, LangSmith, Phoenix.", "s17-3-eval-radar.svg"),
    ]
    mrows = []
    for slug, title, blurb, svg in matrices:
        mrows.append(f"- [{title}]({slug}.md) — {blurb}")
        put(
            f"ek/karsilastirma/{slug}.md",
            page(
                f"Karşılaştırma — {title}",
                blurb,
                f"""
# {title}

Karşılaştırma, kazanan ilan etmez. Ekibin olgunluğu, veri yerleşimi ve nöbet yüküne göre birincil aracı seçtirir. Bu kurstaki birincil araç, laboratuvarın tekrarlanabilir olması için seçilmiştir. Şirketin aracı farklı olabilir. Kayıt yerinin tek olması koşulu değişmez.

!!! abstract "Bu bölümde"
    - Seçim eksenleri
    - Bu kurstaki birincil ve alternatif
    - Geçişte sabit kalan sözleşmeler

## Neden

Üç aracı birden "denemek" altı ay sürer ve hiçbiri üretim kaydı olmaz. Eksenleri yazınca deneme iki haftaya iner. Eksenler şunlardır: açık kaynak mı yönetilen mi, Kubernetes şart mı, ekip Python ile mi yaşıyor, veri hangi bölgede durmak zorunda, kim nöbet tutuyor.

## Kavram

{blurb} Birincil araç derslerde kodla gösterilir. Alternatif, aynı sözleşmeyi başka üründe araman için adlandırılır. Sözleşme, aracın kendisi değildir. Deneyde sözleşme run kimliği, parametre, metrik ve veri sürümüdür. Orkestrasyonda sözleşme idempotent görev ve kalite kapısıdır. Serving'de sözleşme sağlık ucu, şema ve geri almadır. Feature Store'da sözleşme point-in-time birleşimdir. Vektör depoda sözleşme parça, gömü modeli ve yeniden indekslemedir. LLM izinde sözleşme span, token maliyeti ve eval kimliğidir.

```mermaid
flowchart TD
  A["Eksenleri yaz"] --> B["Birincil sec"]
  B --> C["Alternatifi adlandir"]
  C --> D["Sozlesmeyi sabit tut"]
```

Nasıl okunur? Araç değişebilir. Dördüncü kutu değişmez. Değişirse karşılaştırma değil, yeni ürün icat etmiş olursun.

![{title} görseli](../../assets/svg/{svg})

*Şekil. {title} kararında kullanılan görsel özet.*

## Uygulama

Beş satırlık karar notu:

```text
Kategori: {title}
Birincil: kurs labi
Alternatif: ekip standardi
Veri bolgesi: EU veya Kanada
Nobet: platform
```

Not, ADR şablonuna yapışır. ADR'siz araç değişikliği, bir sonraki kişi için sürprizdir.

!!! warning "Sık yapılan hata"
    Karşılaştırmayı yıldız sayısı ve GitHub trendiyle bitirmek. İkinci hata, iki aracı aynı anda kayıt yeri yapmaktır.

!!! tip "Bulutta yapmak"
    Yönetilen karşılık, nöbet satırını kısaltır. Çıkış maliyeti ve bölge kilidi ADR'ye yazılır. Yazılmazsa bir yıl sonra taşınamazsın.

## Kontrol

- [ ] Beş eksenden üçünü bu kategori için doldurdum
- [ ] Birincil ve alternatifi adlandırdım
- [ ] Araç değişince hangi sözleşmenin durduğunu biliyorum

## Daha fazlası

- [Dizin](index.md)
- [Sürüm tablosu](../surum-tablosu.md)
- [ADR şablonu](https://github.com/birdalugur/mlops-engineering-tutorial/blob/main/templates/adr.md)
""",
            ),
        )
    put(
        "ek/karsilastirma/index.md",
        page(
            "Ek-C — Karşılaştırma matrisleri",
            "Deney, orkestrasyon, serving, feature store, vektör deposu ve LLM izi.",
            """
# Karşılaştırma matrisleri

Matris, satın alma tutanağı değildir. Seçim eksenlerini aynı dilde tutar. Her sayfa bir kategoridir. Kategoriler arasında "en iyi araç" yarışı yoktur.

!!! abstract "Bu bölümde"
    - Altı kategori
    - Eksenlerin neden aynı olduğu
    - ADR'ye nasıl yapıştığı

## Neden

Araç tartışması slides üzerinde özellik sayısına döner. Özellik sayısı, nöbeti ve veri bölgesini söylemez. Matris bu ikisini eksenin içine koyar. Böylece "X'in şu düğmesi var" cümlesi, "veri AB bölgesinden çıkamaz" cümlesinin önüne geçemez.

## Kavram

Altı kategori kursun omurgasını izler. Deney ve orkestrasyon veri-model hattındadır. Serving ve feature store online yolundadır. Vektör deposu ve LLM izi, 17 ve 18. modüllerde aynı disiplini yeni artefakta uygular. Hepsinde birincil bir açık kaynak araç, bir alternatif ve bir yönetilen karşılık düşünülür.

```mermaid
flowchart LR
  A["Deney"] --> B["Orkestrasyon"]
  B --> C["Serving"]
  C --> D["LLM iz"]
```

Nasıl okunur? Soldan sağa artefakt değişir. Karar yöntemi değişmez.

![Build ve buy](../../assets/svg/s15-2-build-buy.svg)

*Şekil. Kontrol, süre ve ne zaman. Matrislerin ortak ekseni budur.*

## Sayfalar

{rows}

## Uygulama

Bir kategori seçip ADR aç. Karar cümlesi tek olsun. Alternatifler bölümü en az iki satır olsun.

```text
Karar: deney kaydi MLflow'da durur.
```

!!! warning "Sık yapılan hata"
    Altı kategoriyi tek ürüne zorlamak. İkinci hata, matrisi okuyup hiç ADR yazmamaktır.

!!! tip "Bulutta yapmak"
    Bulutun paket ürünü birkaç kategoriyi bir araya getirir. Yine de kayıt kimliği ve bölge ayrı satır olarak yazılır.

## Kontrol

- [ ] Altı kategoriyi sayabiliyorum
- [ ] Bir kategori için ADR cümlesi yazdım
- [ ] Veri bölgesinin özellik sayısından önce geldiğini biliyorum

## Daha fazlası

- [Araç manzarası](../01-giris/arac-manzarasi.md)
- [Sözlük](../sozluk.md)
- [Platform build ve buy](../15-platform/build-vs-buy.md)
""".format(rows="\n".join(mrows)),
        ),
    )

    put(
        "ek/kaynaklar.md",
        page(
            "Ek-D — Okuma listesi",
            "Kitaplar, kurslar ve bu müfredatın dayandığı makaleler.",
            """
# Okuma listesi

Liste uzundur diye hepsini bitirmek gerekmez. Her modül kendi sayfasında iki bağlantı bırakır. Burası, o bağlantıların dayandığı çekirdek raflardır.

!!! abstract "Bu bölümde"
    - Üç kitap
    - İki kurs
    - Üç makale

## Neden

İkinci el blog, sürüm ve yasa tarihini karıştırır. Çekirdek raf, kavramı araçtan ayırır. Araç belgesi, o kavramın o sürümdeki karşılığıdır. İkisini aynı rafta saymak, okuru yorar ve yanlışa götürür.

## Kavram

Chip Huyen'in Designing Machine Learning Systems kitabı, gereksinim ve mimari desenlerin dilidir. Modül 03 oradan beslenir. Andriy Burkov'un Machine Learning Engineering kitabı, üretim ayrıntısına daha yakındır. Reliable Machine Learning (O'Reilly'deki SRE tadındaki derleme) olay ve izleme dili için okunur. İsimler raftır. Baskı değişebilir. Sayfa numarası ezberlenmez.

Kurs olarak DataTalks.Club MLOps Zoomcamp, lab sırası için canlı bir referanstır. Made With ML, paket ve deney disiplini için tamamlar. Bu depo onların yerine geçmez. Onların üstüne platform, uyum ve LLMOps katmanını Türkçe bağlar.

Makaleler: Hidden Technical Debt in Machine Learning Systems. The ML Test Score (Google). Rules of Machine Learning (Google). Üçü de araç önermez. Borç, test ve kural önerir.

```mermaid
flowchart LR
  A["Kitap"] --> B["Kavram"]
  C["Arac belgesi"] --> D["Surum"]
  B --> E["Bu kurs"]
  D --> E
```

Nasıl okunur? Kitap kavramı, belge sürümü taşır. Kurs ikisini modülde birleştirir.

![Olgunluk](../assets/svg/s01-3-olgunluk.svg)

*Şekil. Okuma da olgunluk basamağıdır. Level 0 iken platform kitabı erken gelir.*

## Uygulama

Bir ay için tek kitap, tek makale seç.

```text
Ay 1: Hidden Technical Debt + Modül 01
Ay 2: Designing ML Systems icinden gereksinim bolumu + Modül 03
```

!!! warning "Sık yapılan hata"
    Listeyi koleksiyon diye biriktirip hiç bitirmemek. İkinci hata, blogdaki sürüm tablosunu bu depodakinin önüne koymaktır.

!!! tip "Bulutta yapmak"
    Bulutun kendi MLOps rehberi, o bulutun ürün adlarıyla yazılmıştır. Kavramı buradan, ürün adını oradan okursun. İkisini karıştırınca tasarım belgen reklam metnine döner.

## Kontrol

- [ ] Bir kitap ve bir makale seçtim
- [ ] Araç belgesi ile kavram kitabını ayırıyorum
- [ ] Zoomcamp'in bu kursun yerine geçmediğini biliyorum

## Daha fazlası

- [MLOps Zoomcamp](https://github.com/DataTalksClub/mlops-zoomcamp)
- [Made With ML](https://madewithml.com/)
- [Rules of ML](https://developers.google.com/machine-learning/guides/rules-of-ml)
""",
        ),
    )

    put(
        "ek/sss.md",
        page(
            "Ek-F — Sık sorulan sorular",
            "Kurulum, dil, sürüm ve capstone hakkında kısa cevaplar.",
            """
# Sık sorulan sorular

## Neden

Aynı soru her atölyede gelir. Cevabı sayfaya yazmak, sorun kaydını gerçek hataya ayırır. Burada olmayan soru, GitHub issue'dur.

## Kavram

Kısa cevap, modülün yerine geçmez. Her cevap bir sayfaya yollar.

```mermaid
flowchart TD
  Q["Soru"] --> A["Kisa cevap"]
  A --> L["Modül"]
```

Nasıl okunur? Kutuda kalma. Link, gerekçenin olduğu yerdir.

![Lab bileşenleri](../assets/svg/s00-2-kapak.svg)

*Şekil. Kurulum sorularının çoğu bu zincirin bir halkasıdır.*

## Sorular

**Site Türkçe aramıyor gibi.** Arama kutusu Material'ın Türkçe kök bulucusunu kullanır. `dağılım` ve `eğitim` dene. Tarayıcı eklentisi sayfayı önbelleğe almış olabilir.

**GPU'm yok.** 16. modüldeki dağıtık örnek CPU ve gloo düşüncesiyle yürür. vLLM labı küçük model veya ertelenmiş GPU notu kabul eder. Capstone baseline GPU istemez.

**Windows kullanıyorum.** WSL2 içinde aynı komutlar geçerlidir. Docker Desktop WSL entegrasyonu açık olsun.

**Hukuki sayfa tavsiye mi?** Hayır. EU AI Act, KVKK ve PIPEDA sayfaları çerçeve öğretir. Karar için hukukçuya danışılır.

**Zensical neden değil?** Türkçe `I`/`İ` arama katlaması 0.1.6'da kopuk. Ayrıntı sürüm tablosunda.

**Capstone'u değiştirebilir miyim?** Evet. Sahtekârlık veya talep tahmini aynı döngüye oturur. Rubrik değişmez.

**Lab CI'da neden küme açmıyor?** Her pull request'te kind ve GPU pahalıdır ve gereksizdir. CI sözdizimi ve birim testi çalıştırır. Küme, gece veya elle açılır.

## Uygulama

```bash
make doctor
make serve
```

!!! warning "Sık yapılan hata"
    SSS'deki komutu üretimde çalıştırmak. Buradaki komutlar yereldir. İkinci hata, cevabı okuyup linkteki modülü atlamaktır.

!!! tip "Bulutta yapmak"
    Şirket SSS'i bu sayfayı iç proxy ve imaj aynasıyla genişletir. Çekirdek cevaplar aynı kalır.

## Kontrol

- [ ] Arama, GPU ve hukuk sorularının cevabını biliyorum
- [ ] CI'nın neden kind açmadığını söyleyebiliyorum
- [ ] Yeni soruyu nereye yazacağımı biliyorum

## Daha fazlası

- [Sürüm tablosu](surum-tablosu.md)
- [Katki](../00-baslarken/katki.md)
- [Sorun kaydı](https://github.com/birdalugur/mlops-engineering-tutorial/issues)
""",
        ),
    )

    put(
        "ek/sablonlar.md",
        page(
            "Ek-E — Şablonlar",
            "Design doc, ADR, model card, runbook, post-mortem ve üretim listesi.",
            """
# Şablonlar

Şablon, boş sayfa korkusunu keser. İçini doldurmayan şablon, belge değildir. Bu depodaki altı dosya Türkçedir ve capstone rubriğine bağlanır.

!!! abstract "Bu bölümde"
    - Hangi şablonun hangi modülde doldurulduğu
    - Şablonun kanıt sayıldığı yer
    - Boş başlığın neden puan getirmediği

## Neden

Her ekip kendi başlığını icat edince denetçi altı belgeyi altı dilde okur. Ortak başlık, eksik bölümü görünür kılar. "Etik" başlığı boşsa boş olduğu anlaşılır. Başlık yoksa yokluğu gizlenir.

## Kavram

Design doc problemi, metriği, veriyi, mimariyi ve açığı sorar. ADR tek kararı kilitler. Model card amacı, veriyi, metriği, sınırı ve operasyonu yazar. Runbook belirtiyle başlar, kahramanlıkla değil. Post-mortem suçlamadan zaman çizgisi tutar. Üretim listesi, yayından önce kutuları sayar.

```mermaid
flowchart LR
  A["Design doc"] --> B["ADR"]
  B --> C["Model card"]
  C --> D["Runbook"]
  D --> E["Post-mortem"]
```

Nasıl okunur? Soldan sağa belgenin ömrü uzar. Post-mortem, ancak olay olursa dolar. Diğerleri olaydan önce dolar.

![Design doc iskeleti](../assets/svg/s03-3-design-doc.svg)

*Şekil. Design doc'un altı bloğu. Şablon aynı blokları sorar.*

## Dosyalar

- [ML Design Doc](https://github.com/birdalugur/mlops-engineering-tutorial/blob/main/templates/ml-design-doc.md)
- [ADR](https://github.com/birdalugur/mlops-engineering-tutorial/blob/main/templates/adr.md)
- [Model card](https://github.com/birdalugur/mlops-engineering-tutorial/blob/main/templates/model-card.md)
- [Runbook](https://github.com/birdalugur/mlops-engineering-tutorial/blob/main/templates/runbook.md)
- [Post-mortem](https://github.com/birdalugur/mlops-engineering-tutorial/blob/main/templates/postmortem.md)
- [Üretim listesi](https://github.com/birdalugur/mlops-engineering-tutorial/blob/main/templates/prod-readiness.md)

## Uygulama

Capstone için design doc'u kopyala ve problemi destek talebi yap. Boş başlık bırakma. Bilmiyorsan "bilinmiyor, Modül 12'de kapanacak" yaz.

```bash
cp templates/ml-design-doc.md capstone/starter/DESIGN.md
```

!!! warning "Sık yapılan hata"
    Şablonu logo ve kapakla süsleyip metriği boş bırakmak. İkinci hata, ADR'yi toplantı tutanağına çevirmektir. ADR tek karar içindir.

!!! tip "Bulutta yapmak"
    İç wiki aynı başlıkları kullanabilir. Depodaki dosya, incelemenin kanıtıdır. Wiki, duyurudur.

## Kontrol

- [ ] Altı şablonun işini ayırabiliyorum
- [ ] Design doc'ta boş başlık bırakmayacağım
- [ ] Runbook'un belirtiyle başladığını biliyorum

## Daha fazlası

- [Modül 03](../03-sistem-tasarimi/design-doc.md)
- [Modül 08 model card](../08-registry-paketleme/model-card.md)
- [Rubrik](../21-capstone/rubrik.md)
""",
        ),
    )

    # Şekil dizini: tüm svg dosyalarına bir başvuru, böylece yetim görsel kalmaz.
    svg_dir = DOCS / "assets" / "svg"
    items = sorted(p.name for p in svg_dir.glob("*.svg"))
    lines = []
    for name in items:
        lines.append(f"![{name}](../assets/svg/{name})")
        lines.append("")
    gallery = page(
        "Ek — Şekil dizini",
        "tools/visuals ile üretilen tüm SVG şekillerinin listesi.",
        """
# Şekil dizini

Şekiller `python tools/visuals/build_all.py` ile üretilir. Elle düzenlenen SVG bir sonraki üretimde silinir. Bu sayfa, her dosyanın site içinde bir başvurusu olması için durur. Asıl anlatı, ilgili modüldedir.

!!! abstract "Bu bölümde"
    - Üretim komutu
    - Tema ile uyum
    - Dosya adının modül numarasıyla ilişkisi

## Neden

Yetim şekil, hangi dersin onu kullandığını unutturur. Dizin, ada bakarak modülü bulmanı sağlar. `s12` izleme modülüdür. `cs-` öneki cheat sheet posteridir.

## Kavram

SVG'ler açık bir kart üzerine çizilir. Sitede satır içine alınırlar ve koyu veya açık temanın renk değişkenlerini kullanırlar. `prefers-color-scheme` yalnızca dosya doğrudan açıldığında devreye girer. Böylece hem GitHub önizlemesi hem Pages teması okunur kalır.

```mermaid
flowchart LR
  A["build_all.py"] --> B["docs/assets/svg"]
  B --> C["Modül sayfasi"]
  B --> D["Bu dizin"]
```

Nasıl okunur? Kaynak betiktir. Sayfa tüketicidir. Dizin, tüketicisi olmayan dosyayı açık eder.

![Logo yerine kapak](../assets/svg/s00-banner.svg)

*Şekil. Modül şeritleri ortak yerleşim kullanır.*

## Dosyalar

{figs}

## Uygulama

```bash
python tools/visuals/build_all.py
python tools/check_svg.py
```

!!! warning "Sık yapılan hata"
    Şekli tasarım aracında değiştirip betiği güncellememek. İkinci hata, metin rengini sabit siyah yapmak ve koyu temada kaybetmektir.

!!! tip "Bulutta yapmak"
    CI, şekilleri her belgede yeniden üretir. Yerelde üretip commit etmek, incelemede farkı gösterir.

## Kontrol

- [ ] Üretim komutunu biliyorum
- [ ] `sNN` ile modül numarasını eşliyorum
- [ ] Betik olmadan SVG yamayacağım

## Daha fazlası

- [Görsel betikler](https://github.com/birdalugur/mlops-engineering-tutorial/tree/main/tools/visuals)
- [Sürüm tablosu](surum-tablosu.md)
- [Ana sayfa](../index.md)
""".format(figs="\n".join(lines)),
    )
    put("ek/gorseller.md", gallery)
    print("ek sayfaları yazıldı", len(items), "şekil")


if __name__ == "__main__":
    main()
