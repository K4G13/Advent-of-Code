import re

buttons = open("input","r").read().split()

def invoke(func):
    func()
    return func

class Microwave:

    def __init__(self, buttons:list[str]):
        self.display = 0
        self.butts = buttons
        self.butts_count = len(buttons)

    def show_buttons(self):
        print("buttons_count:",self.butts_count)
        print("buttons:"," ".join(self.butts))

    def show_disaply(self):
        print("disaply:",self.display)

    def reset(self):
        self.display = 0

    def append(self,A:int):
        if self.display==0: self.display = A
        else: self.display = self.display*10 + A

    def multiply(self,A:int):
        self.display *= A

    def divide(self,A:int):
        self.display //= A

    def replace(self,A:int,B:int):
        self.display = int(str(self.display).replace(str(A),str(B)))

    def octal(self):
        self.display = int(oct(self.display)[2:])

    def backspace(self):
        self.display //= 10

    def press(self,butt_idx):
        butt = self.butts[butt_idx]

        # [A]
        if re.fullmatch(r"^\[\d\]$",butt): 
            A = int(re.search(r"\d",butt).group(0))
            self.append(A)

        # [*A]
        if re.fullmatch(r"^\[\*\d\]$",butt): 
            A = int(re.search(r"\d",butt).group(0))
            self.multiply(A)

        # [/A]
        if re.fullmatch(r"^\[\/\d\]$",butt): 
            A = int(re.search(r"\d",butt).group(0))
            self.divide(A)

        # [A->B]        
        if re.fullmatch(r"^\[\d->\d\]$",butt): 
            A = int(re.search(r"^\[(\d)->(\d)\]$",butt).group(1))
            B = int(re.search(r"^\[(\d)->(\d)\]$",butt).group(2))
            self.replace(A,B)

        # [oct]
        if re.fullmatch(r"^\[oct\]$",butt):
            self.octal()

        # [bksp]
        if re.fullmatch(r"^\[bksp\]$",butt):
            self.backspace()

    def press_secure(self,butt_idx):

        buffor = self.display
        self.press(butt_idx)
        if self.display > 9999: self.display = buffor

@invoke
def silver():

    from itertools import product
    m = Microwave(buttons)
    unique = set()

    for combo_length in range(1, 4):
        for combo in product(range(m.butts_count), repeat=combo_length):
            m.reset()
            for idx in combo:
                m.press(idx)
            unique.add(m.display)
    print(sum(unique))

@invoke
def gold():

    m = Microwave(buttons)
    paths = [(0,opt) for opt in range(m.butts_count)]
    seen = set()

    while paths:
        curr = paths.pop()
        if curr in seen: continue
        seen.add(curr)
        d,o = curr
        m.display = d
        m.press_secure(o)
        new_paths = [(m.display,opt) for opt in range(m.butts_count)]
        paths.extend(new_paths)

    unique = set([val for val,_ in seen])
    print(sum(unique))
