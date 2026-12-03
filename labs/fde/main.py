def transform(rows):
    return [{"customer_id": str(r["id"]), "revenue_cents": round(float(r["revenue"])*100)} for r in rows if r.get("id") is not None]
if __name__ == "__main__":
    result=transform([{"id":1,"revenue":12.5}])
    assert result==[{"customer_id":"1","revenue_cents":1250}]
    print(result)
