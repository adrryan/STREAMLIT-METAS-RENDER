import os
import psycopg2
from psycopg2.extras import RealDictCursor
from dotenv import load_dotenv

load_dotenv()

def get_conn():
    return psycopg2.connect(
        host=os.getenv("DB_HOST", "localhost"),
        database=os.getenv("DB_NAME", "metas_db"),
        user=os.getenv("DB_USER", "postgres"),
        password=os.getenv("DB_PASS", "12345"),
        port=int(os.getenv("DB_PORT", 5432)),
        cursor_factory=RealDictCursor
    )

def read_all():
    conn = get_conn()
    df = None
    try:
        import pandas as pd
        df = pd.read_sql("SELECT * FROM tabela_metas ORDER BY colaborador", conn)
    finally:
        conn.close()
    return df

def insert_meta(colaborador, meta, realizado, mes, setor=None):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO tabela_metas (colaborador, meta, realizado, mes, setor) VALUES (%s,%s,%s,%s,%s) RETURNING id",
        (colaborador, meta, realizado, mes, setor)
    )
    new_id = cur.fetchone()['id']
    conn.commit()
    cur.close()
    conn.close()
    return new_id

def update_meta(id, colaborador, meta, realizado, mes, setor=None):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("""
        UPDATE tabela_metas
        SET colaborador=%s, meta=%s, realizado=%s, mes=%s, setor=%s
        WHERE id=%s
    """, (colaborador, meta, realizado, mes, setor, id))
    conn.commit()
    cur.close()
    conn.close()

def delete_meta(id):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("DELETE FROM tabela_metas WHERE id=%s", (id,))
    conn.commit()
    cur.close()
    conn.close()
