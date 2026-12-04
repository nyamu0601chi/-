def validate(rows):
    errors=[]
    seen=set()
    for i,row in enumerate(rows):
        key=row.get("id")
        if key is None or key in seen:
            errors.append((i,"missing or duplicate id"))
        else:
            seen.add(key)
    return errors
if __name__=="__main__":
    assert validate([{"id":1},{"id":1}])==[(1,"missing or duplicate id")]
