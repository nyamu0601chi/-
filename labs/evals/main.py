def evaluate(cases):
    return sum(c["expected"].strip().casefold()==c["actual"].strip().casefold() for c in cases)/len(cases) if cases else 0
if __name__=="__main__":
    assert evaluate([{"expected":"Paris","actual":"paris"}])==1
    print(evaluate([{"expected":"Paris","actual":"London"}]))
