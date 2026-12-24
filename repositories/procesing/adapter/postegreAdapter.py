import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
from repositories.procesing.adapter.databaseAdapter import databaseAdapter

import json
import psycopg

class postgreAdapter(databaseAdapter):
    def __init__(self, table) -> None:
        self.table         = table
        self.connection    = None
        self.disconnection = None
        self.cursor        = None  
        self.config        = None 

    def doConnect(self, **kwargs):
        self.connection = psycopg.connect(**kwargs)
        self.cursor = self.connection.cursor()
    
    def connect(self):
        with open('repositories/data/config.json') as f:
            self.config = json.load(f)
        self.doConnect(**self.config)

    def disconnect(self):
        if self.cursor: self.cursor.close()
        if self.connection: self.connection.close()

    def add(self, data):
        query = f'INSERT INTO {self.table} VALUES {data}'
        self.cursor.execute(query)
        self.connection.commit()

    def drop(self, id):
        query = f'DELETE FROM {self.table} WHERE id = {id}'
        self.cursor.execute(query)
        self.connection.commit()

    def getAll(self):
        query = f'SELECT * FROM {self.table}'
        self.cursor.execute(query)
        return self.cursor.fetchall()

    def getColumn(self, *columns):
        redirected_data_columns = {}

        for column in columns:
            query = f'SELECT {column} FROM {self.table}'
            self.cursor.execute(query)
            data = self.cursor.fetchall()
            redirected_data_columns[column] = data

        return redirected_data_columns

    def getRow(self, *id):
        redirected_data_rows = {}

        for rowId in id:
            query = f'SELECT * FROM {self.table} WHERE id = {rowId}'
            self.cursor.execute(query)
            data = self.cursor.fetchone()
            redirected_data_rows[rowId] = data

        return redirected_data_rows

