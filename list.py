matrix = [
    [1,2,3],
    [4,5,6],
    [7,8,9]
]
#for i in range(0, 3, 1):
     #for j in range (0, 3, 1): 
  # print(matrix[i][j]) or
s=0      

for i in range (len(matrix)):
     for j in range(len(matrix)):
         s += matrix[i][j]

print('Sum of matrix is ',s)