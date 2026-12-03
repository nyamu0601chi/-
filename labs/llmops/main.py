import time,json
def observe(fn,*args):
    start=time.perf_counter()
    try:
        result=fn(*args)
        print(json.dumps({"status":"ok","latency_ms":(time.perf_counter()-start)*1000}))
        return result
    except Exception:
        print(json.dumps({"status":"error","latency_ms":(time.perf_counter()-start)*1000}))
        raise
if __name__=="__main__":
    assert observe(str.upper,"hello")=="HELLO"
