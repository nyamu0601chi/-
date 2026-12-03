import operator
TOOLS={"add":operator.add,"multiply":operator.mul}
def execute(plan):
    results=[]
    for step in plan:
        results.append(TOOLS[step["tool"]](*step["args"]))
    return results
if __name__=="__main__":
    assert execute([{"tool":"add","args":[2,3]}])==[5]
    print(execute([{"tool":"multiply","args":[4,5]}]))
