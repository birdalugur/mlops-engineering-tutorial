# MLOps Engineering — Türkçe Tutorial

Üretimde makine öğrenmesi ve LLM sistemlerini kuran, yayınlayan ve nöbet tutan mühendisler için Türkçe eğitim. Model skoru tek başına teslim sayılmaz. Teslim, tekrar çalışan hat, bilinen sürüm, ölçülen servis ve yazılmış geri almadır.

Canlı site: [https://birdalugur.github.io/mlops-engineering-tutorial/](https://birdalugur.github.io/mlops-engineering-tutorial/)

## Bu depo ne öğretir

Yirmi iki modül, veri sözleşmesinden Feature Store ve Model Registry'ye, CI/CD/CT ve GitOps'tan Kubernetes, drift, GPU maliyeti ve LLMOps'a kadar gider. Ortak capstone, destek taleplerinin önceliğini tahmin eden bir model ile bilgi tabanından cevap taslağı çıkaran bir RAG asistanını aynı platformda birleştirir.

Üç yol vardır:

| Yol | Yaklaşık süre | Kapsam |
| --- | --- | --- |
| Hızlı | 60 saat | Temel, deney, hat, servis, izleme |
| Standart | 120 saat | 00–14 ve capstone |
| Tam | 170 saat | Platform, GPU, LLMOps, AgentOps |

Ayrıntı sitedeki [Nasıl kullanılır](https://birdalugur.github.io/mlops-engineering-tutorial/nasil-kullanilir/) sayfasındadır.

## Yerel önizleme

Python 3.11 veya üzeri ve [uv](https://docs.astral.sh/uv/) gerekir.

```bash
uv sync
make serve
```

Site `http://127.0.0.1:8000` adresinde açılır. Katı derleme:

```bash
make build
```

Şekilleri yeniden üretmek için:

```bash
make visuals
```

Ortam kontrolü:

```bash
make doctor
```

Lab testleri:

```bash
uv sync --extra dev
python -m pytest -q labs capstone
```

## Dizinler

| Dizin | İş |
| --- | --- |
| `docs/` | Eğitim sayfaları ve SVG şekiller |
| `labs/` | Sözdizimi doğrulanmış lab başlangıçları |
| `capstone/` | Çalışan iskelet ve referans skorlayıcı |
| `templates/` | Design doc, ADR, model card, runbook |
| `tools/visuals/` | SVG üretim betikleri |

## Site yığını

Yayın, pinlenmiş Material for MkDocs 9.8.2 ile yapılır. Zensical 0.1.6 denendi. Mermaid ve Türkçe arayüz çalışıyor. Arama katlaması Türkçe `I` / `İ` ayrımını kaçırdığı için yayın hattına alınmadı. Gerekçe ve sürümler `docs/ek/surum-tablosu.md` içindedir.

GitHub Pages, `main` dalına push ile `.github/workflows/docs.yml` üzerinden yayınlanır. Depoda Pages kaynağı GitHub Actions olmalıdır.

## Lisans

Kod, lab ve betikler MIT (`LICENSE`). Eğitim metni CC BY-SA 4.0 (`LICENSE-CONTENT`). Hukuk sayfaları tavsiye değildir.

## Katkı

Yazım, kırık bağlantı ve lab düzeltmesi için [CONTRIBUTING.md](CONTRIBUTING.md). Davranış için [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md).
