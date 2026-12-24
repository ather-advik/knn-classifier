from __future__ import annotations

import math
def solve(train,labels,query,k):
    if len(train)!=len(labels) or not 1<=k<=len(train): raise ValueError("invalid training data or k")
    if any(len(row)!=len(query) for row in train): raise ValueError("dimension mismatch")
    near=sorted(((sum((a-b)**2 for a,b in zip(row,query)),str(label),label) for row,label in zip(train,labels)))[:k]
    votes={}
    for _,key,label in near: votes[key]=votes.get(key,0)+1
    return min(votes,key=lambda key:(-votes[key],key))
