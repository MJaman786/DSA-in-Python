from array import *
import array as arr     # 'arr' is a alise name for array

myArray1 = array('i',[1, 2, 3, 4, 5, 6])        # without using alise name for creating array
myArray2 = arr.array('i',[1, 2, 3, 4, 5, 6])    # creating array using alise name
print(myArray2)                                 # array('i', [1, 2, 3, 4, 5, 6])

arrayLength = len(myArray2)
print(f'length of array: {arrayLength}') # length of array: 6
print('Elements of array: ',end="")      # Elements of array: 1 2 3 4 5 6
for i in range(0, arrayLength):
    print(myArray2[i], end=" ")   

from array import array

myArray = array('i',[1, 2, 3, 4]);
print(myArray) # array('i', [1, 2, 3, 4])

print('- Elements of Array: ',end="")
for i in myArray:
    print(i, end=" ")           # 1 2 3 4
    
print('\n- Elements of Array: ',end="")
for i in range(0, len(myArray)):
    print(myArray[i], end=" ")   # 1 2 3 4

print()
print(f'Element at index {2}: {myArray[2]}')    # Element at index 2: 3
myArray.insert(0,10);   # [10, 1, 2, 3, 4]
myArray.insert(1,102);  # [10, 102, 1, 2, 3, 4, 101]
myArray.append(101)     # [10, 102, 1, 2, 3, 4, 101]
myArray.pop()           # [10, 102, 1, 2, 3, 4] -- pop the last index element pop(_index);
myArray.pop(1)          # [10, 1, 2, 3, 4]      -- pop element at index '1' ie 102
myArray.remove(10)      # [1, 2, 3, 4]          -- removes the element if index is not known

copyArray = array(myArray.typecode, [i for i in myArray ]);
print(copyArray);       # array('i', [10, 102, 1, 2, 3, 4, 101])

# slicing in array [start_index : end_index]
subArray = myArray[0:2];
print(subArray);        # [1, 2] 

print(myArray);


