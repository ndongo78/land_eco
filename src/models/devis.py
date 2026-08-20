from dataclasses import dataclass, field
from datetime import date
from uuid import UUID


@dataclass
class Devis:
    id: UUID
    number: str
    client_name: str
    amount: float
    status: str
    created_at: date
    valid_until: date
    prestations: list[str] = field(default_factory=list)
