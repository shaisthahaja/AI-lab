
# Forward Chaining using Natural Language

facts = []

n = int(input("Enter number of facts: "))

for i in range(n):
    facts.append(input("Enter fact: ").lower().strip())

rules = []

r = int(input("\nEnter number of rules: "))

for i in range(r):
    print("\nRule", i + 1)
    condition = input("IF: ").lower().strip()
    result = input("THEN: ").lower().strip()
    rules.append((condition, result))

goal = input("\nEnter goal: ").lower().strip()

print("\nInitial Facts:", facts)

while True:
    new_fact = False

    for condition, result in rules:
        if condition in facts and result not in facts:
            facts.append(result)
            print("New fact derived:", result)
            new_fact = True

    if goal in facts:
        print("\nGoal reached:", goal)
        break

    if not new_fact:
        print("\nGoal cannot be reached.")
        break
