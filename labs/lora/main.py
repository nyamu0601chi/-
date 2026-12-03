import torch
from torch import nn
class LoRALinear(nn.Module):
    def __init__(self,base,rank=2):
        super().__init__()
        self.base=base.requires_grad_(False)
        self.a=nn.Parameter(torch.randn(rank,base.in_features)*0.01)
        self.b=nn.Parameter(torch.zeros(base.out_features,rank))
    def forward(self,x):
        return self.base(x)+(x@self.a.T)@self.b.T
if __name__=="__main__":
    layer=LoRALinear(nn.Linear(4,3))
    opt=torch.optim.Adam([layer.a,layer.b],lr=.01)
    x=torch.randn(8,4)
    for _ in range(10):
        opt.zero_grad()
        loss=layer(x).square().mean()
        loss.backward()
        opt.step()
    print(loss.item())
