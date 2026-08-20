from uuid import uuid4

from models.client import Client


clients = [
    Client(id=uuid4(), name="Martin Laurent", phone="06 12 34 56 78", adress="Paris"),
    Client(id=uuid4(), name="Bernard Durand", phone="06 25 48 73 19", adress="Les Mureaux"),
    Client(id=uuid4(), name="Sophie Leroy", phone="07 36 14 82 50", adress="Versailles"),
]
