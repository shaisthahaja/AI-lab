import itertools,re
def tokenize(s):
    t=re.findall(r"<=>|=>|[~&|()]|[A-Za-z_][A-Za-z0-9_]*",s)
    if "".join(t)!=s.replace(" ",""):raise ValueError("Invalid sentence: "+s)
    return t
class Parser:
    def __init__(self,s):
        self.t=tokenize(s);self.p=0
    def peek(self):
        return self.t[self.p] if self.p<len(self.t) else None
    def eat(self,x=None):
        c=self.peek()
        if x and c!=x:raise ValueError("Expected "+x)
        self.p+=1
        return c
    def parse(self):
        e=self.bicond()
        if self.peek():raise ValueError("Unexpected "+self.peek())
        return e
    def bicond(self):
        l=self.imp()
        while self.peek()=="<=>":
            self.eat();l=("<=>",l,self.imp())
        return l
    def imp(self):
        l=self.disj()
        if self.peek()=="=>":
            self.eat();return("=>",l,self.imp())
        return l
    def disj(self):
        l=self.conj()
        while self.peek()=="|":
            self.eat();l=("|",l,self.conj())
        return l
    def conj(self):
        l=self.neg()
        while self.peek()=="&":
            self.eat();l=("&",l,self.neg())
        return l
    def neg(self):
        if self.peek()=="~":
            self.eat();return("~",self.neg())
        if self.peek()=="(":
            self.eat("(");e=self.bicond();self.eat(")");return e
        return self.eat()
def ev(e,m):
    if isinstance(e,str):return m[e]
    if e[0]=="~":return not ev(e[1],m)
    a,b=ev(e[1],m),ev(e[2],m)
    return {"&":a and b,"|":a or b,"=>":(not a) or b,"<=>":a==b}[e[0]]
def syms(e,s):
    if isinstance(e,str):s.add(e)
    else:
        for x in e[1:]:syms(x,s)
    return s
class KB:
    def __init__(self):
        self.s=[]
    def tell(self,x):
        self.s.append(Parser(x).parse())
    def ask(self,q):
        qt=Parser(q).parse();sy=set()
        for x in self.s:syms(x,sy)
        sy=sorted(syms(qt,sy))
        print(" | ".join(f"{h:^5}" for h in sy+["KB","Query"]))
        ok=True
        for v in itertools.product([True,False],repeat=len(sy)):
            m=dict(zip(sy,v));k=all(ev(x,m) for x in self.s);r=ev(qt,m)
            print(" | ".join(f"{'T' if c else 'F':^5}" for c in list(v)+[k,r]))
            if k and not r:ok=False
        return ok
def run(sents,q):
    kb=KB()
    for x in sents:kb.tell(x)
    print("\nKB:",sents,"\nQuery:",q)
    print("KB entails query" if kb.ask(q) else "KB does not entail query")
n=int(input("Number of sentences: "))
sents=[input(f"Sentence {i+1}: ") for i in range(n)]
run(sents,input("Query: "))
