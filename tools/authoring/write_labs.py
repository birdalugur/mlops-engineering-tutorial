#!/usr/bin/env python3
"""Lab, capstone ve şablon dosyalarını yazar. İçerik kasıtlı olarak küçüktür ve sözdizimi doğrudur."""

from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def put(rel: str, text: str) -> None:
    path = ROOT / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text.lstrip("\n"), encoding="utf-8")


def main() -> None:
    put(
        "data/README.md",
        """
# Örnek veri

`tickets.csv` sentetik destek talepleridir. Gerçek kişi, e-posta veya müşteri kimliği yoktur.
Kayıtlar bu eğitim için üretilmiştir ve kamu malı niyetiyle depo ile birlikte MIT kapsamında kullanılabilir.
""",
    )
    put(
        "data/tickets.csv",
        """ticket_id,created_at,channel,language,text,priority,resolution_hours
T-1001,2026-03-02T09:14:00Z,email,tr,Fatura iki kez çekildi,high,6
T-1002,2026-03-02T09:40:00Z,chat,tr,Şifre sıfırlama bağlantısı gelmiyor,medium,4
T-1003,2026-03-02T11:05:00Z,web,en,How do I export last month invoices,low,20
T-1004,2026-03-03T08:12:00Z,email,tr,Üretim kesildi kimse giriş yapamıyor,urgent,1
T-1005,2026-03-03T13:22:00Z,phone,tr,Rapor tarihi yanlış görünüyor,medium,12
T-1006,2026-03-04T07:55:00Z,chat,tr,Kargo takip numarası yok,low,30
T-1007,2026-03-04T16:41:00Z,email,en,Charged after cancellation,high,5
T-1008,2026-03-05T10:03:00Z,web,tr,API anahtarını nereden alırım,low,18
T-1009,2026-03-05T19:18:00Z,email,tr,Ödeme alındı ama sipariş açılmadı,high,3
T-1010,2026-03-06T09:01:00Z,chat,tr,Ekranda 500 hatası var,urgent,2
""",
    )
    put(
        "labs/README.md",
        """
# Lablar

Her lab, ilgili modülün komutlarını yerelde çalıştırmak için küçük ve sözdizimi doğrulanmış bir başlangıçtır.
Ağır servisler (kind, GPU, tam MLflow) isteğe bağlıdır. `make doctor` hangi aracın bulunduğunu söyler.

Ortak kurallar:

- Sürüm pinleri `docs/ek/surum-tablosu.md` ile aynı ailede tutulur.
- Gizli anahtar yazılmaz. Örnekler `changeme` gibi bariz yer tutucular kullanır ve gerçek ortama kopyalanmaz.
- Python dosyaları `python -m compileall labs capstone` ile doğrulanır.
""",
    )
    put(
        "labs/02-temeller/pyproject.toml",
        """
[project]
name = "ticket-trainer"
version = "0.1.0"
description = "Destek talebi önceliği için küçük eğitim paketi"
requires-python = ">=3.11"
dependencies = ["pydantic>=2.10", "pydantic-settings>=2.6"]

[project.optional-dependencies]
ml = ["scikit-learn>=1.5", "pandas>=2.2"]

[build-system]
requires = ["setuptools>=68"]
build-backend = "setuptools.build_meta"

[tool.setuptools.packages.find]
where = ["src"]
""",
    )
    put(
        "labs/02-temeller/src/train/__init__.py",
        '"""Destek talebi eğitim paketi."""\n\n__version__ = "0.1.0"\n',
    )
    put(
        "labs/02-temeller/src/train/config.py",
        '''
"""Ortam değişkenlerinden okunan eğitim yapılandırması."""

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class TrainConfig(BaseSettings):
    model_config = SettingsConfigDict(env_prefix="TRAIN_", extra="ignore")

    data_path: str = "data/tickets.csv"
    test_size: float = Field(default=0.2, gt=0, lt=1)
    seed: int = 42
    mlflow_uri: str = "http://127.0.0.1:5000"
    experiment: str = "ticket-priority"

    def split_sizes(self, rows: int) -> tuple[int, int]:
        test_rows = max(1, int(rows * self.test_size))
        return rows - test_rows, test_rows
''',
    )
    put(
        "labs/02-temeller/src/train/baseline.py",
        '''
"""Harici kütüphane olmadan çalışan kural tabanlı öncelik modeli."""

URGENT = ("kesildi", "500", "giremiyor", "down")
HIGH = ("fatura", "ödeme", "charged", "iptal")


def predict_priority(text: str) -> str:
    lowered = text.casefold()
    if any(token in lowered for token in URGENT):
        return "urgent"
    if any(token in lowered for token in HIGH):
        return "high"
    if "?" in text:
        return "low"
    return "medium"


def accuracy(pairs: list[tuple[str, str]]) -> float:
    if not pairs:
        return 0.0
    hits = sum(predict_priority(text) == label for text, label in pairs)
    return hits / len(pairs)
''',
    )
    put(
        "labs/02-temeller/tests/test_baseline.py",
        '''
from train.baseline import accuracy, predict_priority
from train.config import TrainConfig


def test_urgent_keyword() -> None:
    assert predict_priority("Üretim kesildi") == "urgent"


def test_accuracy_perfect_slice() -> None:
    pairs = [("500 hatası", "urgent"), ("fatura iki kez", "high")]
    assert accuracy(pairs) == 1.0


def test_split_respects_seed_config() -> None:
    cfg = TrainConfig(test_size=0.25, seed=7)
    train_rows, test_rows = cfg.split_sizes(100)
    assert (train_rows, test_rows) == (75, 25)
''',
    )
    put(
        "labs/02-temeller/Dockerfile",
        """
FROM python:3.12-slim AS build
WORKDIR /app
COPY pyproject.toml ./
COPY src ./src
RUN pip install --no-cache-dir .

FROM python:3.12-slim
RUN useradd --create-home --uid 10001 appuser
WORKDIR /app
COPY --from=build /usr/local /usr/local
USER appuser
ENTRYPOINT ["python", "-c", "from train.baseline import predict_priority; print(predict_priority('500 hatası'))"]
""",
    )
    put(
        "labs/02-temeller/compose.yml",
        """
services:
  postgres:
    image: postgres:16-alpine
    environment:
      POSTGRES_USER: mlflow
      POSTGRES_PASSWORD: changeme
      POSTGRES_DB: mlflow
    ports:
      - "5432:5432"
  minio:
    image: minio/minio:RELEASE.2025-04-22T22-12-26Z
    command: server /data --console-address ":9001"
    environment:
      MINIO_ROOT_USER: minio
      MINIO_ROOT_PASSWORD: changeme-minio
    ports:
      - "9000:9000"
      - "9001:9001"
  mlflow:
    image: ghcr.io/mlflow/mlflow:v3.18.1
    depends_on:
      - postgres
      - minio
    ports:
      - "5000:5000"
    command: >
      mlflow server
      --host 0.0.0.0
      --port 5000
      --backend-store-uri postgresql://mlflow:changeme@postgres:5432/mlflow
      --artifacts-destination s3://mlflow
""",
    )
    put(
        "labs/02-temeller/Makefile",
        """
.PHONY: test train
export PYTHONPATH := src

test:
	python -m pytest -q tests

train:
	python -c "from train.baseline import predict_priority; print(predict_priority('Ödeme alındı ama sipariş yok'))"
""",
    )
    put(
        "labs/04-veri/quality.py",
        '''
"""Destek talebi satırı için küçük veri sözleşmesi."""

from datetime import datetime
from pydantic import BaseModel, Field, ValidationError


class Ticket(BaseModel):
    ticket_id: str = Field(pattern=r"^T-\\d+$")
    created_at: datetime
    channel: str = Field(pattern=r"^(email|chat|web|phone)$")
    language: str = Field(pattern=r"^(tr|en)$")
    text: str = Field(min_length=3, max_length=2000)
    priority: str = Field(pattern=r"^(low|medium|high|urgent)$")
    resolution_hours: float = Field(ge=0, le=240)


def validate_rows(rows: list[dict]) -> list[str]:
    errors: list[str] = []
    for index, row in enumerate(rows):
        try:
            Ticket.model_validate(row)
        except ValidationError as exc:
            errors.append(f"satır {index}: {exc.error_count()} hata")
    return errors
''',
    )
    put(
        "labs/04-veri/dvc.yaml",
        """
stages:
  validate:
    cmd: python quality.py
    deps:
      - quality.py
      - ../../data/tickets.csv
    outs:
      - reports/quality.json
""",
    )
    put(
        "labs/04-veri/tests/test_quality.py",
        '''
from datetime import datetime, timezone

from quality import validate_rows


def test_valid_row() -> None:
    row = {
        "ticket_id": "T-1",
        "created_at": datetime.now(timezone.utc),
        "channel": "email",
        "language": "tr",
        "text": "Fatura iki kez çekildi",
        "priority": "high",
        "resolution_hours": 6,
    }
    assert validate_rows([row]) == []


def test_bad_channel_fails() -> None:
    row = {
        "ticket_id": "T-1",
        "created_at": datetime.now(timezone.utc),
        "channel": "fax",
        "language": "tr",
        "text": "deneme metni",
        "priority": "low",
        "resolution_hours": 1,
    }
    assert validate_rows([row])
''',
    )
    put(
        "labs/05-feast/feature_store.yaml",
        """
project: ticket_priority
provider: local
registry: data/registry.db
online_store:
  type: sqlite
  path: data/online.db
offline_store:
  type: file
entity_key_serialization_version: 3
""",
    )
    put(
        "labs/05-feast/features.py",
        '''
"""Eğitim ve servisin paylaştığı özellik fonksiyonları."""


def channel_code(channel: str) -> int:
    return {"email": 0, "chat": 1, "web": 2, "phone": 3}.get(channel, -1)


def text_length(text: str) -> int:
    return len(text.split())


def feature_vector(channel: str, text: str) -> dict[str, float]:
    return {"channel_code": float(channel_code(channel)), "text_tokens": float(text_length(text))}
''',
    )
    put(
        "labs/06-mlflow/train.py",
        '''
"""MLflow varsa run açar; yoksa metrikleri yazdırır."""

from pathlib import Path
import csv
import sys

sys.path.append(str(Path(__file__).resolve().parents[1] / "02-temeller" / "src"))
from train.baseline import accuracy  # noqa: E402


def load_pairs(path: Path) -> list[tuple[str, str]]:
    with path.open(encoding="utf-8") as handle:
        return [(row["text"], row["priority"]) for row in csv.DictReader(handle)]


def main() -> None:
    pairs = load_pairs(Path("data/tickets.csv"))
    score = accuracy(pairs)
    try:
        import mlflow
    except ImportError:
        print(f"f1_proxy={score:.3f} mlflow=yok")
        return
    mlflow.set_experiment("ticket-priority")
    with mlflow.start_run(run_name="baseline"):
        mlflow.log_param("model", "keyword")
        mlflow.log_metric("accuracy", score)
    print(f"accuracy={score:.3f}")


if __name__ == "__main__":
    main()
''',
    )
    put(
        "labs/07-orkestrasyon/airflow/dags/ticket_train.py",
        '''
"""Airflow 3 TaskFlow örneği. Ortam kurulmadan sözdizimi doğrulanır."""

from datetime import datetime

try:
    from airflow.sdk import dag, task
except ImportError:  # pragma: no cover - yerel sözdizimi denetiminde Airflow yoktur
    def dag(**_kwargs):
        def wrap(fn):
            return fn
        return wrap

    def task(fn):
        return fn


@dag(schedule="@daily", start_date=datetime(2026, 1, 1), catchup=False, tags=["mlops"])
def ticket_train():
    @task
    def validate() -> str:
        return "ok"

    @task
    def train(status: str) -> str:
        if status != "ok":
            raise RuntimeError("kalite kapısı kapalı")
        return "model-candidate"

    train(validate())


ticket_train()
''',
    )
    put(
        "labs/07-orkestrasyon/dagster/assets.py",
        '''
"""Dagster yüklü değilken de içe aktarılabilen varlık taslağı."""


def clean_tickets(rows: list[dict]) -> list[dict]:
    return [row for row in rows if row.get("text")]


def gate(metric: float, threshold: float = 0.5) -> str:
    if metric < threshold:
        raise RuntimeError(f"metrik {metric} eşiğin altında")
    return "champion-aday"
''',
    )
    put(
        "labs/08-registry/sign_notes.py",
        '''
"""Model dosyası için sahte imza yerine içerik özeti üretir.

Gerçek promosyon cosign ile yapılır; bu fonksiyon testte ağ istemez.
"""

import hashlib
from pathlib import Path


def digest(path: Path) -> str:
    data = path.read_bytes()
    return hashlib.sha256(data).hexdigest()
''',
    )
    put(
        "labs/09-cicd/ci-snippet.yml",
        """
name: train-smoke
on:
  pull_request:
jobs:
  smoke:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.12"
      - run: python -m compileall labs capstone
      - run: python labs/02-temeller/tests/test_baseline.py
""",
    )
    put(
        "labs/10-serving/fastapi/app.py",
        '''
"""Öncelik servisi. Üretimde model artefaktı bu fonksiyonun yerine geçer."""

from pydantic import BaseModel, Field


class PredictRequest(BaseModel):
    text: str = Field(min_length=1, max_length=4000)
    channel: str = "email"


class PredictResponse(BaseModel):
    priority: str
    model_version: str = "baseline-0"


def score(text: str) -> str:
    lowered = text.casefold()
    if "500" in lowered or "kesildi" in lowered:
        return "urgent"
    if "fatura" in lowered or "ödeme" in lowered:
        return "high"
    return "medium"


def create_app():
    from fastapi import FastAPI

    app = FastAPI(title="ticket-priority", version="0.1.0")

    @app.get("/health")
    def health() -> dict:
        return {"status": "ok"}

    @app.post("/predict", response_model=PredictResponse)
    def predict(body: PredictRequest) -> PredictResponse:
        return PredictResponse(priority=score(body.text))

    return app
''',
    )
    put(
        "labs/10-serving/kserve/inferenceservice.yaml",
        """
apiVersion: serving.kserve.io/v1beta1
kind: InferenceService
metadata:
  name: ticket-priority
  namespace: ml-prod
spec:
  predictor:
    containers:
      - name: kserve-container
        image: ghcr.io/birdalugur/ticket-priority:0.1.0
        ports:
          - containerPort: 8080
        resources:
          requests:
            cpu: "100m"
            memory: 256Mi
          limits:
            cpu: "1"
            memory: 1Gi
""",
    )
    put(
        "labs/10-serving/bentoml/service.py",
        '''
"""BentoML kurulu ortamda kullanılacak servis yüzeyi."""


def predict(text: str) -> dict:
    priority = "urgent" if "kesildi" in text.casefold() else "medium"
    return {"priority": priority}
''',
    )
    put(
        "labs/11-k8s/kind/cluster.yaml",
        """
kind: Cluster
apiVersion: kind.x-k8s.io/v1alpha4
name: mlops
nodes:
  - role: control-plane
    extraPortMappings:
      - containerPort: 80
        hostPort: 8080
""",
    )
    put(
        "labs/11-k8s/helm/mlflow-values.yaml",
        """
backendStore:
  postgres:
    enabled: true
    host: postgres
artifactRoot:
  s3:
    enabled: true
    bucket: mlflow
""",
    )
    put(
        "labs/11-k8s/terraform/main.tf",
        """
terraform {
  required_version = ">= 1.9.0"
}

variable "environment" {
  type    = string
  default = "dev"
}

output "name_prefix" {
  value = "mlops-${var.environment}"
}
""",
    )
    put(
        "labs/12-monitoring/alerts.yml",
        """
groups:
  - name: ticket-priority
    rules:
      - alert: TicketLatencyHigh
        expr: histogram_quantile(0.95, sum(rate(http_request_duration_seconds_bucket[5m])) by (le)) > 0.2
        for: 10m
        labels:
          severity: page
        annotations:
          summary: Tahmin p95 SLO dışında
          runbook: docs/12-izleme/alarm.md
      - alert: TicketDriftHigh
        expr: ml_feature_psi > 0.25
        for: 30m
        labels:
          severity: ticket
        annotations:
          summary: Özellik PSI eşiği aşıldı
""",
    )
    put(
        "labs/12-monitoring/drift.py",
        '''
"""İki pencere arasındaki kaba PSI hesabı."""

import math


def psi(expected: list[float], actual: list[float]) -> float:
    if len(expected) != len(actual) or not expected:
        raise ValueError("kovalar aynı uzunlukta olmalı")
    total_e = sum(expected) or 1
    total_a = sum(actual) or 1
    score = 0.0
    for exp, act in zip(expected, actual):
        pe = max(exp / total_e, 1e-6)
        pa = max(act / total_a, 1e-6)
        score += (pa - pe) * math.log(pa / pe)
    return score
''',
    )
    put(
        "labs/13-test/test_behavior.py",
        '''
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1] / "10-serving" / "fastapi"))
from app import score  # noqa: E402


def test_invoice_is_high() -> None:
    assert score("Fatura iki kez çekildi") == "high"


def test_empty_channel_words_stay_medium() -> None:
    assert score("Rapor tarihi yanlış") == "medium"
''',
    )
    put(
        "labs/14-guvenlik/require-signature.yaml",
        """
apiVersion: kyverno.io/v1
kind: ClusterPolicy
metadata:
  name: require-signed-images
spec:
  validationFailureAction: Enforce
  background: false
  rules:
    - name: check-image-signature-annotation
      match:
        any:
          - resources:
              kinds: ["Pod"]
      validate:
        message: İmaj cosign imzası olmadan kabul edilmez.
        pattern:
          metadata:
            annotations:
              mlops.dev/signed: "true"
""",
    )
    put(
        "labs/15-platform/scaffold.py",
        '''
"""Yeni ML projesi iskeletini bir dizine yazar."""

from pathlib import Path


def scaffold(target: Path, name: str) -> None:
    target.mkdir(parents=True, exist_ok=True)
    (target / "README.md").write_text(f"# {name}\\n\\nMLflow experiment: {name}\\n", encoding="utf-8")
    (target / "pyproject.toml").write_text(
        f'[project]\\nname = "{name}"\\nversion = "0.1.0"\\nrequires-python = ">=3.11"\\n',
        encoding="utf-8",
    )
''',
    )
    put(
        "labs/16-gpu/ddp_cpu.py",
        '''
"""GPU olmadan gloo ve tek süreç düşüncesi. Gerçek DDP torch ister."""


def all_reduce_mean(local_values: list[float]) -> float:
    if not local_values:
        raise ValueError("en az bir worker değeri gerekir")
    return sum(local_values) / len(local_values)
''',
    )
    put(
        "labs/16-gpu/kueue.yaml",
        """
apiVersion: kueue.x-k8s.io/v1beta1
kind: ClusterQueue
metadata:
  name: gpu-queue
spec:
  namespaceSelector: {}
  resourceGroups:
    - coveredResources: ["cpu", "memory", "nvidia.com/gpu"]
      flavors:
        - name: spot
          resources:
            - name: cpu
              nominalQuota: 16
            - name: memory
              nominalQuota: 64Gi
            - name: nvidia.com/gpu
              nominalQuota: 2
""",
    )
    put(
        "labs/17-rag/retrieve.py",
        '''
"""Küçük kelime kesişimi ile geri getirme. Vektör veritabanı lab notunda anlatılır."""


def retrieve(query: str, documents: list[str], k: int = 2) -> list[str]:
    tokens = set(query.casefold().split())
    ranked = sorted(documents, key=lambda doc: len(tokens & set(doc.casefold().split())), reverse=True)
    return ranked[:k]
''',
    )
    put(
        "labs/18-vllm/litellm.yaml",
        """
model_list:
  - model_name: ticket-assistant
    litellm_params:
      model: openai/local-model
      api_base: http://vllm:8000/v1
      api_key: os.environ/LITELLM_LOCAL_KEY
router_settings:
  routing_strategy: simple-shuffle
  num_retries: 1
general_settings:
  max_budget: 25
""",
    )
    put(
        "labs/19-agent/agent.py",
        '''
"""Araç çağrısını bütçe ve izin listesi ile sınırlayan küçük döngü."""

from dataclasses import dataclass, field


@dataclass
class Budget:
    max_steps: int = 4
    max_cost: float = 0.5
    spent: float = 0.0
    steps: int = 0

    def charge(self, cost: float) -> None:
        self.steps += 1
        self.spent += cost
        if self.steps > self.max_steps or self.spent > self.max_cost:
            raise RuntimeError("bütçe veya adım sınırı aşıldı")


@dataclass
class Agent:
    allowed_tools: set[str] = field(default_factory=lambda: {"search", "cite"})
    budget: Budget = field(default_factory=Budget)

    def call(self, tool: str, cost: float = 0.01) -> str:
        if tool not in self.allowed_tools:
            raise PermissionError(f"{tool} izinsiz")
        self.budget.charge(cost)
        return f"{tool}:ok"
''',
    )
    put(
        "capstone/rubric.md",
        """
# Capstone rubriği

Beş eksen, her biri 0-20. Toplam 80 ve üzeri tamamlanmış sayılır.

| Eksen | 20 puan | 0 puan |
| --- | --- | --- |
| Tasarım | Design doc, SLO, ADR | Yalnızca notebook |
| Otomasyon | CI, kalite kapısı, registry | Elle kopyalanan model |
| Güvenilirlik | Sağlık ucu, iz, runbook | Sessiz hata |
| Güvenlik | Sözleşme, imza notu, PII yok | Ham pickle |
| Anlatı | Mimari, demo, sınırlar | Çalışan ama anlatılmayan kod |
""",
    )
    put(
        "capstone/starter/README.md",
        """
# Capstone başlangıcı

Kural tabanlı öncelik ve kelime kesişimli geri getirme çalışır durumda gelir.
Feature Store, MLflow ve Kubernetes adımları modül lablarına bağlanır; bu iskelet onları içe aktarmadan demo verir.

```bash
python -m pytest -q capstone/starter/tests
python capstone/starter/demo.py
```
""",
    )
    put(
        "capstone/starter/demo.py",
        '''
"""Destek talebi platformunun çalışan iskeleti."""

import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[2] / "labs" / "17-rag"))
from retrieve import retrieve  # noqa: E402

KB = [
    "Fatura iadesi finans ekibine düşer ve üç iş günü sürer.",
    "API anahtarı hesap ayarları sayfasından üretilir.",
    "500 hatası olay kaydı açar ve öncelik acildir.",
]


def priority(text: str) -> str:
    lowered = text.casefold()
    if "500" in lowered or "kesildi" in lowered:
        return "urgent"
    if "fatura" in lowered or "ödeme" in lowered:
        return "high"
    return "medium"


def answer(question: str) -> dict:
    hits = retrieve(question, KB, k=1)
    return {"priority": priority(question), "context": hits[0] if hits else ""}


if __name__ == "__main__":
    print(answer("Üretimde 500 hatası var"))
''',
    )
    put(
        "capstone/starter/tests/test_demo.py",
        '''
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1]))
from demo import answer  # noqa: E402


def test_outage_is_urgent() -> None:
    result = answer("Üretimde 500 hatası var")
    assert result["priority"] == "urgent"
    assert "olay" in result["context"]
''',
    )
    put(
        "capstone/reference/README.md",
        """
# Referans çözüm

Başlangıç iskeletiyle aynı sözleşmeyi kullanır ve öncelik kararını açıklama alanıyla birlikte döndürür.
Bu, model kartındaki "neden bu sınıf" satırının kod karşılığıdır. Üretim modeli bu fonksiyonun arkasına bağlanır.
""",
    )
    put(
        "capstone/reference/service.py",
        '''
"""Açıklama üreten referans skorlayıcı."""


def explain(text: str) -> dict:
    lowered = text.casefold()
    if "500" in lowered or "kesildi" in lowered:
        return {"priority": "urgent", "reason": "kesinti sözcüğü"}
    if "fatura" in lowered or "ödeme" in lowered:
        return {"priority": "high", "reason": "ödeme sözcüğü"}
    return {"priority": "medium", "reason": "varsayılan"}
''',
    )
    put(
        "templates/ml-design-doc.md",
        """
# ML Design Doc — [proje adı]

Durum: taslak / incelemede / kabul  
Sahip:  
Tarih:

## 1. Problem

İş hedefi, bugünkü çözüm ve neden yetersiz olduğu. ML olmadan kural tabanlı baseline nedir?

## 2. Hedef ve metrik

Offline metrik, online metrik, guardrail, maliyet tavanı. SLO: gecikme, kullanılabilirlik, tazelik.

## 3. Veri

Kaynaklar, etiket gecikmesi, kişisel veri, saklama süresi, sızıntı riski.

## 4. Mimari

Batch, online, streaming veya hibrit. Eğitim-servis yolu. Başarısız olunca ne olur?

## 5. Yayın ve izleme

Kapılar, canary, drift, runbook sahibi.

## 6. Açık sorular

Karar verilmemiş konular. Her biri bir ADR adayıdır.
""",
    )
    put(
        "templates/adr.md",
        """
# ADR-[numara]: [başlık]

Tarih:  
Durum: önerildi / kabul / yerine geçti

## Bağlam

Hangi kuvvet bu kararı zorluyor?

## Karar

Ne yapıyoruz?

## Sonuç

Kazanç, bedel, geri dönüş yolu.

## Alternatifler

Ele alınan ve elenen seçenekler, tek cümlelik gerekçeleriyle.
""",
    )
    put(
        "templates/model-card.md",
        """
# Model Card — [model adı]

Sürüm:  
Sahip:  
Tarih:

## Amaç

Kim kullanır, hangi kararı destekler, kim kullanmamalı?

## Veri

Eğitim penceresi, etiket tanımı, bilinen boşluklar, kişisel veri.

## Metrik

Genel skor ve zorunlu dilimler. Eşik neden bu?

## Sınırlar

Hangi vardiya, kanal veya dil kapsam dışıdır?

## Etik ve uyum

Risk sınıfı notu (hukuki tavsiye değildir), insan gözetimi, itiraz yolu.

## Operasyon

Artefakt özeti, imza, rollback alias'ı, izleme panosu.
""",
    )
    put(
        "templates/runbook.md",
        """
# Runbook — [alarm adı]

## Belirti

Hangi sinyal, hangi eşik, hangi pano.

## Etki

Kullanıcı ne görür? Veri bozulur mu, yalnızca gecikme mi?

## İlk beş dakika

1. Yayını dondur veya önceki alias'a dön.
2. Son değişiklik: kod, veri, model.
3. Tahmin kaydından bir örnek çek.

## Teşhis

Kontrol edilecek metrikler ve log sorguları.

## İyileşme

Ne normale dönerse alarm kapanır? Müşteriye ne söylenir?

## Sonra

Post-mortem gerekir mi? Retraining tetiklensin mi?
""",
    )
    put(
        "templates/postmortem.md",
        """
# Post-mortem — [olay]

Tarih aralığı:  
Şiddet:  
Yazan:

## Özet

Ne oldu, kim etkilendi, ne kadar sürdü.

## Zaman çizgisi

Saat ve gözlem. Suçlama yok.

## Kök neden

Teknik neden ve onu görünmez kılan süreç nedeni.

## Ne işe yaradı

İyi çalışan alarm, runbook veya kişi.

## Aksiyonlar

Sahibi ve takip tarihi olan maddeler. "Daha dikkatli olalım" aksiyon değildir.
""",
    )
    put(
        "templates/prod-readiness.md",
        """
# Üretim hazırlık listesi

- [ ] Design doc ve güncel ADR bağlantısı var
- [ ] Veri sözleşmesi CI'da kırılıyor
- [ ] Eğitim tekrarlanabilir: commit, veri sürümü, kilit dosyası
- [ ] Model registry alias'ı ve model card dolu
- [ ] Sağlık ve hazır uçları var
- [ ] p95 ve hata SLO'su tanımlı
- [ ] Drift veya proxy metrik izleniyor
- [ ] Rollback denenmiş
- [ ] Runbook ve sahip belli
- [ ] Kişisel veri ve saklama süresi yazılmış
""",
    )
    print("lab ve şablon dosyaları yazıldı")


if __name__ == "__main__":
    main()
