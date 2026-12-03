def quantize(values):
    scale=max((abs(v) for v in values),default=0)/127 or 1
    return [max(-127,min(127,round(v/scale))) for v in values],scale
def infer(weights,scale,inputs):
    return sum(w*x for w,x in zip(weights,inputs))*scale
if __name__=="__main__":
    w,s=quantize([0.5,-1.0])
    assert abs(infer(w,s,[2,1]))<0.02
    print(w,s)
