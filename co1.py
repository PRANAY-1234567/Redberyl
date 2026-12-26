'''
Nmae - Pranay Vishwanath Jadhao
Email - pranayvjadhao@gmail.com
Paper - Set - 01
Set Code - PY-01
'''


# C01. Aggregate and duplicate order lines



def latest_active(records):
    latest = {}

    for r in records:
        cur = latest.get(r["doc_id"])

        if cur is None or r["version"] > cur["version"]:
            latest[r["doc_id"]] = r

    return [
        (d, r["version"], r["title"])
        for d, r in sorted(latest.items())
        if r["active"]
    ]


old = {"doc_id": "A", "version": 1, "active": True, "title": "Old"}
new = {"doc_id": "A", "version": 2, "active": False, "title": "New"}
b = {"doc_id": "B", "version": 1, "active": True, "title": "Beta"}

assert latest_active([b, new, old]) == [("B", 1, "Beta")]
assert latest_active([old]) == [("A", 1, "Old")]
assert latest_active([]) == []

print("All test cases passed!")
