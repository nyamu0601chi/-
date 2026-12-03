def run(value,steps):
    for step in steps: value=step(value)
    return value
if __name__=="__main__":
    assert run(2,[lambda x:x+3,lambda x:x*2])==10
    print(run(2,[lambda x:x+3,lambda x:x*2]))
