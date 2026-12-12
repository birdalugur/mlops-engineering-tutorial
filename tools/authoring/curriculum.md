# MLOps Engineering Türkçe Tutorial — Müfredat ve Site Blueprint'i

> Bu doküman, kodlama ajanına doğrudan verilmek üzere hazırlanmıştır. İçerik: (1) kapsam, (2) müfredat (modüller, alt başlıklar, hedefler, lab'ler, diyagram/görsel planı), (3) GitHub repo ve GitHub Pages mimarisi, (4) inşa planı.
> Hazırlanma tarihi: 13 Aralık 2026. Hedef okur: Uğur Eren — 3-5 yıl deneyimli yazılım mühendisi; Avrupa ve Kanada'da MLOps / AI Platform / DevOps rollerini hedefliyor.
> Dil: Türkçe. Yerleşik terimler (Feature Store, CI/CD/CT, Model Registry, Drift, Canary Deployment, Guardrails vb.) İngilizce bırakılır; ilk geçtiği yerde Türkçe açıklama verilir.

---

## 0. Araştırma Notları (2025-2026 doğrulaması)

Kontrol edilen kaynaklar ve çıkan sonuçlar:

| Kaynak | Çıkarım |
|---|---|
| DataTalks.Club **MLOps Zoomcamp** (6 modül + final proje; MLflow, orkestrasyon, batch/stream deployment, Evidently+Grafana ile izleme, test/CI/CD/Terraform) | Modül sırası ve lab odağı için referans; müfredat canlı, güncel (Aralık 2026'da güncelleniyor). |
| **Made With ML** (Goku Mohandas), **Chip Huyen — Designing Machine Learning Systems**, **Google Cloud MLOps (Level 0/1/2 olgunluk)** | Sistem tasarımı + olgunluk seviyeleri çerçevesi; Modül 01 ve 03'ün omurgası. |
| 2026 roadmap yazıları (AgileFever, Scaler vb.) | Tipik sıra: Python/Git → eğitim temelleri → versiyonlama (MLflow, DVC) → Docker + CI/CD → serving + orkestrasyon (FastAPI, Airflow, K8s) → monitoring + LLMOps. Bizim müfredat bunu kapsar ve genişletir. |
| Araç güncellikleri | MLflow 3 (GenAI tracing, LoggedModel kavramı), Feast + MLflow native entegrasyonu (feature lineage), Airflow 3, KServe (LLM/GenAI ve Gateway API desteği), vLLM Production Stack (K8s-native LLM serving), Kubeflow (Trainer, Pipelines, Katib, KServe). **Sürüm numaralarını yazarken kodlama ajanı resmi sayfalardan o günkü sürümü doğrulamalı; bu dokümanda kasıtlı olarak sabit sürüm yazılmamıştır.** |
| **Önemli site aracı bulgusu** | **Material for MkDocs Kasım 2025'te maintenance mode'a girdi; upstream bakım 5 Mayıs 2027'de bitiyor** (9.8.x güvenlik sürümleri çıkıyor, Python 3.11+ şart). Aynı ekibin yeni aracı **Zensical**, `E'de açıklandığı gibi mkdocs.yml'i doğrudan okuyup Material görünümünü ve Markdown eklentilerini koruyor. Bu yüzden site mimarisi **Zensical-öncelikli, Material for MkDocs 9.7+ yedekli** tasarlandı. |

Kaynak URL'leri: datatalks.club/docs/courses/mlops-zoomcamp/curriculum · squidfunk.github.io/mkdocs-material/changelog · zensical.org/docs/compatibility/mkdocs · feast.dev/blog/feast-mlflow-native-integration · github.com/vllm-project/production-stack · agilefever.com/mlops-roadmap.

---

## A. MLOps Engineering Kapsamı

### A.1 Tanım
**MLOps**, makine öğrenmesi sistemlerini prototipten üretime taşıyıp orada **güvenilir, tekrarlanabilir, izlenebilir ve maliyet-etkin** biçimde işletmek için kullanılan mühendislik pratikleri ve platformlarıdır. Kısaca: ML için DevOps + veri + model yaşam döngüsü yönetimi. MLOps Engineer'ın çıktısı "iyi bir model" değil, **modeli sürekli ve güvenle üreten ve sunan sistem**dir.

Üç sürekli döngü: **CI** (kod/veri/model testleri), **CD** (modeli/servisi dağıtma), **CT — Continuous Training** (veri değişince modeli otomatik yeniden eğitme); buna **CM — Continuous Monitoring** eklenir.

### A.2 Kapsam İçi (In Scope)
1. ML yaşam döngüsü ve sistem tasarımı (gereksinimler, batch/online, SLO'lar)
2. Veri tarafı: veri versiyonlama, kalite testleri, feature pipeline, Feature Store
3. Deney yönetimi, tekrarlanabilirlik, Model Registry, model paketleme
4. Pipeline orkestrasyonu (Airflow, Prefect, Dagster, Kubeflow Pipelines, Flyte)
5. ML için CI/CD/CT, GitOps, test stratejileri
6. Model serving (batch, online, streaming), deployment stratejileri, autoscaling
7. Altyapı: Docker, Kubernetes, IaC (Terraform/OpenTofu), GPU kümeleri, bulut ML servisleri
8. Gözlemlenebilirlik: metrik, log, trace, data/concept drift, model performans izleme, alarm
9. Güvenlik, governance, uyumluluk (GDPR, EU AI Act), tedarik zinciri güvenliği
10. ML Platform Engineering (self-service platform, çok kiracılılık, FinOps)
11. **LLMOps / GenAI Ops / AgentOps**: prompt yönetimi, RAG işletimi, LLM serving (vLLM), eval, guardrails, gateway, LLM observability, fine-tuning operasyonu
12. Kariyer: roller, sertifikalar, portfolyo, mülakat

### A.3 Kapsam Dışı (Out of Scope) — sadece "arayüz" düzeyinde anlatılır
- Model algoritma teorisinin derinliği (ML/DL matematiği) → Data Scientist / Research alanı. Biz yalnızca üretim için gereken minimum eğitim bilgisini veririz.
- Veri ambarı/lakehouse'un derin tasarımı, Spark/Flink ileri düzey → Data Engineering (sadece ML'e değen kısım).
- Ön eğitim (pre-training) araştırması, yeni model mimarisi icadı.
- Ürün yönetimi, UX.

### A.4 Komşu Rollerle İlişki

| Rol | Odak | MLOps ile kesişim |
|---|---|---|
| Data Engineer | Veri pipeline, lakehouse, kalite | Feature pipeline, veri sözleşmeleri, ortak orkestratör |
| Data Scientist / Research | Model keşfi, deney | Deney takibi, model handoff, değerlendirme |
| ML Engineer | Modeli ürüne uygun eğitir, servis kodu yazar | MLOps Engineer ile en yakın rol; MLE "model+servis", MLOps "platform+otomasyon+operasyon" |
| DevOps / SRE | CI/CD, altyapı, güvenilirlik | MLOps = DevOps pratikleri + veri/model artefaktları + drift |
| Platform Engineer | İç geliştirici platformu (IDP) | ML Platform Engineer = ML iş yükleri için IDP |
| LLMOps / AI Platform Engineer | LLM uygulamalarının işletimi | MLOps'un genişlemesi: eval, prompt, GPU serving, guardrails |

### A.5 Olgunluk Modeli (Google Cloud MLOps Level 0/1/2 + bizim eklememiz)

| Seviye | Tanım | Eğitimdeki karşılığı |
|---|---|---|
| Level 0 | Manuel, notebook tabanlı, elle deploy | Modül 01-02 |
| Level 1 | Otomatik eğitim pipeline'ı (CT), Feature Store, Registry | Modül 04-09 |
| Level 2 | Tam CI/CD/CT, otomatik izleme + retraining tetikleri | Modül 09-13 |
| Level 3 (LLM/Platform) | Self-service platform, eval-driven geliştirme, GPU FinOps | Modül 15-19 |

### A.6 Tasarım İlkeleri (içerik yazım kuralları)
1. **Önce "neden", sonra "nasıl"**: her modül bir üretim problemiyle (ör. "model neden prod'da bozuldu?") başlar.
2. **Araç-bağımsız kavram + araç-spesifik lab**: kavram bölümünde araç adı geçmez; lab'de bir birincil, bir alternatif araç gösterilir.
3. **Her modülde çalışan kod**: lab'ler yerelde (Docker Compose / kind / minikube) çalışmalı; bulut zorunlu değil, bulut karşılığı "Bulutta yapmak" kutusunda anlatılır.
4. **Tek capstone hattı**: modüller capstone projeye (`Modül 21) kademeli katkı verir.
5. **Çıktı odaklı**: her modül sonunda "Tamamlandı sayılır" kontrol listesi (roadmap'lerdeki "Done when" testi).
6. **Avrupa/Kanada bağlamı**: GDPR, EU AI Act, veri yerleşimi (data residency), on-prem/hybrid gerçekleri, açık kaynak ağırlıklı yığın.

---

## B. Modüllere Genel Bakış (özet tablo)

| # | Modül | Süre (saat) | Seviye |
|---|---|---|---|
| 00 | Başlarken: Kurs Haritası ve Lab Ortamı | 2 | Giriş |
| 01 | MLOps'a Giriş: Kavramlar, Yaşam Döngüsü, Olgunluk | 4 | Giriş |
| 02 | Mühendislik Temelleri: Python, Git, Linux, Docker | 8 | Temel |
| 03 | ML Sistem Tasarımı | 6 | Temel |
| 04 | Veri Yönetimi: Versiyonlama, Kalite, Veri Sözleşmeleri | 8 | Temel-Orta |
| 05 | Feature Engineering ve Feature Store | 6 | Orta |
| 06 | Deney Takibi ve Tekrarlanabilir Model Geliştirme | 6 | Orta |
| 07 | Pipeline Orkestrasyonu | 8 | Orta |
| 08 | Model Registry, Paketleme ve Artefakt Yönetimi | 5 | Orta |
| 09 | ML için CI/CD/CT ve GitOps | 8 | Orta |
| 10 | Model Serving ve Deployment Stratejileri | 10 | Orta-İleri |
| 11 | Kubernetes ve Bulut Altyapısı (IaC dahil) | 12 | İleri |
| 12 | Monitoring, Observability ve Drift | 8 | İleri |
| 13 | ML Test, Doğrulama ve Kalite Güvencesi | 5 | Orta-İleri |
| 14 | Güvenlik, Governance ve Uyumluluk | 6 | İleri |
| 15 | ML Platform Engineering | 8 | İleri |
| 16 | Dağıtık Eğitim, GPU Altyapısı ve FinOps | 8 | İleri |
| 17 | LLMOps I: Uygulama Katmanı (Prompt, RAG, Eval, Guardrails) | 10 | İleri |
| 18 | LLMOps II: LLM Serving, Fine-Tuning Ops ve Gateway | 10 | İleri |
| 19 | AgentOps: AI Agent'ların İşletimi | 6 | İleri |
| 20 | Kariyer: Roller, Sertifikalar, Portfolyo, Mülakat | 4 | Tümü |
| 21 | **Capstone**: Uçtan Uca Üretim MLOps + LLMOps Projesi | 20 | İleri |
| Ek | Sözlük, Cheat Sheet'ler, Araç Karşılaştırma, Kaynaklar | — | — |

Toplam yaklaşık 170 saat. Üç öğrenme yolu:
- **Hızlı yol (~60 s, 6 hafta):** 00-03, 06, 07, 09, 10, 12, + Capstone-lite
- **Standart yol (~120 s):** 00-14 + Capstone
- **Tam yol / Platform & LLM odaklı (~170 s):** hepsi

```mermaid
flowchart LR
  A[00-03 Temeller] --> B[04-06 Veri ve Deney]
  B --> C[07-09 Pipeline, Registry, CI/CD/CT]
  C --> D[10-11 Serving ve Altyapı]
  D --> E[12-14 Monitoring, Test, Güvenlik]
  E --> F[15-16 Platform, GPU]
  F --> G[17-19 LLMOps ve AgentOps]
  G --> H[21 Capstone]
  E --> H
  H --> I[20 Kariyer]
```

---

## C. Detaylı Müfredat

Her modül şablonu: **Hedefler → Alt Başlıklar → Lab → Diyagramlar (Mermaid) → Görseller (SVG) → Tamamlandı Sayılır**. Dosya adları `E'deki klasör yapısına göre verilmiştir (docs/NN-slug/...). Görsel kimlikleri: M = Mermaid, S = SVG.

---

### Modül 00 — Başlarken: Kurs Haritası ve Lab Ortamı  (docs/00-baslarken/)
**Hedefler:** Kursun yapısını anlamak; lab ortamını (Docker, kind, uv, make) kurmak.
**Alt başlıklar**
- 00.1 Bu eğitim kimler için, ön koşullar (Python, temel Git, komut satırı)
- 00.2 Öğrenme yolları (Hızlı / Standart / Tam) ve haftalık plan
- 00.3 Lab ortamı kurulumu: Linux/WSL2/macOS; Docker; uv; make; kind; kubectl; helm
- 00.4 Repo yapısı, lab'leri çalıştırma, Codespaces/devcontainer ile tek tıkla ortam
- 00.5 Capstone projesine genel bakış ve ilerleme takibi (checklist)
- 00.6 Katkı rehberi ve sorun bildirme
**Lab:** make doctor komutu ile ortam doğrulama (docker, kind, uv, python sürümü kontrolü).
**Diyagramlar:** M00-1 öğrenme yolu akışı; M00-2 lab ortamı bileşenleri (host → Docker → kind → servisler).
**Görseller:** S00-1 kurs haritası posteri (metro/subway-map tarzı, modüller istasyon); S00-2 kapak/banner.
**Tamamlandı sayılır:** make doctor yeşil.

---

### Modül 01 — MLOps'a Giriş: Kavramlar, Yaşam Döngüsü, Olgunluk  (docs/01-giris/)
**Hedefler:** ML sistemlerinin neden başarısız olduğunu açıklamak; yaşam döngüsünü ve rolleri çizebilmek; olgunluk seviyesi değerlendirmek.
**Alt başlıklar**
- 01.1 Notebook'tan üretime: "Hidden Technical Debt in ML Systems" ve ML'in gizli maliyetleri
- 01.2 ML yaşam döngüsü: problem → veri → özellik → eğitim → değerlendirme → deploy → izleme → yeniden eğitim
- 01.3 DevOps ile MLOps farkı: kod + veri + model üçlüsü, CI/CD/CT/CM
- 01.4 Roller ve takım yapıları (DS, MLE, DE, MLOps, Platform, SRE) ve sorumluluk matrisi (RACI)
- 01.5 Olgunluk modelleri: Google Level 0/1/2, Microsoft MLOps maturity; öz değerlendirme anketi
- 01.6 MLOps araç manzarası 2026 (kategorilere göre harita), build vs buy, açık kaynak vs yönetilen
- 01.7 Başarı metrikleri: DORA metrikleri ML'e uyarlanmış (deploy sıklığı, lead time, MTTR), model performans SLO'ları
- 01.8 LLMOps/AgentOps: MLOps'tan farkı (ön bakış)
**Lab:** Örnek bir "notebook projesi"ni Level 0 olarak analiz et; yapılacaklar listesi (backlog) çıkar.
**Diyagramlar:** M01-1 ML yaşam döngüsü (döngüsel flowchart); M01-2 CI/CD/CT/CM ilişkisi; M01-3 Google Level 0/1/2 karşılaştırması (flowchart); M01-4 roller arası el değiştirme sequenceDiagram.
**Görseller:** S01-1 "ML kodu sistemin küçük bir kısmıdır" (Sculley kutu diyagramı, özgün çizim); S01-2 araç manzarası haritası (kategori × araç); S01-3 olgunluk merdiveni infografiği; S01-4 rol Venn diyagramı (DE/DS/MLE/DevOps/MLOps).
**Tamamlandı sayılır:** Kendi/örnek projenin olgunluk seviyesini gerekçeleriyle belirler.

---

### Modül 02 — Mühendislik Temelleri: Python, Git, Linux, Docker  (docs/02-temeller/)
**Hedefler:** Üretim kalitesinde ML kodu yazmak, paketlemek, konteynerize etmek.
**Alt başlıklar**
- 02.1 Python proje yapısı: src layout, pyproject.toml, uv ile bağımlılık ve lock dosyası, ortam yönetimi
- 02.2 Kod kalitesi: ruff, mypy/pyright, pytest, pre-commit, tip ipuçları, Pydantic ile konfigürasyon/doğrulama
- 02.3 Notebook'tan script/paket'e geçiş (refactoring), Hydra/OmegaConf ile config yönetimi
- 02.4 Git ileri düzey: branch stratejileri (trunk-based), conventional commits, Git LFS, monorepo vs polyrepo
- 02.5 Linux, shell ve ağ temelleri (süreçler, systemd, port, DNS, curl, jq, ssh)
- 02.6 Docker derinlemesine: katmanlar, multi-stage build, cache, boyut optimizasyonu, CUDA imajları, non-root, .dockerignore
- 02.7 Docker Compose ile çok servisli ortamlar (MLflow + MinIO + Postgres)
- 02.8 12-Factor App ve ML'e uyarlaması; yapılandırma ve sır (secret) yönetimi temelleri
- 02.9 Tekrarlanabilirlik: sabit seed, deterministik eğitim, ortam sabitleme
**Lab:** Bir scikit-learn eğitim notebook'unu paketlenmiş, testli, Docker'lı projeye dönüştür; docker compose up ile MLflow+MinIO+Postgres ayağa kaldır.
**Diyagramlar:** M02-1 Docker multi-stage build akışı; M02-2 proje klasör ağacı (mindmap); M02-3 Compose servis topolojisi; M02-4 trunk-based git akışı (gitGraph).
**Görseller:** S02-1 Docker katman (layer) cache şeması; S02-2 notebook → paket dönüşüm öncesi/sonrası; S02-3 bağımlılık çözümleme (lock dosyası) infografiği.
**Tamamlandı sayılır:** Başka biri repoyu klonlayıp make train ile aynı metrikleri alır.

---

### Modül 03 — ML Sistem Tasarımı  (docs/03-sistem-tasarimi/)
**Hedefler:** İş problemini ML gereksinimlerine çevirmek; batch/online mimari seçmek; tasarım dokümanı yazmak.
**Alt başlıklar**
- 03.1 Problem çerçeveleme: iş hedefi → ML hedefi → metrik; ML gerçekten gerekli mi? (kural tabanlı baseline)
- 03.2 Gereksinimler: güvenilirlik, ölçeklenebilirlik, bakım yapılabilirlik, uyarlanabilirlik (Chip Huyen çerçevesi)
- 03.3 Metrikler: offline (AUC, F1, RMSE) vs online (CTR, dönüşüm), guardrail metrikleri, maliyet metrikleri
- 03.4 Mimari desenler: batch prediction, online prediction, streaming, edge/on-device, hybrid
- 03.5 Gecikme (latency) bütçesi, throughput, SLO/SLI/SLA, kapasite planlaması
- 03.6 Veri akışı tasarımı: training-serving skew, feedback loop, label gecikmesi (delayed labels)
- 03.7 Maliyet modelleme: CPU vs GPU, spot, yönetilen servis vs kendi altyapı
- 03.8 ML Design Doc şablonu, ADR (Architecture Decision Record) yazma
- 03.9 Vaka çalışmaları: öneri sistemi, sahtekârlık tespiti, talep tahmini, doküman arama (RAG)
**Lab:** Seçilen bir vaka için tam ML Design Doc + mimari diyagram yaz (capstone tasarım dokümanının ilk hali).
**Diyagramlar:** M03-1 batch vs online mimari karşılaştırma; M03-2 öneri sistemi uçtan uca sequence; M03-3 karar ağacı "batch mı online mı?"; M03-4 training-serving skew oluşum yeri.
**Görseller:** S03-1 gecikme bütçesi dağılım çubuğu (ağ/feature/model/post-process); S03-2 offline vs online metrik hunisi; S03-3 ML Design Doc şablonu görseli.
**Tamamlandı sayılır:** 3 sayfalık design doc + ADR seti.

---

### Modül 04 — Veri Yönetimi: Versiyonlama, Kalite, Veri Sözleşmeleri  (docs/04-veri/)
**Hedefler:** Veriyi kod gibi versiyonlamak ve test etmek; kalite kapıları kurmak.
**Alt başlıklar**
- 04.1 Veri kaynakları ve ingestion desenleri (batch, CDC, streaming); lakehouse ve tablo formatları (Parquet, Delta, Iceberg) — ML açısından
- 04.2 Veri versiyonlama: DVC, lakeFS, Git-LFS karşılaştırması; veri-kod-model bağlantısı (lineage)
- 04.3 Veri kalitesi: şema doğrulama (Pandera, Pydantic), Great Expectations / Soda, istatistiksel testler
- 04.4 Veri sözleşmeleri (data contracts) ve ekipler arası SLA
- 04.5 Etiketleme (labeling) süreçleri: Label Studio, zayıf denetim, etiket kalitesi, annotator uyuşması
- 04.6 Veri bölme stratejileri: zaman bazlı split, leakage önleme, grup bazlı split, cross-validation
- 04.7 Veri seti dokümantasyonu: Datasheets for Datasets, veri kataloğu (DataHub, OpenMetadata)
- 04.8 Gizlilik: PII tespiti/maskeleme, anonimleştirme, sentetik veri, GDPR'a giriş
- 04.9 Veri-merkezli AI: veri iyileştirme döngüsü
**Lab:** DVC (MinIO remote) ile veri versiyonlama + Great Expectations ile kalite kapısı + CI'da veri doğrulama.
**Diyagramlar:** M04-1 ingestion mimari (batch/stream); M04-2 DVC çalışma akışı sequence; M04-3 kalite kapısı akışı (geçti/kaldı → alarm); M04-4 data lineage grafı.
**Görseller:** S04-1 veri sızıntısı (leakage) zaman çizelgesi örneği; S04-2 Parquet/Delta/Iceberg karşılaştırma tablosu infografiği; S04-3 "veri sorunları piramidi".
**Tamamlandı sayılır:** Verideki bir değişiklik pipeline'ı kalite kapısında durdurur ve hangi sürüm olduğu izlenebilir.

---

### Modül 05 — Feature Engineering ve Feature Store  (docs/05-feature-store/)
**Hedefler:** Eğitim ve servis arasında tutarlı özellik üretmek; Feast ile Feature Store kurmak.
**Alt başlıklar**
- 05.1 Feature engineering desenleri: sayısal, kategorik, zaman serisi, metin/embedding feature'ları
- 05.2 Training-serving skew ve point-in-time correctness (zamanda doğru birleştirme)
- 05.3 Feature Store kavramı: offline store, online store, registry, materialization
- 05.4 Feast ile uygulama: Entity, FeatureView, FeatureService, push/stream feature'lar, on-demand feature'lar
- 05.5 Alternatifler: Tecton, Hopsworks, Databricks/Vertex/SageMaker Feature Store; ne zaman gerekir/gerekmez
- 05.6 Streaming feature pipeline (Kafka + Flink/Spark Structured Streaming kısa tanıtım)
- 05.7 Feature kalitesi, sahiplik, yeniden kullanım, feature lineage (Feast + MLflow entegrasyonu ile deneye bağlama)
- 05.8 Embedding'ler ve vektör feature'lar; Feature Store ile vector DB ilişkisi
**Lab:** Feast ile offline (Parquet) + online (Redis) store; point-in-time join ile eğitim seti; online feature'ı FastAPI'den çek.
**Diyagramlar:** M05-1 Feature Store mimarisi (offline/online/registry); M05-2 materialization sequence; M05-3 point-in-time join örneği; M05-4 "Feature Store gerekli mi?" karar ağacı.
**Görseller:** S05-1 point-in-time join zaman çizgisi (özelliğin geleceğe sızması yanlış vs doğru); S05-2 skew oluşum noktaları; S05-3 feature yaşam döngüsü.
**Tamamlandı sayılır:** Aynı feature tanımı hem eğitimde hem online serviste kullanılır; skew testi geçer.

---

### Modül 06 — Deney Takibi ve Tekrarlanabilir Model Geliştirme  (docs/06-deney-takibi/)
**Hedefler:** Tüm denemelerin (kod, veri, parametre, metrik, artefakt) izlenebilir olması.
**Alt başlıklar**
- 06.1 Neden deney takibi? Tekrarlanabilirlik, karşılaştırma, denetlenebilirlik
- 06.2 MLflow Tracking: run, experiment, params/metrics/artifacts, autolog, remote tracking server (Postgres + S3/MinIO)
- 06.3 MLflow 3 yenilikleri: LoggedModel, model-merkezli takip, GenAI tracing (LLMOps modülüne köprü)
- 06.4 Alternatifler: Weights & Biases, Neptune, Comet, ClearML; karşılaştırma ölçütleri
- 06.5 Hiperparametre optimizasyonu: Optuna, Ray Tune; erken durdurma, pruning
- 06.6 Veri + kod + model lineage: run'a git commit, veri sürümü (DVC) ve feature sürümü bağlama
- 06.7 Değerlendirme disiplini: baseline, ablation, istatistiksel anlamlılık, slice analizi
- 06.8 Model açıklanabilirliği (SHAP, kalibrasyon) — üretime etkisi
- 06.9 Deney yönetimi iş akışı: takım konvansiyonları, etiketleme (tags), adlandırma
**Lab:** MLflow server (compose) + Optuna ile 50 denemelik arama + en iyi modeli kaydetme; lineage ekranı.
**Diyagramlar:** M06-1 MLflow mimarisi (client, tracking server, backend store, artifact store); M06-2 deney yaşam döngüsü sequence; M06-3 lineage grafı (data@v → run → model@v).
**Görseller:** S06-1 örnek MLflow karşılaştırma ekranı çizimi (paralel koordinat grafiği); S06-2 Optuna optimizasyon geçmişi grafiği (matplotlib ile üretilmiş SVG); S06-3 tekrarlanabilirlik kontrol listesi posteri.
**Tamamlandı sayılır:** Herhangi bir kayıtlı modelin hangi commit, veri ve parametrelerle üretildiği tek tıkla bulunur.

---

### Modül 07 — Pipeline Orkestrasyonu  (docs/07-orkestrasyon/)
**Hedefler:** Eğitim ve veri iş akışlarını DAG olarak otomatikleştirmek, zamanlamak, izlemek.
**Alt başlıklar**
- 07.1 Orkestrasyon kavramları: DAG, task, idempotency, backfill, retry, SLA, sensör, tetikleyici
- 07.2 Apache Airflow 3: mimari, TaskFlow API, Assets (dataset-aware scheduling), KubernetesExecutor/KubernetesPodOperator
- 07.3 Prefect: Pythonic flow'lar, deployment, work pool
- 07.4 Dagster: software-defined assets, asset checks, sensörler; "veri varlığı" merkezli yaklaşım
- 07.5 Kubeflow Pipelines, Flyte, Argo Workflows: Kubernetes-native ML pipeline'ları; Metaflow ve ZenML'e kısa bakış
- 07.6 Araç seçimi karar çerçevesi (ekip, ölçek, K8s olgunluğu, veri vs ML odağı)
- 07.7 ML pipeline deseni: ingest → validate → feature → train → evaluate → register → (gate) → deploy
- 07.8 Pipeline testleri, ortam yönetimi (dev/stage/prod), parametrik pipeline'lar, gizli bilgi yönetimi
- 07.9 Retraining stratejileri: takvim bazlı, olay bazlı (drift), performans bazlı; maliyet dengesi
- 07.10 Hata yönetimi: alarmlar, dead-letter, idempotent yeniden çalıştırma
**Lab:** Aynı eğitim pipeline'ını Airflow ve Dagster'da yaz; birini kind üzerinde K8s executor ile çalıştır; kalite kapısı fail olunca durdur.
**Diyagramlar:** M07-1 uçtan uca ML pipeline DAG'ı; M07-2 Airflow mimari bileşenleri; M07-3 retraining tetikleyici karar akışı; M07-4 backfill sequence.
**Görseller:** S07-1 Airflow vs Prefect vs Dagster vs Kubeflow karşılaştırma radar grafiği; S07-2 asset graph örnek ekran çizimi; S07-3 idempotency "iki kere çalıştır aynı sonuç" infografiği.
**Tamamlandı sayılır:** Zamanlanmış pipeline: veri → eğit → doğrula → kayıt eder; kalite eşiği geçilmezse kayıt etmez.

---

### Modül 08 — Model Registry, Paketleme ve Artefakt Yönetimi  (docs/08-registry-paketleme/)
**Hedefler:** Modelleri sürümlenmiş, açıklanmış, güvenli şekilde dağıtıma hazır artefaktlara çevirmek.
**Alt başlıklar**
- 08.1 Model Registry: sürümler, alias'lar (champion/challenger), aşama yerine alias yaklaşımı, onay iş akışları
- 08.2 MLflow Model Registry uygulaması; Hugging Face Hub, W&B Registry, SageMaker/Vertex registry; OCI artefaktları olarak model (ORAS)
- 08.3 Model formatları: pickle riskleri, ONNX, TorchScript/torch.export, SavedModel, safetensors, GGUF
- 08.4 Model paketleme: MLflow pyfunc, BentoML Bento, KServe ModelCar/OCI, Docker imajı
- 08.5 Model Card, Data Card ve model meta verisi; imzalama (Sigstore/cosign), SBOM
- 08.6 Artefakt depoları: S3/MinIO, OCI registry (Harbor, GHCR), Nexus/Artifactory; saklama/ömür politikaları
- 08.7 Model promotion kuralları: otomatik kapılar (metrik eşiği, adalet testleri, performans/gecikme testleri) ve insan onayı
- 08.8 Geri alma (rollback) için sürüm stratejisi
**Lab:** Modeli ONNX'e çevir, registry'e alias ile kaydet, BentoML ile paketle, imajı cosign ile imzala ve GHCR'a gönder.
**Diyagramlar:** M08-1 registry yaşam döngüsü (state diagram: None→Staging alias→Champion→Archived); M08-2 promotion kapıları akışı; M08-3 artefakt akışı (train→registry→OCI→cluster).
**Görseller:** S08-1 model formatı karşılaştırma tablosu (taşınabilirlik/hız/güvenlik); S08-2 Model Card örnek tasarımı; S08-3 "pickle neden tehlikeli" uyarı infografiği.
**Tamamlandı sayılır:** Prod'daki modelin sürümü, imzası ve onay geçmişi doğrulanabilir.

---

### Modül 09 — ML için CI/CD/CT ve GitOps  (docs/09-cicd-ct/)
**Hedefler:** Kod, veri ve model değişikliklerini otomatik test edip dağıtan hatlar kurmak.
**Alt başlıklar**
- 09.1 ML için CI/CD farkları: kod + veri + model tetikleyicileri; çoklu pipeline'lar (CI, CD, CT)
- 09.2 GitHub Actions ile CI: lint, unit test, veri testi, küçük veri ile smoke-training, imaj build/push, cache
- 09.3 Model değerlendirmesinin PR'da raporlanması: CML ile metrik tablosu, grafik ve model karşılaştırması
- 09.4 CD: staging'e otomatik, prod'a onaylı dağıtım; ortam (environment) koruma kuralları, OIDC ile bulut kimlik doğrulama (statik anahtar yok)
- 09.5 GitOps: Argo CD / Flux; Helm ve Kustomize; ortam başına değer dosyaları; ApplicationSet
- 09.6 Continuous Training: pipeline tetikleme (yeni veri, drift olayı), eğitim → doğrulama → otomatik model terfisi
- 09.7 Release stratejileri ve dal modeli; sürümleme (SemVer + model sürümü + veri sürümü)
- 09.8 Pipeline güvenliği: sır yönetimi, minimum yetki, bağımlılık taraması (Trivy, pip-audit), SLSA
- 09.9 CI maliyeti ve hız: self-hosted runner, GPU runner, test seçimi
**Lab:** Repo'ya CI (lint+test+build) ve CD (Argo CD ile kind'a deploy) ekle; PR'da CML metrik raporu; model registry'de yeni alias gelince Argo CD'nin yeni sürümü dağıtması.
**Diyagramlar:** M09-1 CI/CD/CT üç hat bütünleşik diyagram; M09-2 PR → test → build → staging → onay → prod sequence; M09-3 GitOps pull modeli; M09-4 CT tetikleme olayları.
**Görseller:** S09-1 "üç tetikleyici" (kod/veri/model) infografiği; S09-2 örnek PR yorumu (CML raporu) mock-up; S09-3 GitOps vs push-CD karşılaştırması.
**Tamamlandı sayılır:** Bir PR açıldığında test+eğitim smoke+imaj build; merge sonrası staging'e kendi kendine dağıtım.

---

### Modül 10 — Model Serving ve Deployment Stratejileri  (docs/10-serving/)
**Hedefler:** Modeli doğru desende (batch/online/stream) servis etmek; güvenli yayın stratejileri uygulamak.
**Alt başlıklar**
- 10.1 Serving desenleri: batch inference, online (REST/gRPC), streaming, embedded, edge
- 10.2 FastAPI ile model servisi: girdi doğrulama, health/readiness, async, batch endpoint, OpenAPI
- 10.3 Model sunucuları: BentoML, MLServer, Triton Inference Server, TorchServe durumu, Ray Serve; ONNX Runtime
- 10.4 KServe: InferenceService, ServingRuntime, serverless/raw mod, autoscaling (scale-to-zero), transformer/explainer, model mesh
- 10.5 Performans: dinamik batching, model quantization, concurrency, CPU/GPU seçimi, profil çıkarma, yük testi (Locust/k6)
- 10.6 Deployment stratejileri: blue-green, rolling, canary, shadow (mirror), A/B test, multi-armed bandit
- 10.7 Trafik yönetimi: Gateway API / Istio / Envoy; ağırlıklı yönlendirme; otomatik rollback (Argo Rollouts, Flagger)
- 10.8 Autoscaling: HPA, KEDA (kuyruk/özel metrikler), GPU autoscaling
- 10.9 Batch scoring pipeline'ları ve çıktı yazma (idempotent); sonuç önbellekleme
- 10.10 Servis sözleşmeleri: API versiyonlama, şema evrimi, geriye uyumluluk
**Lab:** Aynı modeli FastAPI, BentoML ve KServe ile servis et; Locust ile yük testi; Argo Rollouts ile %10 canary + metrik bazlı otomatik rollback.
**Diyagramlar:** M10-1 online serving mimarisi; M10-2 KServe bileşenleri; M10-3 canary sequence (trafik %5→25→100); M10-4 shadow deployment akışı; M10-5 serving desenleri karar ağacı.
**Görseller:** S10-1 deployment stratejileri karşılaştırma şeması (4 panel animasyonsuz SVG); S10-2 latency vs throughput grafiği (batching etkisi); S10-3 serving araçları pozisyonlama haritası (kolaylık × ölçek).
**Tamamlandı sayılır:** Canary'de hata oranı artınca otomatik geri alma kanıtlanır; yük testi raporu SLO ile karşılaştırılır.

---

### Modül 11 — Kubernetes ve Bulut Altyapısı (IaC dahil)  (docs/11-altyapi/)
**Hedefler:** ML iş yüklerini Kubernetes'te çalıştırmak; altyapıyı kodla yönetmek; bulut ML servislerini karşılaştırmak.
**Alt başlıklar**
- 11.1 Kubernetes temelleri ML gözüyle: Pod, Deployment, Job/CronJob, Service, Ingress/Gateway API, ConfigMap/Secret, PV/PVC, namespace, kaynak istek/limitleri
- 11.2 Helm ve Kustomize; chart yazma; değer yönetimi
- 11.3 Kubernetes'te ML yığını: Kubeflow bileşenleri, KServe, Argo, MLflow, Feast kurulumu
- 11.4 Ağ, depolama ve kimlik: CSI, nesne depolama, workload identity/IRSA, NetworkPolicy
- 11.5 Altyapı olarak kod: Terraform/OpenTofu modülleri, state yönetimi, ortam yapısı; Pulumi'ye kısa bakış; Crossplane
- 11.6 Bulut ML platformları: AWS SageMaker, Google Vertex AI, Azure ML — mimari, fiyat modeli, ne zaman yönetilen servis
- 11.7 Avrupa/Kanada gerçekleri: veri yerleşimi, EU bölgeleri, sovereign cloud (OVHcloud, Scaleway, Hetzner, Kanada bölgeleri), on-prem/hybrid
- 11.8 Kubernetes'te ölçekleme: Cluster Autoscaler/Karpenter, node pool'lar, spot, öncelik (PriorityClass)
- 11.9 Sorun giderme (troubleshooting) rehberi: kubectl describe/logs/events, OOMKilled, ImagePullBackOff, Pending pod
- 11.10 Güvenilirlik: PDB, topology spread, yedekleme, felaket kurtarma
**Lab:** kind ile yerel küme; Helm ile MLflow+MinIO; Terraform ile bulutta (opsiyonel) küçük K8s kümesi veya localstack; bilinçli bozulmuş 5 pod'un sorunlarını giderme "kırık küme" lab'ı.
**Diyagramlar:** M11-1 ML platformu K8s referans mimarisi; M11-2 Terraform plan/apply akışı; M11-3 cluster ağ ve kimlik (IRSA) sequence; M11-4 bulut ML servisleri eşleştirme tablosu (flow).
**Görseller:** S11-1 K8s nesneleri ve ML iş yükü eşlemesi şeması; S11-2 bulut sağlayıcı servis eşleme (AWS/GCP/Azure/OSS) matris infografiği; S11-3 troubleshooting karar ağacı posteri.
**Tamamlandı sayılır:** Tüm yığın tek komutla (make cluster-up) ayağa kalkar ve terraform destroy ile temizlenir.

---

### Modül 12 — Monitoring, Observability ve Drift  (docs/12-izleme/)
**Hedefler:** Hem sistem sağlığını hem model kalitesini izlemek; alarm ve otomatik aksiyon tasarlamak.
**Alt başlıklar**
- 12.1 ML'de başarısızlık türleri: sessiz hatalar, veri bozulması, drift, feedback loop
- 12.2 Gözlemlenebilirliğin üç ayağı: metrik, log, trace; OpenTelemetry; Prometheus + Grafana + Loki + Tempo
- 12.3 Servis metrikleri: RED/USE, latency p50/p95/p99, hata oranı, GPU kullanımı, kuyruk uzunluğu
- 12.4 Veri kalitesi ve drift: data drift, concept drift, label drift, prediction drift; PSI, KS, Jensen-Shannon, Wasserstein
- 12.5 Evidently ile raporlar ve test suite'leri; WhyLabs/NannyML/Arize/Fiddler alternatifleri; Grafana entegrasyonu
- 12.6 Etiket gecikmesi: label'lar gelmeden performans tahmini (NannyML CBPE), proxy metrikler
- 12.7 İş metriği izleme ve model değeri; A/B test sonuçları
- 12.8 Alarm tasarımı: eşikler, alarm yorgunluğu, runbook'lar, on-call
- 12.9 Aksiyon: retraining tetikleme, rollback, kill switch, insan döngüsü
- 12.10 Olay yönetimi (incident), post-mortem şablonu, hata bütçesi
- 12.11 Log ve veri toplama deseni: tahmin kayıtları (prediction logging), gizlilik filtreleri, örnekleme
**Lab:** Servisten Prometheus metrikleri ve tahmin log'ları; Evidently ile drift raporu; Grafana dashboard + Alertmanager; sentetik drift enjekte edip retraining pipeline'ını tetikleme.
**Diyagramlar:** M12-1 izleme mimarisi (servis → OTel → Prometheus/Loki → Grafana/Alertmanager); M12-2 drift tespiti → retraining sequence; M12-3 alarm eskalasyon akışı; M12-4 prediction logging deseni.
**Görseller:** S12-1 drift türleri (veri dağılımı kaymasının histogramları, matplotlib SVG); S12-2 örnek Grafana dashboard tasarımı; S12-3 PSI eşik tablosu infografiği; S12-4 "izleme piramidi" (altyapı → servis → veri → model → iş).
**Tamamlandı sayılır:** Enjekte edilen drift alarm üretir ve pipeline otomatik tetiklenir; runbook yazılmıştır.

---

### Modül 13 — ML Test, Doğrulama ve Kalite Güvencesi  (docs/13-test/)
**Hedefler:** ML sistemleri için katmanlı test stratejisi kurmak.
**Alt başlıklar**
- 13.1 ML Test Skoru (Google ML Test Score) ve test piramidi
- 13.2 Veri testleri, özellik testleri, pipeline entegrasyon testleri
- 13.3 Model testleri: davranışsal testler (CheckList), invariance/directional expectation, slice-bazlı değerlendirme, regresyon testleri
- 13.4 Adalet ve yanlılık (fairness) ölçümü: Fairlearn, demografik eşitlik; sınırlar
- 13.5 Dayanıklılık: adversarial/perturbation, dağılım dışı (OOD) örnekler
- 13.6 Performans testleri: yük, gecikme, bellek, soğuk başlangıç
- 13.7 Üretimde test: shadow, canary, A/B, interleaving; istatistiksel güç ve örneklem büyüklüğü
- 13.8 Golden dataset yönetimi ve değerlendirme setlerinin versiyonlanması
- 13.9 Chaos engineering for ML (kısa)
**Lab:** pytest ile veri/model/davranış testleri; Fairlearn raporu; CI'da kalite kapısı.
**Diyagramlar:** M13-1 ML test piramidi; M13-2 model doğrulama kapısı akışı; M13-3 A/B test karar akışı.
**Görseller:** S13-1 slice bazlı performans ısı haritası (heatmap); S13-2 test piramidi infografiği; S13-3 A/B test güç analizi grafiği.
**Tamamlandı sayılır:** Zayıf bir alt grupta regresyon CI'da yakalanır.

---

### Modül 14 — Güvenlik, Governance ve Uyumluluk  (docs/14-guvenlik-governance/)
**Hedefler:** ML sistemlerini güvenli ve yasal olarak uyumlu işletmek.
**Alt başlıklar**
- 14.1 ML tehdit modeli: veri zehirleme, model hırsızlığı, membership inference, adversarial, tedarik zinciri, prompt injection (LLM bölümüne köprü)
- 14.2 Tedarik zinciri güvenliği: bağımlılık taraması, SBOM, imaj imzalama, güvenli model formatları (safetensors), model "pickle" saldırıları, SLSA
- 14.3 Kimlik ve erişim: RBAC, workload identity, en az yetki, Vault/External Secrets, KMS
- 14.4 Ağ ve çalışma zamanı güvenliği: NetworkPolicy, Pod Security, politika (OPA/Gatekeeper/Kyverno)
- 14.5 Veri gizliliği: GDPR (silinme hakkı, amaç sınırlaması), PII, diferansiyel gizlilik'e giriş, federated learning'e kısa bakış
- 14.6 EU AI Act: risk sınıfları, yüksek riskli sistem gereklilikleri, GPAI yükümlülükleri, belgelendirme ve kayıt (logging) gereksinimleri; zaman çizelgesi (yürürlük aşamaları doğrulanmalı)
- 14.7 Kanada: PIPEDA ve eyalet yasaları (ör. Quebec Law 25), federal AI mevzuatının durumu (güncel durumu doğrulayın); Türkiye: KVKK
- 14.8 Model risk yönetimi, NIST AI RMF, ISO/IEC 42001 kavramları
- 14.9 Denetim izi (audit trail), açıklanabilirlik, insan gözetimi
- 14.10 Sorumlu AI uygulamaları: model kartları, etki değerlendirmesi (DPIA)
**Lab:** Trivy+pip-audit CI taraması; cosign ile imaj/model imzası; Kyverno politikası ile imzasız imajı reddetme; bir modeli EU AI Act risk sınıflandırma çalışma sayfası.
**Diyagramlar:** M14-1 ML tehdit yüzeyi haritası; M14-2 imzalı tedarik zinciri akışı; M14-3 EU AI Act risk piramidi (flowchart); M14-4 secret erişimi sequence.
**Görseller:** S14-1 ML saldırı yüzeyi infografiği; S14-2 EU AI Act risk piramidi; S14-3 GDPR veri yaşam döngüsü şeması; S14-4 uyumluluk kontrol listesi.
**Tamamlandı sayılır:** İmzasız imaj cluster'da reddedilir; model için uyumluluk dosyası hazır.

---

### Modül 15 — ML Platform Engineering  (docs/15-platform/)
**Hedefler:** Birden çok ekibin kullanabileceği self-service ML platformu tasarlamak.
**Alt başlıklar**
- 15.1 Platform as a Product: kullanıcı araştırması, golden path, DevEx ve benimseme metrikleri
- 15.2 İç Geliştirici Platformu (IDP): Backstage, şablonlar (scaffolder), servis kataloğu
- 15.3 Referans mimari: veri → feature → eğitim → registry → serving → izleme (hepsini birleştiren platform katmanları)
- 15.4 Çok kiracılılık (multi-tenancy): namespace, kota, ağ izolasyonu, maliyet atfı (chargeback/showback), vcluster
- 15.5 Notebook/geliştirme ortamları: JupyterHub, Kubeflow Notebooks, Codespaces, uzak GPU geliştirme
- 15.6 Platform API/CLI/SDK tasarımı: tek komutla "yeni ML projesi", proje şablonları (cookiecutter/copier)
- 15.7 Build vs Buy vs Managed: Databricks, SageMaker, Vertex, Kubeflow, Domino, açık kaynak birleşimi; TCO analizi
- 15.8 Platform güvenilirliği: SLO'lar, destek modeli, versiyon yükseltme stratejisi, deprecation
- 15.9 Platform ekibi organizasyonu ve yol haritası; Team Topologies
**Lab:** Backstage (veya basit CLI) ile "yeni ML projesi" şablonu: repo + CI + MLflow experiment + namespace + dashboard tek seferde oluşur (copier + GitHub Actions).
**Diyagramlar:** M15-1 ML platform katman mimarisi (C4 Container); M15-2 golden path geliştirici yolculuğu (journey); M15-3 çok kiracılı namespace modeli; M15-4 "yeni proje oluştur" sequence.
**Görseller:** S15-1 platform katmanları infografiği (Developer Portal → Orkestrasyon → Hesaplama → Depolama); S15-2 build/buy karar matrisi; S15-3 platform olgunluk radarı.
**Tamamlandı sayılır:** Yeni bir ekip 15 dakikada çalışan eğitim+serving iskeleti alır.

---

### Modül 16 — Dağıtık Eğitim, GPU Altyapısı ve FinOps  (docs/16-gpu-finops/)
**Hedefler:** Büyük eğitim işlerini ve GPU kümelerini verimli işletmek; maliyeti kontrol etmek.
**Alt başlıklar**
- 16.1 GPU temelleri: CUDA, sürücü/uyumluluk, MIG, time-slicing, bellek hiyerarşisi, NVLink/InfiniBand
- 16.2 Kubernetes'te GPU: NVIDIA GPU Operator, device plugin, DCGM exporter, taint/toleration, node selector
- 16.3 İş kuyruğu ve çizelgeleme: Kueue, Volcano, gang scheduling, öncelik ve preemption, fair-share
- 16.4 Dağıtık eğitim: data parallel, FSDP/ZeRO (DeepSpeed), tensor/pipeline parallel kavramları; Ray Train, Kubeflow Trainer, PyTorch Elastic
- 16.5 Checkpointing, hata toleransı, yeniden başlatma; spot/preemptible stratejileri
- 16.6 Eğitim verimliliği: mixed precision (bf16), gradient accumulation, torch.compile, veri yükleme darboğazları, profil çıkarma (PyTorch Profiler, Nsight)
- 16.7 GPU izleme ve kullanım optimizasyonu; boşta GPU maliyeti
- 16.8 FinOps for ML: maliyet etiketleme, bütçe/alarm, Kubecost/OpenCost, rezervasyon vs spot, scale-to-zero
- 16.9 Sürdürülebilirlik: karbon ayak izi (CodeCarbon), bölge seçimi
- 16.10 GPU bulutları ve alternatifler (hyperscaler, GPU bulutları, on-prem) — karar rehberi
**Lab:** kind/GPU'suz ortamda Kueue kuyruğu simülasyonu + küçük PyTorch DDP işi (CPU, gloo); (opsiyonel) Colab/GPU VM üzerinde FSDP deneyi; OpenCost ile maliyet raporu.
**Diyagramlar:** M16-1 GPU scheduling akışı (Kueue ClusterQueue/LocalQueue); M16-2 data/model/pipeline parallel şemaları; M16-3 checkpoint-resume sequence; M16-4 maliyet atfı akışı.
**Görseller:** S16-1 GPU bellek dağılımı (parametre/gradyan/optimizer/aktivasyon) yığın çubuk grafik; S16-2 paralelizm türleri infografiği; S16-3 spot vs on-demand maliyet-risk grafiği; S16-4 GPU kullanım ısı haritası.
**Tamamlandı sayılır:** İş kuyruğu üzerinden iş gönderilir, preempt edilen iş checkpoint'ten devam eder; maliyet raporu üretilir.

---

### Modül 17 — LLMOps I: Uygulama Katmanı (Prompt, RAG, Eval, Guardrails)  (docs/17-llmops-uygulama/)
**Hedefler:** LLM tabanlı uygulamaları yazılım disipliniyle geliştirip işletmek; "eval-driven development".
**Alt başlıklar**
- 17.1 MLOps vs LLMOps: neler değişti (ölçüt belirsizliği, non-determinism, maliyet/token, prompt = kod)
- 17.2 LLM uygulama mimarileri: prompting, RAG, tool use, fine-tuning, agent; hangisi ne zaman
- 17.3 Prompt yönetimi: versiyonlama, prompt registry (MLflow Prompt Registry, Langfuse, PromptLayer), şablonlama, A/B
- 17.4 RAG işletimi: doküman ingestion pipeline'ı, parçalama (chunking), embedding modeli seçimi, vektör veritabanları (pgvector, Qdrant, Milvus, Weaviate), hibrit arama + reranking, indeks güncelleme/yeniden indeksleme
- 17.5 Değerlendirme (Eval): golden set, LLM-as-a-judge, RAG metrikleri (faithfulness, context precision/recall, answer relevancy; Ragas, DeepEval, promptfoo, MLflow GenAI evaluate), insan değerlendirmesi, regresyon seti; eval'in CI'a bağlanması
- 17.6 LLM observability: trace (OpenTelemetry GenAI semantic conventions, MLflow Tracing, Langfuse, LangSmith, Arize Phoenix), token/maliyet/gecikme izleme, kullanıcı geri bildirimi toplama
- 17.7 Guardrails ve güvenlik: prompt injection, jailbreak, PII maskeleme, çıktı doğrulama (Pydantic/structured output), Llama Guard/NeMo Guardrails/Guardrails AI, OWASP LLM Top 10
- 17.8 Hallucination yönetimi, kaynak gösterme (grounding), güvenilirlik desenleri (retry, fallback modeli, circuit breaker)
- 17.9 Önbellekleme (semantic cache, prompt/KV cache), maliyet optimizasyonu (küçük model yönlendirme, router)
- 17.10 LLM uygulamalarının CI/CD'si: eval kapıları, prompt/model değişikliklerinde regresyon
**Lab:** pgvector/Qdrant ile RAG servisi; Ragas/promptfoo ile eval seti; MLflow/Langfuse ile trace; CI'da "eval skoru %X altına düşerse merge engeli".
**Diyagramlar:** M17-1 RAG uçtan uca mimarisi (ingestion + query); M17-2 eval-driven geliştirme döngüsü; M17-3 guardrails katmanları sequence; M17-4 LLM trace span ağacı; M17-5 "prompt / RAG / fine-tune" karar ağacı.
**Görseller:** S17-1 RAG pipeline infografiği (chunk → embed → index → retrieve → rerank → generate); S17-2 MLOps vs LLMOps karşılaştırma tablosu görseli; S17-3 eval metrikleri radar grafiği; S17-4 OWASP LLM Top 10 özet kartı; S17-5 maliyet/token dağılım grafiği.
**Tamamlandı sayılır:** Prompt veya retriever değişikliği CI'da otomatik değerlendirilir; trace'ler ve maliyet dashboard'da.

---

### Modül 18 — LLMOps II: LLM Serving, Fine-Tuning Ops ve Gateway  (docs/18-llmops-altyapi/)
**Hedefler:** Açık ağırlıklı LLM'leri kendi altyapında verimli servis etmek, ince ayar operasyonlarını yürütmek.
**Alt başlıklar**
- 18.1 LLM inference temelleri: prefill vs decode, KV cache, continuous batching, PagedAttention, speculative decoding, prefix caching
- 18.2 Model sunucuları: vLLM, SGLang, TensorRT-LLM, llama.cpp/Ollama (yerel); Hugging Face TGI durumu; karşılaştırma ölçütleri (TTFT, TPOT, throughput)
- 18.3 Kubernetes'te LLM serving: vLLM Production Stack, KServe (LLM runtime/GenAI), KubeAI, llm-d; model yükleme (OCI/ModelCar, PVC cache), hızlı soğuk başlangıç
- 18.4 Nicemleme (quantization): FP8/INT8/INT4, AWQ/GPTQ; kalite-maliyet dengesi; çoklu GPU (tensor parallel) servis
- 18.5 LLM autoscaling: kuyruk/KV cache tabanlı metrikler, KEDA, scale-to-zero, GPU paylaşımı
- 18.6 Fine-tuning operasyonları: SFT, LoRA/QLoRA, DPO, TRL/Axolotl/Unsloth, veri seti hazırlığı, eğitim pipeline'ı, adapter servis etme (multi-LoRA), değerlendirme
- 18.7 LLM Gateway: LiteLLM, Envoy AI Gateway, Kong/Portkey; yönlendirme, fallback, rate limit, API anahtarı/bütçe yönetimi, çoklu sağlayıcı (OpenAI/Anthropic/açık model)
- 18.8 Maliyet ve kapasite planlaması: token başına maliyet, GPU saat başına maliyet, kendi barındırma vs API break-even
- 18.9 Çok modelli (embedding, reranker, LLM) servis topolojisi
- 18.10 Veri egemenliği ve on-prem LLM senaryoları (Avrupa/Kanada için)
**Lab:** vLLM'i container'da çalıştır (küçük model, CPU/GPU), OpenAI-uyumlu API; LiteLLM gateway ile yönlendirme + bütçe; Locust ile TTFT/throughput ölçümü; (opsiyonel) QLoRA fine-tune + adapter servis.
**Diyagramlar:** M18-1 LLM serving mimarisi (gateway → router → vLLM replicas → KV cache/GPU); M18-2 istek yaşam döngüsü sequence (prefill/decode); M18-3 fine-tuning pipeline; M18-4 gateway yönlendirme ve fallback akışı.
**Görseller:** S18-1 continuous batching vs static batching zaman çizelgesi; S18-2 KV cache bellek şeması; S18-3 quantization kalite-boyut grafiği; S18-4 API vs self-host break-even eğrisi; S18-5 LoRA adaptörü şeması (W + BA).
**Tamamlandı sayılır:** Gateway arkasında ölçülmüş TTFT/throughput değerleri olan LLM servisi; birim maliyet hesabı.

---

### Modül 19 — AgentOps: AI Agent'ların İşletimi  (docs/19-agentops/)
**Hedefler:** Çok adımlı, araç kullanan agent'ları üretime güvenle almak.
**Alt başlıklar**
- 19.1 Agent mimarileri: ReAct, planlama, çoklu agent, workflow vs agent ayrımı; Model Context Protocol (MCP) ve A2A kavramı
- 19.2 Agent çerçeveleri ve işletim: LangGraph, OpenAI Agents SDK, CrewAI, Pydantic AI vb. (araç-bağımsız yaklaşım); durumlu işler için durable execution (Temporal)
- 19.3 Agent değerlendirme: görev başarı oranı, trajectory eval, araç çağrısı doğruluğu, simülasyon ortamları, regresyon
- 19.4 Agent gözlemlenebilirliği: iç içe trace, adım bazlı maliyet, döngü/sonsuz çağrı tespiti
- 19.5 Güvenlik: araç yetkileri, sandbox'lar, insan onayı (human-in-the-loop), prompt injection dolaylı saldırılar, MCP sunucu güvenliği
- 19.6 Hafıza ve durum yönetimi: kısa/uzun vadeli hafıza, vektör/grafik hafıza
- 19.7 Dağıtım: agent'ları servis olarak çalıştırma, kuyruk, zaman aşımı, idempotent araçlar, rate limit
- 19.8 Maliyet kontrolü ve bütçe sınırları; model yönlendirme
**Lab:** Basit bir araç kullanan agent; trace + eval seti (trajectory); sandbox'lı araç çağrısı; Temporal veya kuyrukla dayanıklı çalıştırma.
**Diyagramlar:** M19-1 agent döngüsü (flowchart); M19-2 MCP istemci-sunucu sequence; M19-3 insan onaylı araç çağrısı akışı; M19-4 agent trace span ağacı.
**Görseller:** S19-1 workflow vs agent spektrumu infografiği; S19-2 agent tehdit modeli (güven sınırları); S19-3 trajectory eval örnek çizimi.
**Tamamlandı sayılır:** Agent çalıştırmaları izlenebilir, bütçe ve zaman aşımı sınırlı, riskli araçlar onaya bağlı.

---

### Modül 20 — Kariyer: Roller, Sertifikalar, Portfolyo, Mülakat  (docs/20-kariyer/)
**Hedefler:** Avrupa ve Kanada'da MLOps/AI Platform rollerine hazırlanmak.
**Alt başlıklar**
- 20.1 Rol manzarası: MLOps Engineer, ML Platform Engineer, AI Platform Engineer, ML Infrastructure, LLMOps, SRE for ML; ilan analizi sonuçları (Uğur'un önceki skill araştırmasına referans — Python, Kubernetes, Docker, bulut, LLM/agentic)
- 20.2 Bölgesel notlar: Hollanda, Almanya, İsveç/Finlandiya/Estonya, İrlanda, İngiltere, Kanada — talep ve vize/destek (kısa, doğrulanabilir kaynaklarla; vize detayı bu kursun kapsamı dışı)
- 20.3 Sertifika yol haritası: CKA/CKAD, Terraform Associate, AWS ML Engineer Associate, Google Professional ML Engineer, Azure AI/DP-100 (güncel sınav kodları doğrulanmalı), karşılaştırma
- 20.4 Portfolyo: capstone'u vitrine çevirme, README, mimari diyagram, demo videosu, blog yazıları
- 20.5 Mülakat: sistem tasarımı (ML system design), Kubernetes/Docker soruları, MLOps senaryo soruları, LLMOps soruları; örnek soru bankası ve cevap çerçevesi
- 20.6 CV ve LinkedIn, açık kaynak katkısı, topluluklar
- 20.7 12 haftalık hedef planı
**Lab:** Capstone için portfolyo README'si ve 2 mülakat senaryosunun yazılı çözümü.
**Diyagramlar:** M20-1 rol yetkinlik haritası (mindmap); M20-2 sertifika/yol zaman çizelgesi (gantt); M20-3 mülakat süreci akışı.
**Görseller:** S20-1 yetkinlik radar grafiği; S20-2 12 haftalık plan posteri; S20-3 araç talebi bar grafiği (ilan verisinden).
**Tamamlandı sayılır:** Yayınlanmış portfolyo sayfası + soru bankasından 20 soruyu cevaplama.

---

### Modül 21 — Capstone: Uçtan Uca Üretim MLOps + LLMOps Projesi  (docs/21-capstone/)
**Hedefler:** Önceki tüm modülleri tek, çalışan, belgelenmiş bir sistemde birleştirmek.
**Önerilen proje:** "Destek Talepleri Zekâ Platformu" — iki bileşen: (A) **Klasik ML**: talep önceliği/sınıflandırma ve çözüm süresi tahmini (tabular + metin); (B) **LLM/RAG**: bilgi tabanı üzerinde soru-cevap asistanı. Alternatif konular: sahtekârlık tespiti, talep tahmini.
**Alt başlıklar (haftalık milestone'lar)**
- 21.1 Gereksinimler ve ML Design Doc, ADR'ler (Modül 03)
- 21.2 Repo, geliştirme ortamı, CI (Modül 02, 09)
- 21.3 Veri hattı, versiyonlama, kalite kapıları (Modül 04)
- 21.4 Feature Store (Feast) ve eğitim pipeline'ı (Modül 05, 06, 07)
- 21.5 Model Registry, paketleme, imzalama (Modül 08, 14)
- 21.6 Kubernetes'e GitOps ile deployment: KServe, canary (Modül 09, 10, 11)
- 21.7 İzleme, drift alarmı, otomatik retraining (Modül 12)
- 21.8 RAG servisi, eval seti, guardrails, LLM gateway, vLLM (Modül 17, 18)
- 21.9 Güvenlik/uyumluluk dosyası (model card, risk sınıflandırma) (Modül 14)
- 21.10 Maliyet raporu, kapasite ve SLO dokümanı (Modül 16)
- 21.11 Sunum: mimari diyagramlar, demo, post-mortem tatbikatı (bilinçli arıza)
- 21.12 Değerlendirme rubriği (puanlama tablosu) ve ileri seviye uzantılar (multi-tenant, agent ekleme)
**Teslim edilecekler:** capstone/ klasöründe çalışan repo iskeleti + referans uygulama, make up ile tek komutla ayağa kalkma, mimari dokümantasyon, runbook'lar, demo senaryosu.
**Diyagramlar:** M21-1 uçtan uca referans mimari (büyük flowchart/C4); M21-2 CI/CD/CT sequence; M21-3 inference istek yolu (RAG + klasik ML); M21-4 olay müdahale tatbikatı akışı.
**Görseller:** S21-1 büyük referans mimari posteri (tam sayfa SVG, katman renk kodlu); S21-2 haftalık milestone yol haritası; S21-3 değerlendirme rubriği radar grafiği; S21-4 örnek dashboard görselleri.
**Tamamlandı sayılır:** Rubriğe göre ≥ 80 puan.

---

### Ek (docs/ek/)
- Ek-A Sözlük (TR↔EN terimler, 150+ madde)
- Ek-B Cheat sheet'ler: Docker, kubectl, Helm, Git, MLflow, Feast, DVC, Airflow/Dagster, Terraform, vLLM (her biri tek sayfa, SVG/PNG indirilebilir)
- Ek-C Araç karşılaştırma matrisleri (deney takibi, orkestrasyon, serving, feature store, vektör DB, LLM observability)
- Ek-D Okuma listesi: kitaplar (Designing ML Systems, Machine Learning Engineering in Action, Reliable ML), kurslar (MLOps Zoomcamp, Made With ML), makaleler (Hidden Technical Debt, ML Test Score, Rules of ML), bloglar
- Ek-E Şablonlar: ML Design Doc, ADR, Model Card, Runbook, Post-mortem, Prod-readiness checklist
- Ek-F Sık sorulan sorular ve sorun giderme
- Ek-G Sürüm uyumluluk tablosu (kurs yazıldığındaki araç sürümleri; her çeyrek güncellenir)

---

## D. Görsel ve Diyagram Planı (genel kurallar)

### D.1 Sayısal hedef
- Her modülde **en az 3 Mermaid + 3 SVG**; capstone'da 4 Mermaid + 4 SVG. Toplam hedef: **~75 Mermaid diyagramı, ~75 SVG görsel**, ayrıca 10 cheat sheet.
- Her sayfa en az bir görsel/diyagram içermeli; 800 kelimeden uzun sayfada en az 2.

### D.2 Mermaid kuralları
- Türlerin dağılımı: flowchart (mimari, karar ağacı), sequenceDiagram (istek/olay akışı), stateDiagram-v2 (registry yaşam döngüsü), gitGraph, gantt, mindmap, journey, C4/architecture-beta (destekleniyorsa), erDiagram (feature store şeması).
- Düğüm etiketleri Türkçe; araç adları orijinal. Her diyagramın altında 1-2 cümlelik "Nasıl okunur?" açıklaması ve erişilebilirlik için kısa alt metin.
- Diyagram kaynakları Markdown içinde kalır (üretilmiş görüntü yerine) — kolay bakım, koyu/açık temaya otomatik uyum.
- Büyük diyagramlar için tıklayınca büyüten (lightbox / pan-zoom) yardımcı script: docs/javascripts/mermaid-zoom.js.

### D.3 SVG kuralları (özgün infografikler)
- Üretim: **elle yazılmış SVG** veya Python (matplotlib → SVG, Graphviz, svgwrite) betikleriyle **tekrar üretilebilir** şekilde; betikler tools/visuals/ altında, çıktılar docs/assets/img/NN-modul/ altında. Her SVG'nin kaynak betiği repo'da bulunmalı (make visuals ile yeniden üretilir).
- Palet (koyu/açık tema uyumlu, CSS değişkenleri kullan): birincil #3F51B5 (indigo), ikincil #00ACC1 (cyan), vurgu #FF7043 (turuncu), başarı #43A047, uyarı #FFB300, hata #E53935; nötr gri tonları. SVG içinde currentColor ve CSS değişkenleri tercih et; metin rengi sabit siyah/beyaz olmasın.
- Yazı tipi: sistem sans-serif (Inter/Roboto), min 14px; Türkçe karakterleri (ç, ğ, ı, ö, ş, ü) test et.
- Boyut: genişlik 1200 px viewBox, dosya < 150 KB; her SVG'de <title> ve <desc> (erişilebilirlik); dokümanda mutlaka alt= metni.
- Sosyal paylaşım için docs/assets/img/social/ altında 1200×630 PNG kapak (Material social plugin ile otomatik üretilebilir; Zensical'de destek durumu kontrol edilmeli).
- Telif: üçüncü taraf görseller kopyalanmaz; özgün çizilir veya lisansı belirtilir. Logo kullanımı yalnızca araç adlarını belirtmek için ve marka kurallarına uygun.

### D.4 Görsel türleri kütüphanesi (tekrar kullanılan bileşenler)
1. Modül kapak banner'ı (21 adet; ortak şablon, modül rengi + ikon)
2. "Büyük Resim" konumlandırma şeması: her modülün başında tam yaşam döngüsünde nerede olduğu (vurgulu)
3. Karşılaştırma matrisleri (araç seçimi)
4. Karar ağaçları
5. Önce/sonra (anti-pattern vs doğru desen) kartları
6. Zaman çizelgesi grafikleri (point-in-time, canary, drift)
7. Sentetik veriyle üretilmiş sonuç grafikleri (matplotlib → SVG)
8. Ekran görüntüsü yerine çizim mock-up (araç UI'ları sürümle eskir)
9. Cheat sheet posterleri

---

## E. GitHub Repo ve GitHub Pages Mimarisi

### E.1 Teknoloji seçimi ve gerekçe

| Seçenek | Değerlendirme |
|---|---|
| **Zensical** (mkdocs.yml uyumlu) — **ÖNERİLEN BİRİNCİL** | Material for MkDocs ekibinin yeni, bakımı aktif aracı; mkdocs.yml'i ve standart dizin yapısını doğrudan okur, Python-Markdown/pymdown eklentilerini ve Material görünümünü korur, GitHub Pages için resmi workflow örneği vardır, yerleşik yeni arama motoru var. Genç bir proje: bazı Material plugin'leri henüz yoktur. |
| **Material for MkDocs 9.7+ (sabitlenmiş sürüm)** — **YEDEK / GEÇİŞ KÖPRÜSÜ** | En olgun, Mermaid + Türkçe arama + koyu/açık mod + tüm eklentiler hazır; ancak **maintenance mode, upstream bakım 5 Mayıs 2027'ye kadar** (güvenlik düzeltmeleri). Yeni bir proje için tek başına riskli; mkdocs.yml aynı kaldığından Zensical'e geçiş kolaydır. |
| Docusaurus | React/MDX güçlü, ancak Python/ML topluluğu için fazla; Mermaid/arama/i18n var; Türkçe arama zayıf. |
| Astro Starlight | Hızlı, modern, i18n güzel; Mermaid için ek eklenti; ekosistem küçük. |
| Jupyter Book / Quarto | Çalıştırılabilir notebook odaklı; bu kursun ağırlığı "doküman + altyapı lab'i" olduğu için ikincil. |

**Karar:** mkdocs.yml tabanlı **Zensical** ile kur. İlk iş olarak "uyumluluk doğrulaması" yap (aşağıda E.7); herhangi biri kırılırsa aynı mkdocs.yml ile **Material for MkDocs 9.7.x (pinlenmiş)** ile yayınla. CI iki build'i de (Zensical ana, mkdocs-material yedek) doğrulayan bir "compat" job'u içerir. Böylece Mayıs 2027 sonrası bağımlılık riski yönetilir.

### E.2 Gerekli özellikler ve karşılıkları
- Türkçe yerelleştirme: theme.language: tr (arayüz metinleri); arama için Türkçe dil ayarı; sayfa dili <html lang="tr">
- Mermaid: pymdownx.superfences custom fence (mermaid)
- Arama: yerleşik arama (Türkçe karakter normalizasyonunu test et: "ı/İ, ş, ğ")
- Koyu/açık mod: palette toggle, sistem tercihini izle
- Kod: kopyalama düğmesi, satır vurgulama, başlıklı kod blokları, sekmeli (tabbed) içerik (Docker/K8s/Bulut alternatifleri için)
- Callout'lar (admonition): ipucu, uyarı, "Bulutta yapmak", "Avrupa/Kanada notu", "Sık yapılan hata"
- Gezinme: sol modül menüsü, sağ içindekiler, üstte sekmeler (modül grupları), önceki/sonraki, "Sayfayı düzenle" bağlantısı
- İlerleme takibi: görev listeleri (checkbox) + tarayıcıda localStorage ile ilerleme (docs/javascripts/progress.js)
- Erişilebilirlik ve performans: görseller lazy-load, SVG optimizasyonu (svgo), Lighthouse ≥ 90
- SEO/sosyal: meta açıklamaları, sitemap, Open Graph kapak görselleri
- İletişim: giscus yorumları (isteğe bağlı), Plausible/GoatCounter gibi gizlilik dostu analiz (GDPR uyumlu, çerezsiz); çerez bildirimi gerekmesin
- Lisans: kod için MIT/Apache-2.0, içerik için CC BY-SA 4.0 (kararı Uğur versin)

### E.3 Klasör / dosya yapısı (kesin yerleşim)

```text
mlops-engineering-tr/
├── README.md                      # Türkçe vitrin: ne, kimin için, nasıl çalıştırılır, site linki, rozetler
├── LICENSE
├── CONTRIBUTING.md  CODE_OF_CONDUCT.md  CHANGELOG.md
├── mkdocs.yml                     # Zensical ve Material for MkDocs ortak yapılandırma
├── pyproject.toml                 # docs bağımlılıkları (uv ile): zensical, pymdown-extensions, mkdocs-material (yedek, pin)
├── uv.lock
├── Makefile                       # make serve | build | visuals | lint | doctor | cluster-up | clean
├── .github/
│   ├── workflows/
│   │   ├── docs.yml               # build + GitHub Pages deploy (main'e push)
│   │   ├── pr-check.yml           # strict build, bağlantı kontrolü, markdownlint, SVG kontrolü, kod lab testleri
│   │   ├── labs-ci.yml            # lab kodlarının (pytest, docker build) matris testi
│   │   └── compat.yml             # haftalık: Zensical + mkdocs-material yedek build, sürüm güncelleme PR'ı
│   ├── ISSUE_TEMPLATE/ (hata, öneri, içerik düzeltme)
│   ├── PULL_REQUEST_TEMPLATE.md
│   └── dependabot.yml  (pip, github-actions, docker)
├── .devcontainer/devcontainer.json   # Codespaces: Python, Docker-in-Docker, kind, kubectl, helm
├── docs/
│   ├── index.md                   # ana sayfa (hero, öğrenme yolları, kurs haritası)
│   ├── nasil-kullanilir.md        # öğrenme yolları, ilerleme takibi
│   ├── 00-baslarken/ index.md kurulum.md lab-ortami.md yol-haritasi.md
│   ├── 01-giris/ index.md yasam-dongusu.md olgunluk.md roller.md arac-manzarasi.md ...
│   ├── 02-temeller/ ... (her modül: index.md = hedefler + özet + alt başlık listesi; her alt başlık ayrı .md; lab.md; kontrol-listesi.md)
│   ├── ... 03 ... 20-kariyer/
│   ├── 21-capstone/ index.md 01-tasarim.md ... 12-degerlendirme.md
│   ├── ek/ sozluk.md cheatsheets/ karsilastirma/ kaynaklar.md sablonlar/ sss.md surum-tablosu.md
│   ├── assets/
│   │   ├── img/NN-modul/*.svg     # modül görselleri (kaynak betiğiyle üretilmiş)
│   │   ├── img/social/            # kapaklar
│   │   ├── logo.svg favicon.svg
│   ├── stylesheets/extra.css      # renk, tipografi, SVG/diyagram kart stilleri, yazdırma stili
│   ├── javascripts/ mermaid-zoom.js progress.js mermaid-init.js
│   └── includes/ abbreviations.md (sözlük kısaltmaları – hover açıklama), snippets/ (tekrar eden uyarı kutuları)
├── labs/                          # çalıştırılabilir lab kodu (dokümandan bağımsız test edilebilir)
│   ├── 02-temeller/ (src/, tests/, Dockerfile, compose.yml, Makefile)
│   ├── 04-veri/  05-feast/  06-mlflow/  07-orkestrasyon/{airflow,dagster}/
│   ├── 08-registry/  09-cicd/  10-serving/{fastapi,bentoml,kserve}/
│   ├── 11-k8s/{kind,helm,terraform}/  12-monitoring/  13-test/  14-guvenlik/
│   ├── 15-platform/  16-gpu/  17-rag/  18-vllm/  19-agent/
│   └── README.md                  # lab'lerin ortak kuralları (pin'li sürümler, make hedefleri)
├── capstone/                      # referans çözüm (kurs metni yarım bırakılan alan: öğrenci iskeleti + referans dal)
│   ├── starter/  reference/  rubric.md
├── tools/
│   ├── visuals/                   # SVG/grafik üreten betikler (Python), makefile hedefi: make visuals
│   │   ├── common/palette.py theme.py
│   │   └── NN_modul/*.py
│   ├── check_links.py  check_svg.py  check_frontmatter.py  new_module.py (iskelet üretici)
│   └── glossary/terms.yml         # sözlük tek kaynak; sozluk.md ve abbreviations otomatik üretilir
├── templates/                     # modül iskeleti, lab iskeleti (copier/cookiecutter)
└── data/                          # küçük örnek veri setleri (LFS gerekmesin, < 5 MB) + veri kaynağı/lisans notları
```

### E.4 Her bölüm sayfası için içerik şablonu (front matter + yapı)

```markdown
---
title: "Modül 05.2 — Training-Serving Skew ve Point-in-Time Correctness"
description: "Eğitim ve servis arasındaki tutarsızlığın nedenleri ve çözümü."
tags: [feature-store, feast, skew]
level: orta            # giris | temel | orta | ileri
duration: 25 dk
---
# Başlık
!!! abstract "Bu bölümde"
    - Hedef 1 ...
## Problem (neden?)       # gerçek üretim hikâyesi
## Kavram                 # araç bağımsız
## Mermaid / SVG          # en az bir görsel
## Uygulama (kod)         # tabbed: Yerel / Kubernetes / Bulut
## Sık yapılan hatalar    # !!! warning
## Özet ve kontrol listesi # - [ ] ...
## Daha fazlası           # kaynak bağlantıları
```

### E.5 mkdocs.yml iskeleti (Zensical ve Material ortak)

```yaml
site_name: MLOps Engineering — Türkçe Tutorial
site_description: Üretim odaklı MLOps, LLMOps ve ML Platform Engineering eğitimi
site_url: https://<kullanici>.github.io/mlops-engineering-tr/
repo_url: https://github.com/<kullanici>/mlops-engineering-tr
repo_name: mlops-engineering-tr
edit_uri: edit/main/docs/
copyright: İçerik CC BY-SA 4.0 · Kod MIT

theme:
  name: material
  language: tr
  logo: assets/logo.svg
  favicon: assets/favicon.svg
  palette:
    - media: "(prefers-color-scheme: light)"
      scheme: default
      primary: indigo
      accent: deep orange
      toggle: {icon: material/weather-night, name: Koyu moda geç}
    - media: "(prefers-color-scheme: dark)"
      scheme: slate
      primary: indigo
      accent: deep orange
      toggle: {icon: material/weather-sunny, name: Açık moda geç}
  features:
    - navigation.tabs
    - navigation.tabs.sticky
    - navigation.sections
    - navigation.path
    - navigation.indexes
    - navigation.top
    - navigation.footer
    - toc.follow
    - search.suggest
    - search.highlight
    - content.code.copy
    - content.code.annotate
    - content.tabs.link
    - content.action.edit

plugins:
  - search:
      lang: tr   # Türkçe arama davranışı ilk build'de test edilecek
  # Zensical'de yerel karşılığı olmayan plugin'ler eklenmeden önce uyumluluk tablosuna bakılır

markdown_extensions:
  - admonition
  - attr_list
  - md_in_html
  - def_list
  - footnotes
  - tables
  - toc: {permalink: true}
  - pymdownx.details
  - pymdownx.highlight: {anchor_linenums: true}
  - pymdownx.inlinehilite
  - pymdownx.snippets: {base_path: [docs/includes]}
  - pymdownx.tabbed: {alternate_style: true}
  - pymdownx.tasklist: {custom_checkbox: true}
  - pymdownx.superfences:
      custom_fences:
        - name: mermaid
          class: mermaid
          format: !!python/name:pymdownx.superfences.fence_code_format
  - pymdownx.emoji:
      emoji_index: !!python/name:material.extensions.emoji.twemoji
      emoji_generator: !!python/name:material.extensions.emoji.to_svg
  - abbr

extra_css: [stylesheets/extra.css]
extra_javascript: [javascripts/mermaid-zoom.js, javascripts/progress.js]
extra:
  analytics: {provider: custom}   # gizlilik dostu sayaç (Plausible/GoatCounter) için bölüm
  social:
    - {icon: fontawesome/brands/github, link: https://github.com/birdalugur}

nav:   # kesin sıra aşağıdaki modül listesidir; sekmeler: Başlangıç | Temeller | Veri ve Model | Operasyon | Platform | LLMOps | Kariyer & Capstone | Ek
  - Ana Sayfa: index.md
  - Başlangıç: [00-baslarken/index.md, 01-giris/index.md, 02-temeller/index.md, 03-sistem-tasarimi/index.md]
  # ... diğer modüller aynı kalıp
```

> Not: Dosya yolları ve bölümler yer tutucudur; kodlama ajanı nav'ı klasörleri tarayarak (veya literate-nav / Zensical'deki eşdeğer ile) üretmelidir. Zensical'de olmayan plugin'ler (ör. social, git-revision-date, minify, glightbox) için yerel alternatifler kullanılır veya çıkarılır; yalnızca Material yedeğinde etkinleştirilen plugin'ler ayrı bir mkdocs.material.yml içinde tutulur (INHERIT ile).

### E.6 GitHub Actions: Pages yayını (.github/workflows/docs.yml)

```yaml
name: Docs
on:
  push:
    branches: [main]
  workflow_dispatch:
permissions:
  contents: read
  pages: write
  id-token: write
concurrency:
  group: pages
  cancel-in-progress: true
jobs:
  build:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4   # sürümleri o günkü en güncel major'a yükselt
      - uses: astral-sh/setup-uv@v5
      - run: uv sync --frozen
      - run: uv run python tools/visuals/build_all.py   # SVG'leri yeniden üret (opsiyonel: commit'li çıktıyı doğrula)
      - run: uv run zensical build --clean               # yedek: uv run mkdocs build --strict
      - uses: actions/upload-pages-artifact@v3
        with: {path: site}
  deploy:
    needs: build
    runs-on: ubuntu-latest
    environment:
      name: github-pages
      url: ${{ steps.deployment.outputs.page_url }}
    steps:
      - id: deployment
        uses: actions/deploy-pages@v4
```

> Repo Ayarları → Pages → Source: "GitHub Actions" seçilmelidir (kodlama ajanı bunu README'ye adım olarak yazmalı; ayar değişikliğini kullanıcı yapar veya gh api ile yetkisi varsa ayrıca onay alınır).

### E.7 İlk build'de doğrulanacak uyumluluk kontrol listesi
- [ ] Mermaid diyagramları (flowchart, sequence, state, gitGraph, gantt, mindmap) Zensical'de render oluyor mu? Olmuyorsa: mermaid.min.js'i docs/javascripts/vendor/ altında yerel dosya olarak ekle ve mermaid-init.js ile ilklendir (tema değişimini dinle).
- [ ] Türkçe arama (ı, İ, ş, ğ, ü, ö, ç) sonuç veriyor mu?
- [ ] Koyu/açık modda SVG/Mermaid renkleri okunaklı mı?
- [ ] Admonition, tabbed, tasklist, code annotation çalışıyor mu?
- [ ] pymdownx.emoji twemoji ikonları, edit_uri, navigation.* özellikleri çalışıyor mu?
- [ ] Kırık bağlantı: 0; strict build uyarısı: 0
- [ ] Lighthouse (performans/erişilebilirlik/SEO) ≥ 90
- [ ] Yedek build (mkdocs-material 9.7+, Python ≥ 3.11) aynı mkdocs.yml ile geçiyor mu?

### E.8 Kalite ve otomasyon
- pr-check.yml: strict build, markdownlint (Türkçe için kısıtlı kural seti), lychee ile bağlantı kontrolü, SVG doğrulama (xmllint + boyut), front matter kontrolü, "her sayfada en az 1 görsel" kontrolü (tools/check_visuals.py)
- labs-ci.yml: lab'lerin birim testleri ve docker build'leri; ağır lab'ler (kind, GPU) için nightly/manual
- Dil kalitesi: terimler sözlüğü (tools/glossary/terms.yml) ile tutarlılık denetimi (ör. hep "Feature Store", "dağıtım (deployment)" ilk geçişte)
- Sürüm sabitleme: tüm lab'ler için bir versions.yml; compat.yml haftalık güncelleme PR'ı açar
- Release: modüller tamamlandıkça git tag (v0.1 ... v1.0), CHANGELOG

---

## F. Kodlama Ajanı İçin İnşa Planı

**Faz 0 — İskele (yarım gün):** repo, pyproject (uv), mkdocs.yml, tema, CI/Pages, boş modül klasörleri (tools/new_module.py), ana sayfa + 00 + 01. İlk deploy yeşil olmalı; E.7 listesi çalıştırılır ve sonuç docs/ek/surum-tablosu.md'ye yazılır.
**Faz 1 — Temel modüller (00-03)**, **Faz 2 — Veri/Model hattı (04-09)**, **Faz 3 — Serving/Altyapı/İzleme (10-14)**, **Faz 4 — Platform/GPU (15-16)**, **Faz 5 — LLMOps/AgentOps (17-19)**, **Faz 6 — Kariyer, Capstone, Ek (20-21)**, **Faz 7 — Cilalama:** sözlük, çapraz bağlantılar, Lighthouse, yazım denetimi, README.

Paralelleştirme önerisi: faz içinde her modül ayrı alt ajan/dal; her ajan kendi modülü için sırayla (1) alt başlık .md'leri, (2) Mermaid'ler, (3) SVG betikleri, (4) labs/ kodu + test, (5) kontrol listesi üretir. Ortak dosyalar (mkdocs.yml nav, sözlük, palet) tek kişide (koordinatör) toplanır.

**Kabul kriterleri (Definition of Done):**
1. Pages'te yayında, strict build temiz, arama ve Mermaid çalışıyor.
2. Her modülde: hedefler, tüm alt başlıklar, ≥1 lab (çalıştırılıp doğrulanmış), ≥3 Mermaid, ≥3 SVG, kontrol listesi.
3. Lab'ler temiz bir makinede (docker + kind ile) belirtilen komutlarla çalışıyor; sürümler pinlenmiş.
4. Türkçe dil kalitesi: doğal anlatım; terimler sözlükle tutarlı; çeviri kokan cümleler yok.
5. Her teknik iddia için güncel (resmi) kaynak; sürüme bağlı ifadelerde "Ek-G sürüm tablosuna" gönderme.
6. Capstone sıfırdan ayağa kalkıyor (make up) ve rubrik ≥ 80.

**Riskler ve notlar**
- Araç sürümleri hızlı değişir (özellikle LLM serving, Kubeflow, MLflow); sabit sürümlere bağlı ekran görüntüsü yerine çizim kullanın, sürüm tablosunu çeyreklik güncelleyin.
- Hukuki konular (EU AI Act yürürlük tarihleri, Kanada federal AI mevzuatı, vize/göç) yazım anında resmi kaynaktan doğrulanmalı; "hukuki tavsiye değildir" notu ekleyin.
- GPU gerektiren lab'ler için CPU/küçük model alternatifleri ve Colab/ücretsiz seçenekler sunulmalı.
- Zensical genç bir proje: E.7 testi başarısız olursa Material for MkDocs yedeğiyle yayınlayın ve compat.yml ile geçişi izleyin.
- Dışarıya gönderilen/yayınlanan her şey (repo oluşturma, Pages açma, push) kullanıcı onayıyla yapılmalıdır.
