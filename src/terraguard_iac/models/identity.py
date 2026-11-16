from dataclasses import dataclass

@dataclass(frozen=True, slots=True)
class Identity:
    subject: str
    tenant: str = "local"
    roles: tuple[str, ...] = ("auditor",)

    def can_scan(self): return "auditor" in self.roles or "admin" in self.roles
