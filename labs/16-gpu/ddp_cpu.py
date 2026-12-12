"""GPU olmadan gloo ve tek süreç düşüncesi. Gerçek DDP torch ister."""


def all_reduce_mean(local_values: list[float]) -> float:
    if not local_values:
        raise ValueError("en az bir worker değeri gerekir")
    return sum(local_values) / len(local_values)
