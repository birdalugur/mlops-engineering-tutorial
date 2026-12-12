.PHONY: test train
export PYTHONPATH := src

test:
	python -m pytest -q tests

train:
	python -c "from train.baseline import predict_priority; print(predict_priority('Ödeme alındı ama sipariş yok'))"
