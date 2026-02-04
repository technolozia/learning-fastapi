import sqlite3
from typing import Any
from .schemas import ShipmentCreate, ShipmentUpdate


class Database:
    def __init__(self):
        # make connection to db
        self.conn = sqlite3.connect("sqlite.db")
        self.cur = self.conn.cursor()
        self.create_table("shipment")

    def create_table(self, name: str):
        self.cur.execute(
            "CREATE TABLE IF NOT EXISTS (id INTEGER PRIMARY KEY, content TEXT, weight REAL, status TEXT)",
            (name,),
        )

    def create(self, shipment: ShipmentCreate):
        self.cur.execute("select max(id) from shipment")
        result = self.cur.fetchone()
        new_id = result[0] + 1
        self.cur.execute(
            """
        INSERT INTO shipment VALUES (:id, :content, :weight, :status);
        """,
            {"id": new_id, **shipment.model_dump(), "status": "Placed"},
        )
        self.conn.commit()
        return new_id

    def get(self, id: int) -> dict[str, Any] | None:
        self.cur.execute(
            """
        SELECT * from shipment
        where id = ?;
        """,
            (id,),
        )
        self.conn.commit()
        row = self.cur.fetchone()
        return (
            {
                "id": row[0],
                "content": row[1],
                "status": row[2],
                "weight": row[3],
            }
            if row
            else None
        )

    def update(self, shipment: ShipmentUpdate) -> dict[str, Any]:
        self.cur.execute(
            """
        update shipment set status = "Delivered" where id = :id;
        """,
            {"id": id, **shipment.model_dump()},
        )
        self.conn.commit()
        return self.get(id)

    def delete(self, id: int) -> Any:
        self.cur.execute(
            """
        delete from shipment where id = ?;
        """,
            (id,),
        )
        self.conn.commit()
        return {f"Shipment with id {id} is deleted."}

    def close_connection(self):
        self.conn.close()


# update values (1)
# id = 12302
# status = "placed"

# cursor.execute(
#     """
# update shipment set status = ? where id = ?
# """,
#     (status, id),
# )
# connection.commit()

# update values (2)
# id = 12302
# status = "placed"

# cursor.execute(
#     """
# update shipment set status = :status where id = :id
# """,
#     {"status": "in transit", "id": 12302},
# )
# connection.commit()
# connection.close()
