def search(question, docs):
    terms=set(question.lower().split())
    return sorted(docs,key=lambda d:len(terms & set(d.lower().split())),reverse=True)
def run(question,docs):
    for query in (question, question.replace("?","")):
        hits=search(query,docs)
        if hits and set(query.lower().split()) & set(hits[0].lower().split()):
            return {"evidence":hits[0],"query":query}
    return {"evidence":None}
if __name__=="__main__":
    assert run("python?",["python language"])["evidence"]=="python language"
