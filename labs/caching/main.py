from functools import lru_cache
@lru_cache(maxsize=128)
def normalize(text):
    return " ".join(text.lower().split())
if __name__=="__main__":
    assert normalize(" Hello  World ")=="hello world"
    normalize(" Hello  World ")
    assert normalize.cache_info().hits==1
