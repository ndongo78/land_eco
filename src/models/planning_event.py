from dataclasses import dataclass
from datetime import date, time


@dataclass
class PlanningEvent:
    title: str
    client: str
    address: str
    day: date
    start_time: time
    end_time: time
    status: str = "Planifiée"
