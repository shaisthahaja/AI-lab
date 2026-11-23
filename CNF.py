
import re

def tokenize(s):
    return re.findall(r'->|[A-Z]|[()~&|]', s)


def parse(tokens):
    def expression():
        return implication()

    def implication():
        a = disjunction()
        if take('->'):
            return ('|', ('~', a), implication())
        return a

    def disjunction():
        a = conjunction()
        while take('|'):
            a = ('|', a, conjunction())
        return a

    def conjunction():
        a = atom()
        while take('&'):
            a = ('&', a, atom())
        return a

    def atom():
        if take('~'):
            return ('~', atom())
        if take('('):
            a = expression()
            if not take(')'):
                raise ValueError("Missing )")
            return a
        if pos[0] < len(tokens):
            x = tokens[pos[0]]
            pos[0] += 1
            return x
        raise ValueError("Invalid expression")

    def take(x):
        if pos[0] < len(tokens) and tokens[pos[0]] == x:
            pos[0] += 1
            return True
        return False

    pos = [0]
    result = expression()

    if pos[0] != len(tokens):
        raise ValueError("Invalid expression")

    return result


# Remove implications
def remove_implication(x):
    if isinstance(x, str):
        return x
    if x[0] == '~':
        return ('~', remove_implication(x[1]))

    a = remove_implication(x[1])
    b = remove_implication(x[2])

    if x[0] == '|':
        return ('|', a, b)
    if x[0] == '&':
        return ('&', a, b)

    return x


# Convert to NNF
def nnf(x, neg=False):
    if isinstance(x, str):
        return ('~', x) if neg else x

    if x[0] == '~':
        return nnf(x[1], not neg)

    op = x[0]

    if neg:
        op = '&' if op == '|' else '|'

    return (op, nnf(x[1], neg), nnf(x[2], neg))


# Distribute OR over AND
def cnf(x):
    if isinstance(x, str) or x[0] == '~':
        return x

    a = cnf(x[1])
    b = cnf(x[2])

    if x[0] == '&':
        return ('&', a, b)

    if isinstance(a, tuple) and a[0] == '&':
        return ('&', cnf(('|', a[1], b)),
                     cnf(('|', a[2], b)))

    if isinstance(b, tuple) and b[0] == '&':
        return ('&', cnf(('|', a, b[1])),
                     cnf(('|', a, b[2])))

    return ('|', a, b)


def show(x):
    if isinstance(x, str):
        return x
    if x[0] == '~':
        return '~' + show(x[1])
    return '(' + show(x[1]) + x[0] + show(x[2]) + ')'


# Main
s = input("Enter expression: ")

tokens = tokenize(s)
tree = parse(tokens)

# Replace implication before NNF
def implication(x):
    if isinstance(x, str):
        return x
    if x[0] == '~':
        return ('~', implication(x[1]))

    a = implication(x[1])
    b = implication(x[2])

    if x[0] == '->':
        return ('|', ('~', a), b)

    return (x[0], a, b)


tree = implication(tree)
tree = nnf(tree)
tree = cnf(tree)

print("CNF:", show(tree))
