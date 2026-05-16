import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import linprog



def graphical_method():

    print("\n========== Graphical Method ==========")

   
    problem_type = input("Enter problem type (max/min): ").lower()

    
    c1 = float(input("Enter coefficient of x: "))
    c2 = float(input("Enter coefficient of y: "))

    
    n = int(input("Enter number of constraints: "))

    A = []
    B = []
    signs = []

   
    for i in range(n):

        print(f"\nConstraint {i+1}")

        a = float(input("Coefficient of x: "))
        b = float(input("Coefficient of y: "))

        sign = input("Enter sign (<= , >= , =): ")

        rhs = float(input("Right-hand side value: "))

        A.append([a, b])
        B.append(rhs)
        signs.append(sign)

    

    A_ub = []
    B_ub = []

    A_eq = []
    B_eq = []

    for i in range(n):

        row = A[i]
        rhs = B[i]
        sign = signs[i]

        if sign == "<=":
            A_ub.append(row)
            B_ub.append(rhs)

        elif sign == ">=":
            A_ub.append([-x for x in row])
            B_ub.append(-rhs)

        elif sign == "=":
            A_eq.append(row)
            B_eq.append(rhs)

    
    c = [c1, c2]

    if problem_type == "max":
        c = [-x for x in c]

    

    result = linprog(
        c,
        A_ub=A_ub if A_ub else None,
        b_ub=B_ub if B_ub else None,
        A_eq=A_eq if A_eq else None,
        b_eq=B_eq if B_eq else None,
        bounds=(0, None),
        method='highs'
    )

    
    x = np.linspace(0, 20, 400)

    plt.figure(figsize=(8,6))

    for i in range(n):

        a = A[i][0]
        b = A[i][1]
        rhs = B[i]

        if b != 0:

            y = (rhs - a*x) / b

            plt.plot(x, y, label=f"Constraint {i+1}")

            if signs[i] == "<=":
                plt.fill_between(x, y, 0, alpha=0.2)

            elif signs[i] == ">=":
                plt.fill_between(x, y, 20, alpha=0.2)



    if result.success:

        x_opt = result.x[0]
        y_opt = result.x[1]

        plt.plot(x_opt, y_opt, 'ro', markersize=10)

        plt.text(
            x_opt,
            y_opt,
            f' Optimal Point ({x_opt:.2f}, {y_opt:.2f})'
        )

    plt.xlim(0, 20)
    plt.ylim(0, 20)

    plt.xlabel("x")
    plt.ylabel("y")

    plt.title(f"Graphical Method ({problem_type.upper()})")

    plt.grid(True)
    plt.legend()

    plt.show()

    



    if result.success:

        print("\n========== Optimal Solution ==========")

        print(f"x = {result.x[0]:.2f}")
        print(f"y = {result.x[1]:.2f}")

        z = abs(result.fun)

        if problem_type == "max":
            print(f"Maximum Z = {z:.2f}")
        else:
            print(f"Minimum Z = {z:.2f}")

    else:
        print("\nNo feasible solution found.")



def simplex_method():

    print("\n========== Simplex Method ==========")

   
    problem_type = input("Enter problem type (max/min): ").lower()

    
    num_vars = int(input("Enter number of variables: "))
    num_constraints = int(input("Enter number of constraints: "))

    

    print("\nEnter coefficients of objective function:")

    c = []

    for i in range(num_vars):

        val = float(input(f"Coefficient of x{i+1}: "))

        if problem_type == "max":
            c.append(-val)
        else:
            c.append(val)

    

    A_ub = []
    B_ub = []

    A_eq = []
    B_eq = []

    for i in range(num_constraints):

        print(f"\nConstraint {i+1}")

        row = []

        for j in range(num_vars):

            val = float(input(f"Coefficient of x{j+1}: "))
            row.append(val)

        sign = input("Enter sign (<= , >= , =): ")

        rhs = float(input("Right-hand side value: "))

        
        if sign == "<=":
            A_ub.append(row)
            B_ub.append(rhs)

        
        elif sign == ">=":
            row = [-x for x in row]
            rhs = -rhs

            A_ub.append(row)
            B_ub.append(rhs)

       
        elif sign == "=":
            A_eq.append(row)
            B_eq.append(rhs)

    
    result = linprog(
        c,
        A_ub=A_ub if A_ub else None,
        b_ub=B_ub if B_ub else None,
        A_eq=A_eq if A_eq else None,
        b_eq=B_eq if B_eq else None,
        bounds=(0, None),
        method='highs'
    )

    


    if result.success:

        print("\n========== Optimal Solution ==========")

        for i in range(num_vars):
            print(f"x{i+1} = {result.x[i]:.2f}")

        z = abs(result.fun)

        if problem_type == "max":
            print(f"Maximum Z = {z:.2f}")
        else:
            print(f"Minimum Z = {z:.2f}")

    else:
        print("\nNo feasible solution found.")




def main():

    print("======================================")
    print("     Linear Programming Solver")
    print("======================================")

    num_vars = int(input("\nEnter number of variables: "))

    if num_vars == 2:
        graphical_method()
    else:
        simplex_method()


main()