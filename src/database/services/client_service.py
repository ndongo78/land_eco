from datetime import datetime
from uuid import UUID

from models.client import Client



class ClientService:
    
    def __init__(self, db):
        self.db = db
    
    def list_client(self)->list[Client]:
        cursor = self.db.execute(
            "SELECT id, name, phone, address, created_at FROM clients "
            "ORDER BY created_at DESC"
        )
        return [
            Client(
                id=UUID(row[0]),
                name=row[1],
                phone=row[2],
                adress=row[3],
                created_at=datetime.fromisoformat(row[4]),
            )
            for row in cursor.fetchall()
        ]

    def create_client(self, client: Client) -> None:
        self.db.execute(
            """
            INSERT INTO clients (id, name, phone, address, created_at)
            VALUES (?, ?, ?, ?, ?)
            """,
            (
                str(client.id),
                client.name,
                client.phone,
                client.adress,
                client.created_at.isoformat(),
            ),
        )
        self.db.commit()
