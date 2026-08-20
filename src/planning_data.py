from datetime import date, time, timedelta

from models.planning_event import PlanningEvent


today = date.today()
monday = today - timedelta(days=today.weekday())

planning_events = [
    PlanningEvent("Entretien du jardin", "Martin Laurent", "Paris", monday, time(9), time(11)),
    PlanningEvent("Taille de haie", "Sophie Leroy", "Versailles", monday + timedelta(days=1), time(14), time(16, 30)),
    PlanningEvent("Pose de gazon", "Bernard Durand", "Les Mureaux", monday + timedelta(days=2), time(8, 30), time(12), "En cours"),
    PlanningEvent("Élagage", "Camille Moreau", "Saint-Germain", monday + timedelta(days=3), time(10), time(12)),
    PlanningEvent("Visite technique", "Julien Petit", "Poissy", monday + timedelta(days=4), time(15), time(16)),
]
