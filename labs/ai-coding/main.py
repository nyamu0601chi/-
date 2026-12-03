import ast,sys
def review(source):
    tree=ast.parse(source)
    return [{"line":n.lineno,"issue":"Avoid bare except"} for n in ast.walk(tree) if isinstance(n,ast.ExceptHandler) and n.type is None]
if __name__=="__main__":
    from pathlib import Path
    print(review(Path(sys.argv[1]).read_text(encoding="utf-8")))
