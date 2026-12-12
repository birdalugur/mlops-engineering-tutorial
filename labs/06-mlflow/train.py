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
