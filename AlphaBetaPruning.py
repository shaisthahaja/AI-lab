
def alpha_beta(depth, node, is_max, values, alpha, beta, max_depth):

    if depth == max_depth:
        return values[node]

    if is_max:
        best = float('-inf')

        for i in range(2):
            val = alpha_beta(depth + 1, node * 2 + i,
                             False, values, alpha, beta, max_depth)

            best = max(best, val)
            alpha = max(alpha, best)

            if alpha >= beta:
                print("Pruned remaining branches at node", node)
                break

        return best

    else:
        best = float('inf')

        for i in range(2):
            val = alpha_beta(depth + 1, node * 2 + i,
                             True, values, alpha, beta, max_depth)

            best = min(best, val)
            beta = min(beta, best)

            if alpha >= beta:
                print("Pruned remaining branches at node", node)
                break

        return best


print("ALPHA-BETA PRUNING")

max_depth = int(input("Enter tree depth: "))

if max_depth < 1:
    print("Depth must be at least 1")
else:
    n = 2 ** max_depth

    print("Enter", n, "leaf node values:")
    values = list(map(int, input().split()))

    if len(values) != n:
        print("Please enter exactly", n, "values")
    else:
        result = alpha_beta(0, 0, True, values,
                            float('-inf'), float('inf'), max_depth)

        print("\nLeaf node values:", values)
        print("Optimal value:", result)
