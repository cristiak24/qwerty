import numpy as np
import pandas as pd

#1
m = np.loadtxt('matrice_32.txt', delimiter=',')
print(m)
print()

#2
v = np.random.uniform(-3, 3, 50)
idx = [f'R_{i+1}' for i in range(50)]
s = pd.Series(v, index=idx)
print(s)
print()

#3
m2 = np.random.uniform(-5, 5, (11, 6))
rix = [f'R{i+1}' for i in range(11)]
cix = [f'V{i+1}' for i in range(6)]
df = pd.DataFrame(m2, index=rix, columns=cix)
print(df)
print()

#4
matr = np.full((7, 7), 9)
matr[:, :] = 0
matr[1:-1, 1:-1] = 1
print(matr)
print()

#5
d = {f'Stud_{i+1}': np.random.randint(1, 11, 5) for i in range(6)}
df2 = pd.DataFrame(d)
print(df2)
print()

#6
s1 = pd.read_csv('Seria_1.csv').iloc[:, 0]
s2 = pd.read_csv('Seria_2.csv').iloc[:, 0]
d2 = {'C_1': s1, 'C_2': s2}
df2 = pd.DataFrame(d2)
print(df2)
print()

#7
df3 = pd.read_csv('NVDA.csv')
rv = (df3['Close'] - df3['Open']) / (df3['High'] - df3['Low'])
df3['RV'] = rv
df3.to_csv('NVDA_RV.csv')
print()

#8
d_mare = {}
for i in range(1, 4):
    d_mic = {f'Stud{j}': np.random.randint(1, 11, 3) for j in range(1, 8)}
    d_mare[f'An_{i}'] = d_mic
df4 = pd.DataFrame(d_mare)
print(df4)

#9
matr = np.ones((7, 7))
matr[0, :] = 444
matr[-1, :] = 444
matr[:, 0] = 444
matr[:, -1] = 444
np.fill_diagonal(matr, 55)
matr[3, 3] = 111
print(matr)