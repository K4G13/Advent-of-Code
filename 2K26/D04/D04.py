import math
barcodes = open("input","r").read().split()

def invoke(func):
    func()
    return func

def min_chunk_size(code:str):
    for size in range(1,len(code)):
        pattern = list(code[:size])
        stop = False
        for row in range(math.ceil(len(code)/size)):
            for col in range(size):
                if row*size+col >= len(code): break
                c = code[row*size+col]
                if pattern[col] == c: continue
                if c=='?': continue
                if pattern[col]=='?':
                    pattern[col] = c
                    continue
                stop = True
                break
            if stop: break
        if not stop: return size
    return len(code)         

@invoke
def silver():
    total = 0
    for code in barcodes:
        total += min_chunk_size(code)  
    print(total)

@invoke
def gold():
    barcode = "".join(barcodes)
    print(min_chunk_size(barcode))
                    
