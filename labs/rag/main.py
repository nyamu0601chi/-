import re, math
from collections import Counter
def tokens(s): return Counter(re.findall(r"\w+",s.lower()))
def retrieve(query,docs):
    q=tokens(query)
    def score(doc):
        d=tokens(doc)
        return sum(q[k]*d[k] for k in q)/(math.sqrt(sum(v*v for v in d.values())) or 1)
    return sorted(docs,key=score,reverse=True)
if __name__=="__main__":
    assert retrieve("python",["Java runtime","Python language"])[0]=="Python language"
    print(retrieve("python",["Java runtime","Python language"]))
