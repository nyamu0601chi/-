import json
def parse_task(raw):
    obj=json.loads(raw)
    if not isinstance(obj,dict) or set(obj)!={"title","priority"}:
        raise ValueError("invalid fields")
    if not isinstance(obj["title"],str) or not obj["title"].strip() or obj["priority"] not in ("low","medium","high"):
        raise ValueError("invalid task")
    return obj
if __name__=="__main__":
    assert parse_task('{"title":"demo","priority":"low"}')["title"]=="demo"
