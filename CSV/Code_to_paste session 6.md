# Code to paste into the code box

Question numbers match the row order in the CSV (first question = Q1).

## Q7
*What does this code print?*

```python
fruits = ["apple", "banana", "mango", "kiwi"]
print(fruits[-1])
```

## Q8
*What does this code print?*

```python
fruits = ["apple", "banana", "mango", "kiwi"]
print(fruits[2])
```

## Q9
*What error does this code cause?*

```python
fruits = ["apple", "banana", "mango", "kiwi"]
print(fruits[4])
```

## Q11
*What does this code print?*

```python
nums = [10, 20, 30, 40, 50, 60]
print(nums[1:4])
```

## Q12
*What does this code print?*

```python
nums = [10, 20, 30]
print(nums[::-1])
```

## Q13
*What does this code print?*

```python
nums = [10, 20, 30, 40, 50, 60]
print(nums[-2:])
```

## Q15
*What is printed?*

```python
nums = [10, 20, 30, 40, 50]
nums[1:3] = [21, 31]
print(nums)
```

## Q18
*What is printed?*

```python
fruits = ["apple", "banana"]
fruits.extend(["grapes", "orange"])
print(fruits)
```

## Q19
*What is the difference between a and b after this code?*

```python
a = [1, 2]
a.append([3, 4])

b = [1, 2]
b.extend([3, 4])
```

## Q20
*What is printed?*

```python
nums = [10, 20, 30, 20, 40]
nums.remove(20)
print(nums)
```

## Q22
*What is printed?*

```python
nums = [10, 30, 20, 40]
last = nums.pop()
print(last)
```

## Q24
*What error does the second line cause?*

```python
nums = [1, 2, 3]
nums.remove(10)
```

## Q25
*What does this code print?*

```python
colors = ["red", "green", "blue", "green"]
print(colors.index("blue"))
```

## Q26
*What does this code print?*

```python
colors = ["red", "green", "blue", "green"]
print(colors.count("green"))
```

## Q27
*What does this code print?*

```python
colors = ["red", "green", "blue"]
print("pink" in colors)
```

## Q28
*What is printed?*

```python
nums = [5, 2, 9, 1]
nums.sort(reverse=True)
print(nums)
```

## Q30
*What is printed?*

```python
marks = [72, 85, 60, 91]
print(len(marks), min(marks), max(marks), sum(marks))
```

## Q31
*What is average after this code?*

```python
marks = [72, 85, 60, 91]
average = sum(marks) / len(marks)
print(average)
```

## Q32
*What is printed?*

```python
nums = [3, 1, 2]
result = nums.sort()
print(result)
```

## Q35
*What is printed?*

```python
a = [1, 2, 3]
b = a
b.append(4)
print(a)
```

## Q38
*What is printed?*

```python
squares = []
for n in range(1, 6):
    squares.append(n * n)
print(squares)
```

## Q39
*What is evens after this loop?*

```python
nums = [4, 7, 10, 3, 8]
evens = []
for n in nums:
    if n % 2 == 0:
        evens.append(n)
print(evens)
```

## Q41
*What does this code print?*

```python
matrix = [[1, 2, 3], [4, 5, 6]]
print(matrix[1][2])
```

## Q42
*What is printed?*

```python
matrix = [[1, 2, 3], [4, 5, 6]]
print(matrix[0])
```

## Q43
*What is printed?*

```python
nums = [10, 20, 30, 40, 50]
nums.append(60)
nums.pop(0)
print(len(nums))
```

## Q44
*True or false: this is the correct way to add 5 to nums.*

```python
nums = [1, 2, 3]
nums = nums.append(5)
```

