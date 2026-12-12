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
