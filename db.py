import os
import psycopg
from datetime import datetime, timedelta, timezone

DATABASE_URL = os.getenv(postgresql://postgres:[YOUR-PASSWORD]@db.qohmwnkpvgibyhjykrsb.supabase.co:5432/postgres)

def get_conn():
    return psycopg.connect(DATABASE_URL)

def init_db():
    with get_conn() as conn:
        with conn.cursor() as cur:
            cur.execute("""
            create table if not exists registros (
              id bigserial primary key,
              user_id bigint not null,
              tipo text not null check (tipo in ('entrada','saida')),
              valor numeric not null,
              descricao text,
              data timestamptz default now()
            )
            """)
        conn.commit()

def add_registro(user_id, tipo, valor, descricao):
    with get_conn() as conn:
        with conn.cursor() as cur:
            cur.execute(
                "insert into registros (user_id, tipo, valor, descricao) values (%s,%s,%s,%s)",
                (user_id, tipo, valor, descricao)
            )
        conn.commit()

def get_registros(user_id, periodo):
    now = datetime.now(timezone.utc)
    if periodo == "dia":
        inicio = now.replace(hour=0, minute=0, second=0, microsecond=0)
    elif periodo == "semana":
        inicio = now - timedelta(days=now.weekday())
    elif periodo == "mes":
        inicio = now.replace(day=1, hour=0, minute=0, second=0, microsecond=0)
    else:
        inicio = now

    with get_conn() as conn:
        with conn.cursor() as cur:
            cur.execute(
                "select tipo, valor, descricao, data from registros where user_id=%s and data >= %s order by data",
                (user_id, inicio)
            )
            return cur.fetchall()
