import re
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
def elim(e):
    if isinstance(e,str):return e
    if e[0]=="~":return("~",elim(e[1]))
    a,b=elim(e[1]),elim(e[2])
    if e[0]=="=>":return("|",("~",a),b)
    if e[0]=="<=>":return("&",("|",("~",a),b),("|",("~",b),a))
    return(e[0],a,b)
def nnf(e):
    if isinstance(e,str):return e
    if e[0]=="~":
        x=e[1]
        if isinstance(x,str):return e
        if x[0]=="~":return nnf(x[1])
        return("|" if x[0]=="&" else "&",nnf(("~",x[1])),nnf(("~",x[2])))
    return(e[0],nnf(e[1]),nnf(e[2]))
def cnf(e):
    if isinstance(e,str):return[frozenset([e])]
    if e[0]=="~":return[frozenset(["~"+e[1]])]
    a,b=cnf(e[1]),cnf(e[2])
    if e[0]=="&":return a+b
    return[x|y for x in a for y in b]
def clauses(s):
    return[c for c in cnf(nnf(elim(s))) if not any(("~"+l) in c for l in c)]
def neg(l):
    return l[1:] if l[0]=="~" else "~"+l
def show(c):
    return " v ".join(sorted(c)) if c else "{} (empty clause)"
def resolve(a,b):
    return[(a-{l})|(b-{neg(l)}) for l in a if neg(l) in b]
def resolution(kb,q):
    cl=[]
    for s in kb:cl+=clauses(Parser(s).parse())
    cl+=clauses(("~",Parser(q).parse()))
    cl=list(dict.fromkeys(cl))
    print("\nClauses (KB + negated query):")
    for i,c in enumerate(cl,1):print(f"{i}. {show(c)}")
    print("\nResolution steps:")
    seen=set(cl);i=0
    while i<len(cl):
        for j in range(i):
            for r in resolve(cl[i],cl[j]):
                if any(("~"+l) in r for l in r) or r in seen:continue
                cl.append(r);seen.add(r)
                print(f"{len(cl)}. {show(r)}   from ({j+1}, {i+1})")
                if not r:
                    print(f"\nEmpty clause derived. Query '{q}' is PROVED.")
                    return True
        i+=1
    print(f"\nNo empty clause. Query '{q}' cannot be proved.")
    return False
n=int(input("Number of sentences: "))
kb=[input(f"Sentence {i+1}: ") for i in range(n)]
resolution(kb,input("Query: "))
