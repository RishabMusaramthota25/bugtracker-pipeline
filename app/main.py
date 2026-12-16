import os
from contextlib import asynccontextmanager

import mysql.connector
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field


def connect():
    return mysql.connector.connect(
        host=os.getenv("DB_HOST", "127.0.0.1"),
        user=os.getenv("DB_USER", "root"),
        password=os.environ["DB_PASSWORD"],
        database=os.getenv("DB_NAME", "bugs"),
        autocommit=True,
    )


def query(sql, params=()):
    conn = connect()
    try:
        cursor = conn.cursor(dictionary=True)
        cursor.execute(sql, params)
        rows = cursor.fetchall() if cursor.with_rows else []
        return rows, cursor.lastrowid
    finally:
        conn.close()


@asynccontextmanager
async def lifespan(app):
    query(
        "CREATE TABLE IF NOT EXISTS bugs ("
        "id INT AUTO_INCREMENT PRIMARY KEY, "
        "title VARCHAR(200) NOT NULL)"
    )
    yield


app = FastAPI(lifespan=lifespan)


class Bug(BaseModel):
    title: str = Field(min_length=1, max_length=200)


@app.get("/health")
def health():
    try:
        query("SELECT 1")
    except mysql.connector.Error:
        raise HTTPException(status_code=503, detail="database unavailable")
    return {"status": "ok"}


@app.post("/bugs", status_code=201)
def create_bug(bug: Bug):
    _, bug_id = query("INSERT INTO bugs (title) VALUES (%s)", (bug.title,))
    return {"id": bug_id, "title": bug.title}


@app.get("/bugs")
def list_bugs():
    rows, _ = query("SELECT id, title FROM bugs")
    return rows