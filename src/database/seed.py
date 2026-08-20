from client_data import clients as demo_clients
from database.services.client_service import ClientService


def seed_clients(db):
    service = ClientService(db)
    if service.list_client():
        return

    for client in demo_clients:
        service.create_client(client)
