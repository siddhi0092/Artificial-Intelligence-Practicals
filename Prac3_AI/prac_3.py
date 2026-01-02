from constraint import Problem, AllDifferentConstraint, SomeInSetConstraint, NotInSetConstraint

def solve_nurse_scheduling():
    # 1. Create a Problem instance
    problem = Problem()

    # 2. Define Variables and their Domains
    # Variables are the shifts, and their domains are the nurses who can work them
    nurses = ['Nurse A', 'Nurse B', 'Nurse C']
    shifts = ['Morning', 'Afternoon', 'Night']

    for shift in shifts:
        problem.addVariable(shift, nurses)

    # 3. Add Constraints

    # Constraint 1 & 2: Each shift must have exactly one nurse, and each nurse can work at most one shift.
    # The AllDifferentConstraint ensures that all assigned values (nurses) are unique.
    problem.addConstraint(AllDifferentConstraint(), shifts)

    # Constraint 3: Nurse A cannot work the Night shift.
    problem.addConstraint(lambda nurse: nurse != 'Nurse A', ['Night'])

    # Constraint 4: Nurse B prefers not to work the Morning shift (but can if necessary, so we won't make it a hard constraint here
    # for simplicity, but in a real system, you might model this with preferences/costs).
    # For a hard constraint, it would be:
    # problem.addConstraint(lambda nurse: nurse != 'Nurse B', ['Morning'])
    # Let's add it as a soft constraint later or handle it with cost functions in a more advanced CSP.
    # For now, if we want to enforce it as a hard constraint:
    problem.addConstraint(lambda nurse: nurse != 'Nurse B', ['Morning'])


    # 4. Find Solutions
    solutions = problem.getSolutions()

    # 5. Display Solutions
    if solutions:
        print(f"Found {len(solutions)} solution(s):\n")
        for i, solution in enumerate(solutions):
            print(f"Solution {i+1}:")
            for shift in shifts:
                print(f"  {shift}: {solution[shift]}")
            print("-" * 30)
    else:
        print("No solutions found for the given constraints.")

if __name__ == "__main__":
    solve_nurse_scheduling()
