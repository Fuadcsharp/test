import json
import sqlite3
from typing import Any
from contextlib import contextmanager
from app.schemas import ShipmentCreate, ShipmentUpdate

"""
shipments={}

with open("../shipments.json") as json_file:
    data=json.load(json_file)
    for value in data:
        shipments[value["id"]]=value

def save():
    with open("../shipments.json", "w") as json_file:
        json.dump(list(shipments.values()),json_file)"""

class Database:


    def connect_to_db(self):
        self.conn = sqlite3.connect("sqlite3.db",check_same_thread=False)
        self.cur = self.conn.cursor()
    def create_table(self):
        self.cur.execute("""
                       CREATE TABLE IF NOT EXISTS shipment
                       (
                           id
                           INTEGER
                           PRIMARY
                           KEY,
                           content
                           TEXT,
                           weight
                           REAL,
                           status
                           TEXT
                       )
                       """)
    def create(self,shipment:ShipmentCreate)->int:
        self.cur.execute("SELECT id FROM shipment")
        result = self.cur.fetchone()
        new_id = result[0]+1
        self.cur.execute("""
                       INSERT INTO shipment
                       VALUES (:id, :content, :weight, :status)""",
                         {"id":new_id,
                          **shipment.model_dump(),
                          "status":"placed"})



        self.conn.commit()
        return new_id
    def get(self,id:int)->dict[str,Any]|None:
        self.cur.execute("""
                       SELECT *
                       FROM shipment
                       WHERE id = ?
                       """,(id,))
        row = self.cur.fetchall()
        return {
            "id":row[0][0],
            "content":row[0][1],
            "weight":row[0][2],
            "status":row[0][3]
        }if row else None




    def get_latest(self):
        self.cur.execute("""
            SELECT MAX(id) FROM SHIPMENT""")
        last_id=self.cur.fetchone()[0]
        return self.get(last_id)




    def update(self,id:int,shipment:ShipmentUpdate)->dict[str,Any]:
        self.cur.execute("""
                       UPDATE shipment
                       SET status=:status
                       WHERE id = (:id)""", {
            "id":id,
            **shipment.model_dump()})
        self.conn.commit()
        return self.get(id)
    def delete(self,id:int)->int:
        self.cur.execute("""
                       DELETE
                       FROM shipment
                       WHERE id IN (?)""", (id,))
        self.conn.commit()

    def deleteAll(self):
        self.cur.execute("DROP TABLE shipment")
        self.conn.commit()


    def close(self):
        self.conn.close()


#    def __enter__(self):
#        self.connect_to_db()
#        self.create_table()
#        return self
#
#    def __exit__(self, *arg):
#        self.close()


@contextmanager
def managed_db():
    db = Database()
    db.connect_to_db()
    db.create_table()
    yield db
    db.close()


with managed_db() as db:
    db.get(12708)




#print(result)

#cursor.execute("DROP TABLE shipment")


#cursor.execute("""
#UPDATE shipment SET status=?
#               WHERE id IN (?)""",(status, id))




