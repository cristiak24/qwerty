import numpy as np
import pandas as pd

#1
matr = np.full((7,7), 22)
matr[matr == 22]=15
matr[1:-1, 1:-1]=0
print(matr)
print()

#2
matr2 = np.zeros((7, 7))
matr2[0, :] = 1
matr2[-1, :] = 1
matr2[:, 0] = 1
matr2[:, -1] = 1
np.fill_diagonal(matr2, 88)
matr2[3, 3] = 44
print(matr2)
print()

#3
# df = pd.read_csv('AAPL.csv')
# pmpv = (df['Open'] * df['Volume']).sum() /df['Volume'].sum()
# pmpv = np.round(pmpv,2)
# df['Abatere'] = (df['Open'] - pmpv) / df['Open']
# df.to_csv('AAPLout.csv')
# print(df)
# print()

#4
v = np.random.uniform(0,10,100)
idx = pd.Series(v, index = (f'L_{i+1}' for i in range(len(v))))
pd.set_option('display.max_rows',None)
print(idx)
print()

#5
matr3 = np.random.uniform(0,10,(11,5))
idx2 = pd.DataFrame(matr3, index= (f'L{i+1}' for i in range(matr3.shape[0])), columns=(f'C{i+1}' for i in range(matr3.shape[1])))
print(idx2)
print()

#6

dict = {f'S_{i+1}': np.random.randint(1, 11, 7) for i in range(8)}
df2 = pd.DataFrame(dict)
print(df2)
print()

#7
ix = [f'Ex{i+1}' for i in range(5)]
dict2 = {f'Stud{i+1}': pd.Series(np.random.randint(1, 11, 5), index=ix) for i in range(7)}
df3 = pd.DataFrame(dict2)
print(df3)
print()

#8
s1 = pd.read_csv('series_31.csv')['value']
s2 = pd.read_csv('series_32.csv')['value']
dict3 = {'Col1' : s1 , 'Col2' : s2}
df4 = pd.DataFrame(dict3)
print(df4)
print()

#9
d_mare = {}
for i in range(1, 6):
    d_mic = {}
    for j in range(1, 9):
        d_mic[f'Stud{j}'] = np.random.randint(1, 11, 5)
    d_mare[f'An{i}'] = d_mic

df5 = pd.DataFrame(d_mare)
print(df5)