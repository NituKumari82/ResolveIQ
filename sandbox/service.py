"""Executable sample collection / dialer application. No production access."""
import sqlite3, json, pathlib
from datetime import time
from sandbox.collection import total
ROOT=pathlib.Path(__file__).parent

def read_ledger():
    fixture=json.loads((ROOT/'fixtures.json').read_text())
    with sqlite3.connect(':memory:') as db:
        db.execute('CREATE TABLE transactions(amount INTEGER, status TEXT)')
        db.executemany('INSERT INTO transactions VALUES (?,?)',[(r['amount'],r['status']) for r in fixture['transactions']])
        rows=[dict(zip(('amount','status'),r)) for r in db.execute('SELECT amount,status FROM transactions')]
        expected=db.execute("SELECT COALESCE(SUM(amount),0) FROM transactions WHERE status IN ('paid','settled')").fetchone()[0]
    return rows,expected

def collection_summary():
    rows,_=read_ledger()
    return {'status':200,'total':total(rows)}

def call(local='19:15'):
    cfg=json.loads((ROOT/'fixtures.json').read_text())['call_config']
    allowed=time.fromisoformat(cfg['start'])<=time.fromisoformat(local)<time.fromisoformat(cfg['end'])
    return {'status':200 if allowed else 403,'policy':None if allowed else 'OUTBOUND_WINDOW','local':local,'config':cfg}
