raw_conns = open("example","r").read().split()

def invoke(func):
    func()
    return func

def full_conns(conns):
    d = dict()
    for conn in conns:
        a,nodes = conn.split('-')
        for n in nodes.split(','):
            d.setdefault(int(a), []).append(int(n))
            d.setdefault(int(n), []).append(int(a))
    d = dict(sorted(d.items()))
    for key in d.keys():
        d[key] = sorted(d[key])
    return d
        
@invoke
def silver():
    conns = full_conns(raw_conns)
    while len(conns)>1:
        remove_list = []
        for k in conns.keys():
            if len(conns[k])<=3: remove_list.append(k)
        for rv_k in remove_list:
            del conns[rv_k]
            for k in conns.keys():
                if rv_k in conns[k]: conns[k].remove(rv_k)
    print(list(conns)[0])
