import sys, os

def read_input(path):
    with open(path, 'rb') as f:
        data = f.read()
    # fast parse
    pos = 0
    n = len(data)
    # parse T
    toks = []
    # We'll parse ints lazily using a manual scanner over bytes
    return data

def run(inpath, outpath):
    with open(inpath, 'rb') as f:
        data = f.read()
    out = []
    # tokenizer
    i = 0
    L = len(data)
    # read T
    def next_int():
        nonlocal i
        while i < L and (data[i] < 48 or data[i] > 57) and data[i] != 45:
            i += 1
        s = i
        if data[i] == 45:
            i += 1
        while i < L and 48 <= data[i] <= 57:
            i += 1
        return int(data[s:i])
    T = next_int()
    for _ in range(T):
        n = next_int()
        m = next_int()
        N2 = 2*n
        # adjacency arrays: edge list
        # clause (a or b): implications  -a -> b , -b -> a
        head = [-1]*N2
        ea = [0]*(2*m); eb = [0]*(2*m)  # target, next
        ei = 0
        def lit_idx(v):
            if v > 0:
                return 2*(v-1)
            else:
                return 2*(-v-1)+1
        for _c in range(m):
            a = next_int(); b = next_int()
            ia = lit_idx(-a); ib = lit_idx(b)
            ea[ei] = ib; eb[ei] = head[ia]; head[ia] = ei; ei += 1
            ia = lit_idx(-b); ib = lit_idx(a)
            ea[ei] = ib; eb[ei] = head[ia]; head[ia] = ei; ei += 1
        # iterative Tarjan SCC over 2n nodes
        UNVIS = -1
        index = [0]*N2
        low = [0]*N2
        onstk = bytearray(N2)
        idx = [-1]*N2  # use -1 unvisited
        comp = [-1]*N2
        stk = []
        ncomp = 0
        counter = 0
        for root in range(N2):
            if idx[root] != -1:
                continue
            # iterative DFS
            call_stack = [(root, -2)]  # (node, edge_ptr_to_resume)
            # we manage per-node iterator state via arrays
            iter_ptr = [head[root]]
            node_stack = [root]
            idx[root] = counter; low[root] = counter; counter += 1
            stk.append(root); onstk[root] = 1
            while node_stack:
                v = node_stack[-1]
                e = iter_ptr[-1]
                if e == -1:
                    # finish v
                    node_stack.pop(); iter_ptr.pop()
                    if node_stack:
                        u = node_stack[-1]
                        if low[v] < low[u]:
                            low[u] = low[v]
                    if low[v] == idx[v]:
                        while True:
                            w = stk.pop(); onstk[w] = 0
                            comp[w] = ncomp
                            if w == v: break
                        ncomp += 1
                    continue
                iter_ptr[-1] = eb[e]
                w = ea[e]
                if idx[w] == -1:
                    idx[w] = counter; low[w] = counter; counter += 1
                    stk.append(w); onstk[w] = 1
                    node_stack.append(w); iter_ptr.append(head[w])
                elif onstk[w]:
                    if idx[w] < low[v]:
                        low[v] = idx[w]
        sat = True
        for v in range(n):
            if comp[2*v] == comp[2*v+1]:
                sat = False
                break
        out.append(b'SAT' if sat else b'UNSAT')
    with open(outpath, 'wb') as f:
        f.write(b'\n'.join(out) + b'\n')

if __name__ == '__main__':
    indir = os.environ.get('MAKEFUN_INPUT_DIR', '/input')
    outdir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    d = os.listdir(indir) if os.path.isdir(indir) else []
    for fn in sorted(d):
        if fn.endswith('.in'):
            run(os.path.join(indir, fn), os.path.join(outdir, fn[:-3]+'.out'))
