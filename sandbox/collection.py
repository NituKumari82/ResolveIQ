def total(rows):
    return sum(r['amount'] for r in rows if r['status'] == 'paid')
