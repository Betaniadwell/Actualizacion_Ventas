import pyodbc
import pandas as pd
import os

def extraer_datos_sql():
    conn_str = (
        'DRIVER={ODBC Driver 17 for SQL Server};'
        'SERVER=jehovamekaddesh;'
        'DATABASE=From_Notebook;'
        'Trusted_Connection=yes;'
    )
    try:
        print("Conectando a SQL Server...")
        conn = pyodbc.connect(conn_str)
        df = pd.read_sql(
            "SELECT producto, categoria, cantidad, marketing, vtas_productos FROM dbo.agrup_prod_vtas_mkt",
            conn
        )
        conn.close()
        print(f"  {len(df)} registros extraídos.")
        return df
    except Exception as e:
        print(f"[ERROR] SQL: {e}")
        return None

def guardar_csv(df):
    os.makedirs("data", exist_ok=True)
    df.to_csv("data/ventas.csv", index=False)
    print("CSV guardado en data/ventas.csv")

if __name__ == "__main__":
    df = extraer_datos_sql()
    if df is not None:
        guardar_csv(df)
        print("Listo.")