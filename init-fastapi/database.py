import sqlite3
from typing import Any
from .schemas import ShipmentCreate, ShipmentUpdate


class Database:
    def __init__(self):
        # make connection to db
        self.conn = sqlite3.connect("sqlite.db", check_same_thread=False)
        self.cur = self.conn.cursor()
        self.create_table()

    def create_table(self):
        self.cur.execute(
            "CREATE TABLE IF NOT EXISTS shipment (id INTEGER PRIMARY KEY, content TEXT, weight REAL, status TEXT)",
        )

    # inserting data into database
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

    # getting all shipments
    def get_all(self) -> dict[str, Any]:
        self.cur.execute("select * from shipment")
        # self.conn.commit()
        rows = self.cur.fetchall()
        return {
            row[0]: {
                "content": row[1],
                "weight": row[2],
                "destination": row[3],
            }
            for row in rows
        }

    # getting a specific shipment by id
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

    # updating all the shipment data by id
    def update(self, id: int, shipment: ShipmentUpdate) -> dict[str, Any]:
        self.cur.execute(
            """
        update shipment set status = "Delivered" where id = :id;
        """,
            {"id": id, **shipment.model_dump()},
        )
        self.conn.commit()
        return self.get(id)

    # deleting a shipment by id
    def delete(self, id: int) -> Any:
        self.cur.execute(
            """
        delete from shipment where id = ?;
        """,
            (id,),
        )
        self.conn.commit()
        return {f"Shipment with id {id} is deleted."}

    # closing a database connection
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
