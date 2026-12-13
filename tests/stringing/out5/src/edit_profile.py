import json,sys
f,k,v=sys.argv[1:4]
d=json.load(open(f))
assert k in d, k
d[k]=[v] if isinstance(d[k],list) else v
json.dump(d,open(f,"w"),indent=1)
