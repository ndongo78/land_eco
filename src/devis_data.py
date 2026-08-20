from datetime import date, timedelta
from uuid import uuid4

from models.devis import Devis


today = date.today()

devis = [
    Devis(uuid4(), "DEV-2026-001", "Martin Laurent", 2450, "Accepté", today - timedelta(days=12), today + timedelta(days=18)),
    Devis(uuid4(), "DEV-2026-002", "Sophie Leroy", 1280, "Envoyé", today - timedelta(days=6), today + timedelta(days=24)),
    Devis(uuid4(), "DEV-2026-003", "Bernard Durand", 3890, "Brouillon", today - timedelta(days=2), today + timedelta(days=28)),
    Devis(uuid4(), "DEV-2026-004", "Camille Moreau", 960, "Expiré", today - timedelta(days=45), today - timedelta(days=15)),
]
