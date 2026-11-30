def show(b):
    for i in range(0,9,3):print(" "+" | ".join(b[i:i+3]))
    print()
def winner(b):
    for x,y,z in [(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]:
        if b[x]==b[y]==b[z]!=" ":return b[x]
    return "Draw" if " " not in b else None
def minimax(b,ai):
    w=winner(b)
    if w=="O":return 1
    if w=="X":return -1
    if w=="Draw":return 0
    s=[]
    for i in range(9):
        if b[i]==" ":
            b[i]="O" if ai else "X";s.append(minimax(b,not ai));b[i]=" "
    return max(s) if ai else min(s)
def best(b):
    m,v=None,-2
    for i in range(9):
        if b[i]==" ":
            b[i]="O";s=minimax(b,False);b[i]=" "
            if s>v:v,m=s,i
    return m
b=[" "]*9
print("You are X, Computer is O. Positions 1-9.")
show(b)
while not winner(b):
    p=int(input("Enter position (1-9): "))-1
    if p<0 or p>8 or b[p]!=" ":
        print("Invalid move");continue
    b[p]="X";show(b)
    if winner(b):break
    c=best(b);b[c]="O"
    print("Computer chooses",c+1);show(b)
w=winner(b)
print("It's a Draw!" if w=="Draw" else ("You win!" if w=="X" else "Computer wins!"))
