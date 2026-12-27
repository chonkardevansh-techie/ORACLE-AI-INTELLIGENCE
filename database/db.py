import json
import sqlite3
from contextlib import closing
from datetime import date
from pathlib import Path

PATH = Path(__file__).parent / "oracle.db"


def run(sql, args=()):
    with closing(sqlite3.connect(PATH)) as con, con:
        con.execute("CREATE TABLE IF NOT EXISTS runs(id INTEGER PRIMARY KEY, day TEXT, question TEXT, data TEXT)")
        return con.execute(sql, args).fetchall()


def save(result):
    run("INSERT INTO runs(day, question, data) VALUES(?,?,?)",
        (date.today().isoformat(), result["question"], json.dumps(result)))


def used_today():
    return run("SELECT COUNT(*) FROM runs WHERE day=?", (date.today().isoformat(),))[0][0]


def history():
    return run("SELECT id, question, data FROM runs ORDER BY id DESC LIMIT 15")
