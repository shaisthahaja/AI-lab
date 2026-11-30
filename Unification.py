
def is_variable(x):
    return x[0].islower()


def substitute(term, subst):
    if isinstance(term, str):
        while term in subst:
            term = subst[term]
        return term
    return tuple(substitute(t, subst) for t in term)


def occurs_check(var, term, subst):
    term = substitute(term, subst)

    if var == term:
        return True

    if isinstance(term, tuple):
        return any(occurs_check(var, t, subst) for t in term)

    return False


def unify(x, y, subst):
    x = substitute(x, subst)
    y = substitute(y, subst)

    if x == y:
        return subst

    if isinstance(x, str) and is_variable(x):
        if occurs_check(x, y, subst):
            return None
        subst[x] = y
        return subst

    if isinstance(y, str) and is_variable(y):
        if occurs_check(y, x, subst):
            return None
        subst[y] = x
        return subst

    if isinstance(x, tuple) and isinstance(y, tuple):
        if len(x) != len(y) or x[0] != y[0]:
            return None

        for a, b in zip(x[1:], y[1:]):
            subst = unify(a, b, subst)
            if subst is None:
                return None

        return subst

    return None


# Convert input expression into tuple
def parse(expr):
    return eval(expr)


# Main program
expr1 = input("Enter first expression: ")
expr2 = input("Enter second expression: ")

x = parse(expr1)
y = parse(expr2)

result = unify(x, y, {})

if result is not None:
    print("Unification Successful!")
    print("MGU:", result)
else:
    print("Unification Failed!")
