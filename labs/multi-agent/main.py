def planner(goal): return {"goal":goal,"steps":["collect","review"]}
def worker(plan): return {"goal":plan["goal"],"completed":plan["steps"]}
def reviewer(plan,result): return plan["steps"]==result["completed"]
if __name__=="__main__":
    p=planner("prepare report")
    assert reviewer(p,worker(p))
