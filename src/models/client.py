from dataclasses import dataclass, field
from datetime import datetime
from uuid import UUID

@dataclass

class Client:
    id: UUID
    name: str
    phone: str
    adress: str
    created_at: datetime = field(default_factory=datetime.now)
