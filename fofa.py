from pulp import *


model = LpProblem("Factory_Problem", LpMinimize)


x = LpVariable('x', lowBound=0)
y = LpVariable('y', lowBound=0)


model += 5*x + 3*y


model += x + y >= 10
model += 2*x + y >= 12


model.solve()


print("Status:", LpStatus[model.status])
print("x =", value(x))
print("y =", value(y))
print("Minimum z =", value(model.objective))