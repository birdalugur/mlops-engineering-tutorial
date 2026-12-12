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
