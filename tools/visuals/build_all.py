#!/usr/bin/env python3
"""Müfredat SVG'lerini yeniden üretir. Çalıştırma: python tools/visuals/build_all.py"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from renderers import (  # noqa: E402
    AMBER,
    BLUE,
    CYAN,
    GREEN,
    INDIGO,
    ORANGE,
    PURPLE,
    RED,
    TEAL,
    banner,
    bars,
    cheatsheet,
    columns,
    flow,
    histogram,
    konum,
    logo,
    matrix,
    metro,
    panels,
    poster,
    pyramid,
    radar,
    social,
    stacked,
    timeline,
)
from svgkit import SLATE  # noqa: E402

MODULES = [
    ("00", "Başlarken", "Giriş", "2 saat", "Kurs haritası, lab ortamı ve capstone'a bakış.", 0),
    ("01", "MLOps'a Giriş", "Giriş", "4 saat", "Yaşam döngüsü, olgunluk ve roller.", 0),
    ("02", "Mühendislik Temelleri", "Temel", "8 saat", "Python, Git, Linux ve Docker.", 0),
    ("03", "ML Sistem Tasarımı", "Temel", "6 saat", "Gereksinim, mimari ve design doc.", 0),
    ("04", "Veri Yönetimi", "Temel-Orta", "8 saat", "Versiyon, kalite ve sözleşme.", 1),
    ("05", "Feature Store", "Orta", "6 saat", "Point-in-time ve Feast.", 1),
    ("06", "Deney Takibi", "Orta", "6 saat", "MLflow, tekrarlanabilirlik, HPO.", 1),
    ("07", "Orkestrasyon", "Orta", "8 saat", "DAG, Airflow, Dagster, retraining.", 2),
    ("08", "Registry ve Paketleme", "Orta", "5 saat", "Alias, format, imza.", 2),
    ("09", "CI/CD/CT ve GitOps", "Orta", "8 saat", "Üç tetikleyici ve çekme modeli.", 2),
    ("10", "Model Serving", "Orta-İleri", "10 saat", "Online, batch, canary.", 3),
    ("11", "Kubernetes ve IaC", "İleri", "12 saat", "Küme, Helm, Terraform, bulut.", 3),
    ("12", "İzleme ve Drift", "İleri", "8 saat", "Metrik, log, trace, alarm.", 4),
    ("13", "Test ve Kalite", "Orta-İleri", "5 saat", "ML test piramidi ve adalet.", 4),
    ("14", "Güvenlik ve Uyumluluk", "İleri", "6 saat", "Tedarik zinciri, GDPR, EU AI Act.", 4),
    ("15", "ML Platform", "İleri", "8 saat", "Self-service ve çok kiracılık.", 5),
    ("16", "GPU ve FinOps", "İleri", "8 saat", "Kuyruk, paralel eğitim, maliyet.", 5),
    ("17", "LLMOps Uygulama", "İleri", "10 saat", "Prompt, RAG, eval, guardrails.", 6),
    ("18", "LLM Serving", "İleri", "10 saat", "vLLM, quantization, gateway.", 6),
    ("19", "AgentOps", "İleri", "6 saat", "Araç, iz, bütçe, onay.", 6),
    ("20", "Kariyer", "Tümü", "4 saat", "Rol, portfolyo, mülakat.", 7),
    ("21", "Capstone", "İleri", "20 saat", "Uçtan uca destek zekâ platformu.", 7),
]


def banners() -> None:
    for num, title, level, hours, blurb, stage in MODULES:
        banner(num, title, level, hours, blurb)
        konum(num, title, stage)


def diagrams() -> None:
    metro(
        "s00-1-kurs-haritasi",
        "Kurs haritası",
        "Modüller üç öğrenme hattı üzerinde istasyonlardır.",
    )
    flow(
        "s00-2-kapak",
        "Lab ortamı bileşenleri",
        "Host üzerinde Docker, kind kümesi ve paylaşılan servisler",
        "Geliştirici makinesi yerel küme ve servisleri taşır.",
        [
            ("Host", "Linux / macOS"),
            ("Docker", "imaj ve ağ"),
            ("kind", "Kubernetes"),
            ("Helm", "paketler"),
            ("Servisler", "MLflow, MinIO"),
        ],
    )
    poster(
        "s00-3-onkosullar",
        "Lab ön koşulları",
        "make doctor bu kapıları kontrol eder",
        "Eksik araç kursu durdurmaz; ilgili lab'i erteler.",
        ["Python 3.11+", "uv", "Git", "Docker", "kubectl", "Helm", "kind", "Make"],
    )

    columns(
        "s01-1-sculley",
        "ML kodu sistemin küçük parçasıdır",
        "Sculley ve arkadaşlarının hidden technical debt çerçevesinden özgün çizim",
        "Üretim maliyeti model kodunun dışında birikir.",
        "Notebook'ta görünen",
        "Üretimde duran",
        ["Model kodu", "Özellik denemesi", "Tek seferlik metrik", "Elle deploy"],
        ["Veri toplama", "Özellik hattı", "Doğrulama", "Servis", "İzleme", "Yapılandırma"],
    )
    matrix(
        "s01-2-arac-manzarasi",
        "Araç manzarası, 2026",
        "Kategori seçilir; ürün sonra gelir",
        "Aynı kategoride bir birincil, bir alternatif yeter.",
        ["Kategori", "Birincil", "Alternatif", "Ne zaman"],
        [
            ["Deney", "MLflow", "W&B", "Run izi şart"],
            ["Özellik", "Feast", "Tecton", "Online+offline"],
            ["Orkestrasyon", "Airflow", "Dagster", "Zamanlanmış hat"],
            ["Serving", "KServe", "BentoML", "K8s ölçeği"],
            ["İzleme", "Evidently", "NannyML", "Drift ve kalite"],
            ["LLM iz", "MLflow Trace", "Langfuse", "Span ve maliyet"],
        ],
    )
    pyramid(
        "s01-3-olgunluk",
        "Olgunluk merdiveni",
        "Google Level 0/1/2 ve platform katmanı",
        "Seviye atlamak araç kurmak değil, döngüyü otomatikleştirmektir.",
        [
            ("Level 0 — Manuel", "Notebook, elle deploy, iz yok", SLATE),
            ("Level 1 — Eğitim hattı", "CT, Feature Store, Registry", BLUE),
            ("Level 2 — CI/CD/CT", "Otomatik izleme ve yeniden eğitim", INDIGO),
            ("Level 3 — Platform", "Self-service, eval, GPU FinOps", ORANGE),
        ],
    )
    columns(
        "s01-4-roller",
        "Komşu roller",
        "MLOps kesişir, başkasının işini yutmaz",
        "RACI net değilse model kimseye ait olmaz.",
        "Modeli üreten",
        "Sistemi işleten",
        ["Data Scientist", "Deney ve metrik", "Handoff paketi"],
        ["MLOps / Platform", "Hat, registry, SLO", "On-call ve maliyet"],
    )

    stacked(
        "s02-1-docker-katman",
        "Docker katman önbelleği",
        "Sık değişen katman en altta olmamalı",
        "Bağımlılık kilidi koddan önce kopyalanır.",
        [("Taban imaj", 20, SLATE), ("Bağımlılık", 45, INDIGO), ("Kaynak kod", 25, CYAN), ("Giriş noktası", 10, ORANGE)],
        "Üstteki ince katman her commit'te yeniden çalışır; alttaki katman önbellekte kalır.",
    )
    columns(
        "s02-2-notebook-paket",
        "Notebook'tan pakete",
        "Aynı eğitim, farklı teslim",
        "Paket, testi ve imajı mümkün kılar.",
        "Önce",
        "Sonra",
        ["Tek notebook", "Gizli hücre durumu", "Kopyalanan veri yolu"],
        ["src yerleşimi", "pyproject ve kilit", "pytest ve Docker"],
    )
    flow(
        "s02-3-lockfile",
        "Bağımlılık çözümü",
        "İstek serbest, kilit kesindir",
        "uv lock dosyası her kurulumda aynı grafiği üretir.",
        [("pyproject", "aralıklar"), ("çözücü", "uv"), ("uv.lock", "tam sürüm"), ("imaj", "aynı ortam")],
    )

    stacked(
        "s03-1-gecikme-butcesi",
        "Gecikme bütçesi",
        "200 ms SLO içinde paylar",
        "Model süresi bütçenin tamamı değildir.",
        [("Ağ", 30, SLATE), ("Özellik", 50, CYAN), ("Model", 90, INDIGO), ("Son işlem", 30, ORANGE)],
        "Örnek online tahmin bütçesi. Paylar ürüne göre değişir; toplam SLO'yu aşmamalı.",
    )
    flow(
        "s03-2-metrik-hunisi",
        "Offline metrik huniden iş metriğine",
        "AUC tek başına yayın kararı değildir",
        "Her basamak bir öncekini yanlışlayabilir.",
        [("Offline", "AUC / F1"), ("Guardrail", "gecikme, adalet"), ("Online", "CTR, kayıp"), ("İş", "gelir, risk")],
    )
    poster(
        "s03-3-design-doc",
        "ML Design Doc iskeleti",
        "Üç sayfada karar görünür",
        "Şablon templates/ml-design-doc.md dosyasındadır.",
        ["Problem ve baseline", "Metrik ve SLO", "Veri ve etiket", "Mimari desen", "Risk ve uyum", "Yayın planı"],
    )

    timeline(
        "s04-1-leakage",
        "Veri sızıntısı zaman çizgisi",
        "Özellik, tahmin anında bilinmiyorsa sızıntıdır",
        "Zaman bazlı kesit, geleceği eğitime sokmaz.",
        [
            ("t-7g", "Olay", "müşteri kaydı"),
            ("t", "Kesit", "eğitim satırı"),
            ("t+1g", "Etiket", "churn"),
            ("t+2g", "Yasak", "gelecek özellik"),
        ],
    )
    matrix(
        "s04-2-tablo-formatlari",
        "Parquet, Delta, Iceberg",
        "ML açısından tablo formatı",
        "Format seçimi sorgu ve zaman yolculuğunu belirler.",
        ["Format", "Şema", "Zaman yolculuğu", "Ne zaman"],
        [
            ["Parquet", "Dosya", "Yok", "Değişmez anlık"],
            ["Delta", "İşlem günlüğü", "Var", "Databricks çevresi"],
            ["Iceberg", "Anlık görüntü", "Var", "Çok motorlu göl"],
        ],
    )
    pyramid(
        "s04-3-veri-piramidi",
        "Veri sorunları piramidi",
        "Alt katman kırıkken modele bakma",
        "Kalite kapısı alt katmanı durdurur.",
        [
            ("İş kararı", "Yanlış hedef", RED),
            ("Etiket", "Gürültü ve gecikme", ORANGE),
            ("Anlam", "Sızıntı, yanlış birleşim", AMBER),
            ("Şema", "Tip, null, aralık", INDIGO),
            ("Ulaşım", "Geç dosya, eksik gün", SLATE),
        ],
    )

    timeline(
        "s05-1-point-in-time",
        "Point-in-time join",
        "Doğru birleşim olay anından geriye bakar",
        "Gelecek özellik satıra sızmaz.",
        [
            ("t-2s", "Özellik v1", "geçerli"),
            ("t-1s", "Olay", "eğitim anı"),
            ("t", "Özellik v2", "henüz yok"),
            ("t+1s", "Etiket", "sonra gelir"),
        ],
    )
    flow(
        "s05-2-skew",
        "Training-serving skew noktaları",
        "Aynı tanım iki yerde yeniden yazılırsa kayar",
        "Feature Store tek tanımı her iki tarafa verir.",
        [("Ham veri", "kaynak"), ("Eğitim kodu", "pandas"), ("Servis kodu", "farklı formül"), ("Tahmin", "kaymış")],
    )
    flow(
        "s05-3-feature-yasam",
        "Özellik yaşam döngüsü",
        "Tasarımdan emekliye",
        "Sahipsiz özellik silinmeden yaşamaz.",
        [("Tasarla", "sözleşme"), ("Üret", "batch/stream"), ("Yayınla", "online"), ("İzle", "kalite"), ("Emekli et", "sürüm")],
    )

    bars(
        "s06-1-paralel-koordinat",
        "Deney karşılaştırması",
        "Sentetik beş run, doğrulama F1",
        "Çizim bir MLflow ekranının yerine geçer; sayılar örnektir.",
        [("baseline", 0.71, SLATE), ("run-12", 0.78, BLUE), ("run-27", 0.81, INDIGO), ("run-41", 0.84, CYAN), ("run-50", 0.80, ORANGE)],
    )
    bars(
        "s06-2-optuna",
        "HPO geçmişi",
        "Deneme ilerledikçe en iyi doğrulama kaybı",
        "Erken durdurma, kötü denemeyi yarıda keser.",
        [("d10", 0.42, SLATE), ("d20", 0.35, BLUE), ("d30", 0.31, INDIGO), ("d40", 0.29, CYAN), ("d50", 0.28, GREEN)],
    )
    poster(
        "s06-3-tekrarlanabilirlik",
        "Tekrarlanabilirlik kontrol listesi",
        "Bir run'ı başkası aynı metriklerle kurabilmeli",
        "Eksik halka, modeli açıklanamaz kılar.",
        ["Git commit", "Veri sürümü", "uv.lock", "Sabit tohum", "Parametreler", "Metrikler", "Ortam", "Özellik sürümü"],
    )

    radar(
        "s07-1-orkestrasyon-radar",
        "Orkestratör konumları",
        "1 zayıf, 5 güçlü — ekip bağlamına göre",
        "Tek doğru araç yoktur; olgunluk seçtirir.",
        ["Python deneyimi", "K8s yerlisi", "Veri varlığı", "Zamanlama", "ML operatörü", "Test"],
        [
            ("Airflow", [4, 4, 3, 5, 3, 4], INDIGO),
            ("Dagster", [5, 3, 5, 4, 3, 5], CYAN),
            ("Kubeflow", [3, 5, 3, 3, 5, 3], ORANGE),
        ],
    )
    flow(
        "s07-2-asset-graph",
        "Varlık grafı",
        "Dagster tarzı: tablo ve model birer asset",
        "Kontrol, varlık üretilmeden modeli kaydetmez.",
        [("ham_bilet", "tablo"), ("temiz", "kontrol"), ("özellik", "Feast"), ("model", "registry")],
    )
    columns(
        "s07-3-idempotency",
        "İki kez çalıştır, aynı sonuç",
        "Idempotent adım geri alınabilir",
        "Yan etki varsa anahtar ve yazma hedefi sabit olmalı.",
        "Kırılgan",
        "Dayanıklı",
        ["append tek dosyaya", "saat() ile ad", "kısmi yazım"],
        ["partition overwrite", "run_id anahtarı", "atomik yayın"],
    )

    matrix(
        "s08-1-format-karsilastirma",
        "Model formatları",
        "Taşınabilirlik, hız, güvenlik",
        "pickle üretim varsayılanı değildir.",
        ["Format", "Taşınabilirlik", "Hız", "Güvenlik"],
        [
            ["pickle", "Düşük", "Orta", "Kod çalıştırır"],
            ["ONNX", "Yüksek", "Yüksek", "Graf"],
            ["safetensors", "Yüksek", "Yüksek", "Ağırlık only"],
            ["GGUF", "Yerel LLM", "CPU dostu", "Ağırlık"],
        ],
    )
    poster(
        "s08-2-model-card",
        "Model Card bölümleri",
        "Kim, hangi veriyle, nerede kullanılmaz",
        "Kart, registry kaydının parçasıdır.",
        ["Amaç ve kullanıcı", "Veri", "Metrik", "Dilimler", "Etik risk", "Sürüm ve sahip"],
    )
    columns(
        "s08-3-pickle",
        "pickle neden tehlikelidir",
        "Yükleme, gömülü kodu çalıştırabilir",
        "Güvenilmeyen artefakt asla pickle ile açılmaz.",
        "pickle.load",
        "Güvenli alternatif",
        ["Keyfi __reduce__", "Sessiz RCE", "İmza yok"],
        ["safetensors", "ONNX", "cosign imzası"],
    )

    panels(
        "s09-1-uc-tetikleyici",
        "Üç tetikleyici",
        "Kod, veri ve model ayrı hatları uyandırır",
        "Tek pipeline her değişikliği taşıyamaz.",
        [
            ("Kod", "Pull request: lint, test, küçük veri ile smoke eğitim, imaj.", INDIGO),
            ("Veri", "Yeni sürüm veya kalite olayı: doğrula, gerekirse CT.", CYAN),
            ("Model", "Registry alias değişimi: GitOps kümede sürümü çeker.", ORANGE),
            ("İzleme", "Drift veya SLO ihlali: retraining ya da rollback.", RED),
        ],
    )
    matrix(
        "s09-2-cml-rapor",
        "PR üzerindeki CML özeti",
        "Örnek karşılaştırma, gerçek log değildir",
        "Eşik altı metrik birleştirmeyi durdurur.",
        ["Aday", "F1", "p95 ms", "Karar"],
        [
            ["champion", "0.86", "42", "prod alias"],
            ["challenger", "0.88", "47", "staging"],
            ["smoke-fail", "0.61", "40", "red"],
        ],
    )
    columns(
        "s09-3-gitops-vs-push",
        "GitOps ve itmeli CD",
        "Küme istenen durumu Git'ten çeker",
        "Kimlik, kümede kısa ömürlü belirteçle kalır.",
        "Push CD",
        "GitOps",
        ["CI kubeconfig tutar", "Drift görünmez", "Acil kubectl"],
        ["Argo CD / Flux", "Git tek kaynak", "Kendini onarır"],
    )

    panels(
        "s10-1-deploy-stratejileri",
        "Yayın stratejileri",
        "Dört desen, dört risk profili",
        "Canary metrik bozulursa otomatik geri alınır.",
        [
            ("Blue-green", "İki tam ortam. Kesme anlıktır, maliyet iki kattır.", BLUE),
            ("Rolling", "Pod'lar sırayla değişir. Geri almak yavaş olabilir.", INDIGO),
            ("Canary", "Trafiğin küçük payı yeni sürüme gider. Kapı metrikleridir.", ORANGE),
            ("Shadow", "Yeni sürüm cevap vermez, sadece izlenir. Kullanıcı etkilenmez.", TEAL),
        ],
    )
    bars(
        "s10-2-latency-throughput",
        "Dinamik batching etkisi",
        "Sentetik: batch büyüdükçe throughput artar, p95 uzar",
        "SLO, kabul edilebilir batch üst sınırını belirler.",
        [("batch 1", 40, CYAN), ("batch 4", 70, INDIGO), ("batch 8", 110, ORANGE), ("batch 16", 180, RED)],
        unit=" ms",
    )
    matrix(
        "s10-3-serving-harita",
        "Serving araçları",
        "Kolaylık ve ölçek birlikte seçilmez",
        "Başlangıç FastAPI, küme standardı KServe olabilir.",
        ["Araç", "Kolaylık", "Ölçek", "Yer"],
        [
            ["FastAPI", "Yüksek", "Orta", "Özel servis"],
            ["BentoML", "Yüksek", "Yüksek", "Paket"],
            ["KServe", "Orta", "Yüksek", "Kubernetes"],
            ["Triton", "Düşük", "Çok yüksek", "GPU"],
        ],
    )

    matrix(
        "s11-1-k8s-nesneleri",
        "Kubernetes nesnesi ve ML işi",
        "Her iş yükü doğru nesneye oturur",
        "Deployment ile batch eğitim karıştırılmaz.",
        ["İş", "Nesne", "Biter mi", "Ölçek"],
        [
            ["Online model", "Deployment", "Hayır", "HPA"],
            ["Eğitim", "Job", "Evet", "Kueue"],
            ["Gece skor", "CronJob", "Evet", "tek"],
            ["MLflow", "Stateful/Deploy", "Hayır", "tekil"],
        ],
    )
    matrix(
        "s11-2-bulut-matris",
        "Bulut ve açık karşılıklar",
        "Yönetilen servis her zaman daha ucuz değildir",
        "Avrupa'da bölge ve veri yerleşimi seçimi kısıtlar.",
        ["İhtiyaç", "AWS", "GCP", "Açık"],
        [
            ["Eğitim", "SageMaker", "Vertex", "Kubeflow"],
            ["Registry", "SM Registry", "Vertex", "MLflow"],
            ["Özellik", "Feature Store", "Vertex FS", "Feast"],
            ["Küme", "EKS", "GKE", "kind / kubeadm"],
        ],
    )
    flow(
        "s11-3-troubleshooting",
        "Pod sorun giderme",
        "Pending'den log'a giden kısa yol",
        "Olay satırı, tahminden önce okunur.",
        [("Pending", "kaynak?"), ("ImagePull", "adres?"), ("CrashLoop", "log"), ("OOMKilled", "limit"), ("Ready", "probe")],
    )

    histogram(
        "s12-1-drift-histogram",
        "Veri dağılımı kayması",
        "Referans ile canlı pencere",
        "Histogram kayması tek başına concept drift kanıtı değildir.",
    )
    matrix(
        "s12-2-grafana",
        "Örnek pano kutuları",
        "Servis, veri ve model aynı ekranda",
        "Pano, runbook bağlantısı olmadan eksiktir.",
        ["Kutu", "Sinyal", "Eşik", "Aksiyon"],
        [
            ["RED", "p95, hata", "SLO", "rollback"],
            ["GPU", "kullanım", "boşta %", "ölçek"],
            ["Drift", "PSI", "0.2", "CT"],
            ["İş", "onay oranı", "guardrail", "insan"],
        ],
    )
    matrix(
        "s12-3-psi",
        "PSI eşikleri",
        "Başlangıç değerleri, kalibrasyon ister",
        "Eşik, alarm yorgunluğuyla birlikte ayarlanır.",
        ["PSI", "Yorum", "Aksiyon"],
        [
            ["< 0.10", "Stabil", "İzle"],
            ["0.10 – 0.25", "Orta kayma", "İncele"],
            ["> 0.25", "Belirgin", "Runbook"],
        ],
    )
    pyramid(
        "s12-4-izleme-piramidi",
        "İzleme piramidi",
        "Alt katman körse üst metrik yalandır",
        "İş metriği en geç gelen, en değerli sinyaldir.",
        [
            ("İş", "gelir, kayıp, memnuniyet", ORANGE),
            ("Model", "kalite, kalibrasyon", INDIGO),
            ("Veri", "şema, drift, null", CYAN),
            ("Servis", "gecikme, hata, doygunluk", BLUE),
            ("Altyapı", "CPU, GPU, disk, ağ", SLATE),
        ],
    )

    matrix(
        "s13-1-heatmap",
        "Dilim performansı",
        "F1, sentetik dilimler",
        "Ortalama iyi olsa da bir dilim geriler.",
        ["Dilim", "Champion", "Aday", "Fark"],
        [
            ["tümü", "0.86", "0.88", "+0.02"],
            ["kanal: telefon", "0.84", "0.85", "+0.01"],
            ["dil: kısa", "0.81", "0.72", "-0.09"],
            ["gece", "0.80", "0.83", "+0.03"],
        ],
    )
    pyramid(
        "s13-2-test-piramidi",
        "ML test piramidi",
        "Ucuz test sık, pahalı test seyrek",
        "Üretim deneyi piramidin tepesidir.",
        [
            ("A/B ve canary", "gerçek trafik", RED),
            ("Entegrasyon", "uçtan uca hat", ORANGE),
            ("Model davranışı", "dilim, invariance", INDIGO),
            ("Veri ve birim", "şema, fonksiyon", CYAN),
        ],
    )
    bars(
        "s13-3-ab-guc",
        "Örneklem büyüdükçe güç",
        "Sentetik güç eğrisi, %2 bağıl fark için",
        "Küçük etki, büyük örneklem ister.",
        [("1k", 0.22, SLATE), ("5k", 0.48, BLUE), ("20k", 0.8, INDIGO), ("50k", 0.95, GREEN)],
    )

    flow(
        "s14-1-saldiri",
        "Saldırı yüzeyi",
        "Veriden araca uzanan zincir",
        "Her ok bir güven sınırıdır.",
        [("Veri", "zehir"), ("Artefakt", "pickle"), ("İmaj", "imzasız"), ("Araç", "prompt"), ("Çıkış", "PII")],
    )
    pyramid(
        "s14-2-eu-ai-act",
        "EU AI Act risk sınıfları",
        "Hukuki tavsiye değildir; sınıflar çerçevedir",
        "Yüksek risk, kayıt, veri yönetimi ve insan gözetimi ister.",
        [
            ("Kabul edilemez", "yasak uygulamalar", RED),
            ("Yüksek risk", "kritik karar sistemleri", ORANGE),
            ("Sınırlı risk", "şeffaflık yükümlülüğü", AMBER),
            ("Asgari risk", "gönüllü iyi pratik", GREEN),
        ],
    )
    flow(
        "s14-3-gdpr",
        "Kişisel veri yaşam döngüsü",
        "Amaç sınırlı, süre belirli, silme mümkün",
        "Eğitim seti de silme hakkının konusudur.",
        [("Topla", "hukuki sebep"), ("Azalt", "maskele"), ("Eğit", "süre"), ("Sil", "talep"), ("Kanıtla", "kayıt")],
    )
    poster(
        "s14-4-uyumluluk",
        "Yayın öncesi uyum dosyası",
        "Model kartı tek başına yetmez",
        "Lab, imzasız imajı politikayla reddeder.",
        ["Model card", "Veri kartı", "Risk sınıfı", "DPIA notu", "İmza", "SBOM", "İnsan gözetimi", "Log saklama"],
    )

    pyramid(
        "s15-1-platform-katman",
        "Platform katmanları",
        "Portal, yolu saklar; yolu yok etmez",
        "Altın yol, yeni ekibi on beş dakikada iskelete çıkarır.",
        [
            ("Geliştirici portalı", "şablon, katalog, sahip", ORANGE),
            ("Orkestrasyon", "hat, registry, eval", INDIGO),
            ("Hesaplama", "kuyruk, GPU, namespace", CYAN),
            ("Depolama", "nesne, özellik, vektör", TEAL),
        ],
    )
    matrix(
        "s15-2-build-buy",
        "Build / buy / yönetilen",
        "TCO yalnızca lisans değildir",
        "Çekirdek yetkinlik sizde kalır, emtia satın alınır.",
        ["Seçenek", "Kontrol", "Süre", "Ne zaman"],
        [
            ["Kendin kur", "Yüksek", "Uzun", "Ayırt edici"],
            ["Açık birleşim", "Yüksek", "Orta", "Bu kurs"],
            ["Yönetilen", "Orta", "Kısa", "Hız ve sınır"],
            ["Uçtan uca ürün", "Düşük", "Kısa", "Standart iş"],
        ],
    )
    radar(
        "s15-3-platform-radar",
        "Platform olgunluğu",
        "Ekip kendi platformunu bu eksenlerde skorlar",
        "Benimseme, özellik sayısından önemlidir.",
        ["Altın yol", "Self-service", "Güvenilirlik", "Maliyet", "Güvenlik", "Belgeler"],
        [("Hedef", [4, 4, 5, 4, 5, 4], INDIGO), ("Erken platform", [2, 2, 3, 2, 3, 2], ORANGE)],
    )

    stacked(
        "s16-1-gpu-bellek",
        "GPU bellek dağılımı",
        "Eğitim adımında tipik paylar, kavramsal",
        "Aktivasyon ve optimizer, parametreden büyük olabilir.",
        [("Parametre", 2, INDIGO), ("Gradyan", 2, CYAN), ("Optimizer", 4, ORANGE), ("Aktivasyon", 3, PURPLE)],
        "Paylar modele ve ZeRO aşamasına göre değişir. Birim göreli ağırlıktır.",
    )
    panels(
        "s16-2-paralellik",
        "Paralellik türleri",
        "İletişim deseni seçimi belirler",
        "Önce veri paralelliği, sığmazsa model paralelliği.",
        [
            ("Veri paralel", "Aynı model, farklı minibatch. Gradyan birleşir.", INDIGO),
            ("FSDP / ZeRO", "Durum parçalanır. Bellek düşer, iletişim artar.", CYAN),
            ("Tensor paralel", "Katman GPU'lara bölünür. Hızlı bağ gerekir.", ORANGE),
            ("Pipeline paralel", "Katman grupları sırayla. Baloncuk dikkat ister.", PURPLE),
        ],
    )
    bars(
        "s16-3-spot-maliyet",
        "Spot ve talep üzerine",
        "Göreli saat maliyeti, örnek katsayı",
        "Spot ancak checkpoint ile güvenlidir.",
        [("On-demand", 100, SLATE), ("Rezerve 1y", 60, BLUE), ("Spot", 35, ORANGE)],
    )
    matrix(
        "s16-4-gpu-isi",
        "GPU kullanım ısısı",
        "Saat x gün, sentetik doluluk",
        "Boşta GPU, FinOps alarmıdır.",
        ["Gün", "00-08", "08-16", "16-24"],
        [
            ["Pzt", "düşük", "yüksek", "orta"],
            ["Çar", "düşük", "yüksek", "yüksek"],
            ("Cmt", "boş", "düşük", "boş"),
        ],
    )

    flow(
        "s17-1-rag",
        "RAG hattı",
        "Parçala, göm, getir, yeniden sırala, üret",
        "İndeks bayatsa cevap da bayatlar.",
        [("Parça", "chunk"), ("Göm", "embedding"), ("İndeks", "vektör"), ("Getir", "hibrit"), ("Üret", "LLM")],
    )
    matrix(
        "s17-2-mlops-llmops",
        "MLOps ve LLMOps",
        "Döngü aynı, artefakt ve ölçü değişir",
        "Eval kapısı, metrik eşiğinin yerini alır.",
        ["Konu", "Klasik ML", "LLM uygulaması"],
        [
            ["Artefakt", "ağırlık", "prompt + indeks"],
            ["Ölçü", "F1, AUC", "faithfulness"],
            ["Belirsizlik", "düşük", "yüksek"],
            ["Maliyet", "tahmin", "token"],
        ],
    )
    radar(
        "s17-3-eval-radar",
        "RAG eval profili",
        "Sentetik iki retriever",
        "Tek skor yayın kararı olmaz.",
        ["Faithfulness", "Context precision", "Context recall", "Relevancy", "Gecikme", "Maliyet"],
        [("v1", [3, 3, 4, 3, 4, 4], SLATE), ("v2", [4, 4, 4, 5, 3, 3], INDIGO)],
    )
    poster(
        "s17-4-owasp",
        "OWASP LLM Top 10 özeti",
        "İsimler risk sınıfıdır, exploit tarif değildir",
        "Guardrail tek katman değildir.",
        ["Prompt injection", "Hassas veri sızıntısı", "Tedarik zinciri", "Veri zehirleme", "Aşırı yetki", "Aşırı güven", "Sistem prompt sızıntısı", "Vektör zayıflığı"],
    )
    stacked(
        "s17-5-maliyet-token",
        "Token maliyeti payı",
        "Örnek bir RAG isteği",
        "Bağlam, cevaptan pahalı olabilir.",
        [("Sistem", 5, SLATE), ("Geçmiş", 15, BLUE), ("Getirilen", 55, INDIGO), ("Cevap", 25, ORANGE)],
        "Paylar örnektir. Önbellek ve küçük modele yönlendirme bu dağılımı değiştirir.",
    )

    timeline(
        "s18-1-batching",
        "Continuous batching",
        "İstekler adım sınırında katılır ve ayrılır",
        "Statik batch, en yavaş isteği bekler.",
        [
            ("t0", "İstek A", "prefill"),
            ("t1", "A decode", "B katılır"),
            ("t2", "A biter", "B sürer"),
            ("t3", "C katılır", "slot boşaldı"),
        ],
    )
    stacked(
        "s18-2-kv-cache",
        "KV cache bellek",
        "Uzun bağlam, ağırlıktan büyük yer tutabilir",
        "PagedAttention parçalanmayı azaltır.",
        [("Ağırlık", 40, INDIGO), ("KV cache", 45, ORANGE), ("Çalışma", 15, CYAN)],
        "Göreli pay. Uzun eşzamanlı isteklerde KV cache baskın olur.",
    )
    bars(
        "s18-3-quantization",
        "Nicemleme: göreli boyut",
        "Kalite kaybı modele göre ölçülür, varsayılmaz",
        "INT4 her iş için güvenli değildir.",
        [("FP16", 100, SLATE), ("INT8", 50, BLUE), ("AWQ 4bit", 28, INDIGO), ("GGUF Q4", 26, ORANGE)],
    )
    bars(
        "s18-4-breakeven",
        "API ve kendi barındırma",
        "Göreli aylık maliyet, trafik arttıkça",
        "Başabaş noktası GPU saati ve doluluğa bağlıdır.",
        [("düşük trafik API", 20, CYAN), ("orta API", 70, BLUE), ("yüksek API", 140, RED), ("kendi GPU", 80, ORANGE)],
    )
    columns(
        "s18-5-lora",
        "LoRA adaptörü",
        "Taban ağırlık donuk, küçük matrisler öğrenir",
        "Çoklu adaptör, tabanı kopyalamadan servis edilir.",
        "Tam ince ayar",
        "LoRA",
        ["Tüm W güncellenir", "Büyük artefakt", "Pahalı geri alma"],
        ["W donuk", "A ve B küçük", "Adaptör değişir"],
    )

    flow(
        "s19-1-workflow-agent",
        "İş akışından agent'a",
        "Belirsizlik arttıkça denetim de artar",
        "Sabit adımlar workflow olarak kalır.",
        [("Sabit akış", "workflow"), ("Araçlı adım", "onaylı"), ("Serbest agent", "bütçe"), ("İz", "trajectory")],
    )
    flow(
        "s19-2-tehdit",
        "Agent güven sınırları",
        "Model, araç ve veri ayrı ayrı güvenilmez",
        "Dolaylı prompt injection araç çıktısından gelir.",
        [("Kullanıcı", "girdi"), ("Model", "plan"), ("Araç", "yan etki"), ("Dış veri", "zehirli"), ("İnsan", "onay")],
    )
    matrix(
        "s19-3-trajectory",
        "Trajectory eval örneği",
        "Başarı, yalnızca son cevaba bakmaz",
        "Yanlış araç, doğru cümleyle gizlenebilir.",
        ["Adım", "Beklenen", "Gözlenen", "Sonuç"],
        [
            ["1", "ara", "ara", "geçti"],
            ["2", "oku", "sil", "kaldı"],
            ["3", "cevapla", "cevapla", "anlamsız"],
        ],
    )

    radar(
        "s20-1-radar",
        "Yetkinlik radarı",
        "İlanlarda tekrar eden eksenler",
        "Derinlik bir eksende, farkındalık diğerlerinde.",
        ["Python", "Docker", "Kubernetes", "CI/CD", "Bulut", "LLM"],
        [("Hedef profil", [5, 4, 4, 4, 3, 4], INDIGO), ("Tipik başlangıç", [4, 3, 2, 3, 2, 2], ORANGE)],
    )
    timeline(
        "s20-2-plan",
        "12 haftalık plan",
        "Capstone her blokta büyür",
        "Haftalar örnektir; tempo size aittir.",
        [
            ("1-2", "Temel", "00-03"),
            ("3-5", "Veri", "04-06"),
            ("6-8", "Hat", "07-11"),
            ("9-10", "İz ve LLM", "12-18"),
            ("11-12", "Vitrin", "20-21"),
        ],
    )
    bars(
        "s20-3-arac-talebi",
        "İlanlarda araç vurgusu",
        "Göreli söz sıklığı, öğretici örnek",
        "Bu çubuklar bir anket değil, müfredat önceliğidir.",
        [("Python", 95, INDIGO), ("Docker", 80, CYAN), ("Kubernetes", 74, BLUE), ("CI/CD", 70, TEAL), ("Bulut", 66, ORANGE), ("LLM", 58, PURPLE)],
    )

    flow(
        "s21-1-referans-mimari",
        "Capstone referans mimarisi",
        "Klasik model ve RAG aynı platformda",
        "İki ürün, tek registry, tek izleme, tek GitOps.",
        [("Bilet verisi", "DVC"), ("Özellik", "Feast"), ("Sınıflandırma", "KServe"), ("Bilgi tabanı", "pgvector"), ("Asistan", "gateway")],
    )
    timeline(
        "s21-2-milestone",
        "Capstone kilometre taşları",
        "Her taş bir modüle bağlıdır",
        "Taş atlanmaz; zayıf taş rubrikte görünür.",
        [
            ("M1", "Tasarım", "ADR"),
            ("M2", "Veri", "kalite"),
            ("M3", "Model", "registry"),
            ("M4", "Yayın", "canary"),
            ("M5", "RAG", "eval"),
        ],
    )
    radar(
        "s21-3-rubrik",
        "Değerlendirme rubriği",
        "80 ve üzeri tamamlanmış sayılır",
        "Beş eksen eşit ağırlıklıdır.",
        ["Tasarım", "Otomasyon", "Güvenilirlik", "Güvenlik", "Anlatı"],
        [("Geçer eşik", [4, 4, 4, 4, 4], GREEN), ("Örnek çalışma", [5, 4, 4, 3, 5], INDIGO)],
    )
    matrix(
        "s21-4-dashboard",
        "Capstone pano özeti",
        "Demo'da bu dört kutu açık olmalı",
        "Tatbikat, panodaki bir alarmı gerçekten üretir.",
        ["Kutu", "Kaynak", "Sağlıklı", "Tatbikat"],
        [
            ["p95", "Prometheus", "< 80 ms", "gecikme"],
            ["F1 dilim", "eval job", "eşik üstü", "regresyon"],
            ["PSI", "Evidently", "< 0.1", "drift"],
            ["Token", "gateway", "bütçe içi", "taşma"],
        ],
    )


def sheets() -> None:
    cheatsheet(
        "cs-docker",
        "Docker kısa kart",
        [
            ("docker build -t app:dev .", "İmajı bağlamdan üretir"),
            ("docker compose up -d", "Çok servisi ayağa kaldırır"),
            ("docker compose logs -f app", "Servis günlüğünü izler"),
            ("docker image ls", "Yerel imajları listeler"),
            ("docker system df", "Disk kullanımını gösterir"),
        ],
    )
    cheatsheet(
        "cs-kubectl",
        "kubectl kısa kart",
        [
            ("kubectl get pods -A", "Tüm pod'ları listeler"),
            ("kubectl describe pod NAME", "Olay ve durumu açar"),
            ("kubectl logs NAME -c app", "Konteyner günlüğü"),
            ("kubectl apply -f dosya.yaml", "Bildirimi uygular"),
            ("kubectl rollout status deploy/app", "Yayın ilerlemesi"),
        ],
    )
    cheatsheet(
        "cs-helm",
        "Helm kısa kart",
        [
            ("helm repo add NAME URL", "Depo ekler"),
            ("helm upgrade --install REL CHART", "Kurar veya yükseltir"),
            ("helm template REL CHART", "YAML'i yerel basar"),
            ("helm history REL", "Sürüm geçmişi"),
            ("helm uninstall REL", "Sürümü kaldırır"),
        ],
    )
    cheatsheet(
        "cs-git",
        "Git kısa kart",
        [
            ("git switch -c cursor/konu", "Dal açar"),
            ("git status", "Çalışma ağacı"),
            ("git add -p", "Parça parça sahne"),
            ("git commit -m 'feat: ...'", "Conventional commit"),
            ("git pull --rebase origin main", "Güncel taban"),
        ],
    )
    cheatsheet(
        "cs-mlflow",
        "MLflow kısa kart",
        [
            ("mlflow server --backend-store-uri ...", "Tracking sunucusu"),
            ("mlflow.start_run()", "Run açar"),
            ("mlflow.log_metric('f1', 0.8)", "Metrik yazar"),
            ("mlflow.log_model(...)", "Model kaydeder"),
            ("mlflow.set_tracking_uri(URI)", "Uzak sunucu"),
        ],
    )
    cheatsheet(
        "cs-feast",
        "Feast kısa kart",
        [
            ("feast apply", "Registry'yi günceller"),
            ("feast materialize START END", "Online mağazaya yazar"),
            ("get_historical_features()", "Point-in-time eğitim"),
            ("get_online_features()", "Servis zamanı okuma"),
            ("feast ui", "Yerel arayüz"),
        ],
    )
    cheatsheet(
        "cs-dvc",
        "DVC kısa kart",
        [
            ("dvc init", "Depoyu DVC'ye açar"),
            ("dvc add data/raw", "Veriyi izler"),
            ("dvc remote add -d minio s3://...", "Uzak depo"),
            ("dvc push", "Veriyi uzak depoya yollar"),
            ("dvc pull", "Veriyi yerine getirir"),
        ],
    )
    cheatsheet(
        "cs-airflow",
        "Airflow kısa kart",
        [
            ("airflow dags list", "DAG listesi"),
            ("airflow dags test DAG DATE", "Tek çalıştırma testi"),
            ("airflow tasks test DAG TASK DATE", "Tek görev"),
            ("@dag ve @task", "TaskFlow API"),
            ("airflow dags backfill", "Geçmişi doldurur"),
        ],
    )
    cheatsheet(
        "cs-terraform",
        "Terraform kısa kart",
        [
            ("terraform fmt -recursive", "Biçim"),
            ("terraform init", "Sağlayıcı ve state"),
            ("terraform plan -out plan.bin", "Değişiklik planı"),
            ("terraform apply plan.bin", "Onaylı uygula"),
            ("terraform destroy", "Kaynakları siler"),
        ],
    )
    cheatsheet(
        "cs-vllm",
        "vLLM kısa kart",
        [
            ("vllm serve MODEL", "OpenAI uyumlu sunucu"),
            ("--max-model-len N", "Bağlam üst sınırı"),
            ("--gpu-memory-utilization 0.9", "Bellek payı"),
            ("/v1/chat/completions", "Sohbet uç noktası"),
            ("TTFT ve TPOT", "Gecikme ölçüleri"),
        ],
    )


def main() -> None:
    banners()
    diagrams()
    sheets()
    logo()
    social()
    produced = list((Path(__file__).resolve().parents[2] / "docs" / "assets").rglob("*.svg"))
    print(f"{len(produced)} SVG üretildi")


if __name__ == "__main__":
    main()
