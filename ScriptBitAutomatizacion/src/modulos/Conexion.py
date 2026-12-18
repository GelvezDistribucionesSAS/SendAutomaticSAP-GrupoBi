"""
Modulo:Conexión 
Se  encargar de realizar la conecció a la base de datos hana
además de contener la función de la llamada de la consulta. 
Se agrega conexion a la DB basa en sql server para poderr hacer extrancion de datos
desde otra base de datos distinta.
"""

#Conexion a la base de datos.
from hdbcli import dbapi
import psycopg2

import os
import dotenv
import pymssql

def connect_to_intranet_SAP():
    """Conexión a la base de datos que contiene SAP (PostgreSQL)"""
    try:
        conn = psycopg2.connect(
            dbname=os.getenv('NAMEDBEASYSAP'),
            user=os.getenv('USERINTRANETEASYSAP'),
            password=os.getenv('PASSWORDINTRANETEASYSAP'),
            host=os.getenv('HOSTINTRANETEASYSAP')
        )
        print("Conexión exitosa a IntranetSAP")
        return conn
    except Exception as e:
        print(f"Error al conectar a IntranetSAP: {e}")
        return None

dotenv.load_dotenv()
def conect():
    conn = dbapi.connect(
    address= os.getenv('SERVER'),
    port='30015',
    user= os.getenv('USERDB'),
    password= os.getenv('PASSWORD')
    )
    print("conectado")
    return conn

#llamado del query
def conexion (Query):
    cursor = connect_to_intranet_SAP().cursor()
    cursor.execute(Query)
    return cursor

#Conexion de datos a de mantis
import pyodbc

def conect_Mantis():
    """
    Conecta a SQL Server 2014 usando ODBC.
    Asegúrate de que tienes instalado el controlador ODBC adecuado (Driver 11, 13 o 17).
    """
    try:
        conn = pyodbc.connect(
            f"DRIVER={{SQL Server Native Client 11.0}};"  # Usa "ODBC Driver 13" o "ODBC Driver 17" si los tienes
            f"SERVER={os.getenv('SERVERMANTIS')};"
            f"DATABASE={os.getenv('DBMANTIS')};"
            f"UID={os.getenv('USERMANTIS')};"
            f"PWD={os.getenv('PASSWORDMANTIS')}",
            autocommit=True
        )
        print("✅ Conexión exitosa a Mantis (SQL Server 2014)")
        return conn
    except pyodbc.Error as e:
        print(f"❌ Error de conexión: {e}")
        return None
    
def conectMantis(query):
    cursor = conect_Mantis().cursor()
    cursor.execute(query)
    return cursor.fetchall()



