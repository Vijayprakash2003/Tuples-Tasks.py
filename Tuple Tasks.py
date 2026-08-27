Tuple Tasks
1. Count the element
Given a tuple, find how many times a particular element occurs using count()
a) t = (1,2,2,3,2,4,5)
print(t.count(2))

2. Find element index 
Given a tuple, find the index of a specified element using index()
a)t = (1,2,2,3,2,4,5)
print(t.index(2))

3.Find the first and last occurrence
Given a tuple Containing duplicate values, find first and last Occurrence of a given element
a)t = (1, 2, 2, 3)
target = 2

first = -1
last = -1

for i in range(len(t)):
    if t[i] == target:
        if first == -1:
            first = i
        last = i

print("First occurrence:", first)
print("Last occurrence:", last)

4. Find duplicate elements
Given a tuple, identify all elements that appear more than once
t = (1,2,3,2,4,5)
for i in t:
    if t.count(i) > 1:
        print(i, end=" ")

5. Tuple Statistics
Given a tuple of numbers, find the minimum, maximum, sum, and average
a)t = (10,20,30,40,50)
minimum = max(t)
maximum = 0
sum = 0
average = 0
for i in t:
    if i > maximum:
        maximum = i
    if i < minimum:
        minimum = i
    sum += i
    average = 0 + sum / len(t)
print(maximum)
print(minimum)
print(sum)
print(average)

Set Tasks
1. Add elements
Create a set and add  one element using add(). Then add multiple elements using tuple()
a)s = {1,2,3}
s.add(4)
s.update([5,6,7])
print(s)

2. Remove Elements
Create a set and remove elements using both remove() and discard().observe the difference
a)s = {1,2,3,4,5}
s.remove(4)
s.discard(5)
print(s)
both removes elements in the set but when the out of range elements are removing using remove() it showing error but while using discard error is not showing.

3. Union of two sets
Give two sets, find all unique elements using union()
a)s = {1,2,3,4}
s1 = {2,3,4,5}
s2 = s.union(s1)
print(s2)

4. Common Elements
Given two sets, find the common elements using intersection()
a)s = {1,2,3,4}
s1 = {2,3,4,5}
s2 = s.intersection(s1)
print(s2)

5. Difference between sets
Given two sets, find the elements present only in the first set using difference()
s = {1,2,3,4}
s1 = {2,3,4,5}
s2 = s.difference(s1)
print(s2)

6. Symmetric difference
Given two sets, find the elements that are present in either set but not in both using symmetric_different()
a)s = {1,2,3,4}
s1 = {2,3,4,5}
s2 = s.symmetric_difference(s1)
print(s2)

7. subset Check
Check whether one set is a subset of another using issubset()
a)s1 = {1,2}
s2 = {1,2,3,4}
s3 = s1.issubset(s2)
print(s3)

8. superset Check
check whether one set is a superset of another using issuperset()
a)s1 = {1,2}
s2 = {1,2,3,4}
s3 = s1.issuperset(s2)
print(s3)
9. disjoint sets
a)Check whether two sets have no common elements using isdisjoint()
a)s1 = {1,2,3,4}
s2 = {1,2,3,4}
print(s1.isdisjoint(s2))

10. Remove Duplicates from a list
Given a list containing values, Convert it into a set to remove duplicates, then convert it back into list
a)lst = [1,2,3,2,4,5,3]
lst = list(set(lst))
print(lst)

Combined Challenges
1. Student Subjects
Two students have different sets of subjects. Find: ◦ ◦ ◦ ◦ Subjects both students have Subjects only Student 1 has Subjects only Student 2 has All unique subjects
a)student1 = {'maths', 'english', 'science', 'social', 'Physics'}
student2 = {'maths', 'chemistry', 'science', 'social'}
res = student1.intersection(student2)
print(res)
student1 = {'maths', 'english', 'science', 'social', 'Physics'}
student2 = {'maths', 'chemistry', 'science', 'social'}
res = student1.difference(student2)
print(res)
student1 = {'maths', 'english', 'science', 'social', 'Physics'}
student2 = {'maths', 'chemistry', 'science', 'social'}
res = student2.difference(student1)
print(res)
student1 = {'maths', 'english', 'science', 'social', 'Physics'}
student2 = {'maths', 'chemistry', 'science', 'social'}
res = student1.union(student2)
print(res)

2. Common Friends
Given two sets containing friends of two people, find their common friends and friends they don't have in common.
a)person1 = {'Rahul', 'Anu', 'Kiran', 'Vijay'}
person2 = {'Anu', 'Kiran', 'Sneha', 'Priya'}

common = person1.intersection(person2)
not_common = person1.symmetric_difference(person2)

print("Common friends:", common)
print("Friends not in common:", not_common)

3.Unique Numbers
Given a tuple containing duplicate numbers, create a set containing only unique numbers and find the duplicate values.
a)t = (1,2,3,2,4,1,5,3)
s = set(t)
duplicate = set()
for i in t:
    if t.count(i) > 1:
        duplicate.add(i)
print("Unique elements:", s)
print("Duplicate elements:", duplicate)

4. Set Relationship Checker Given two sets, check whether they are: ◦ ◦ ◦ Subsets Supersets Disjoint
a) s1 = {1,2,3}
s2 = {1,2,3,5}
s3 = s1.issubset(s2)
print(s3)
s1 = {1,2,3}
s2 = {1,2,3,5}
s3 = s1.issuperset(s2)
print(s3)
s1 = {1,2,3}
s2 = {1,2,3,5}
s3 = s1.isdisjoint(s2)
print(s3)

5. Shopping List Comparison Given two customers' shopping sets, find: ◦ ◦ ◦ ◦ Items both bought Items only Customer 1 bought Items only Customer 2 bought Total unique items bought by both
a) cust1 = {'soap', "Brush", 'Shampoo', 'Facewash'}
cust2 = {'soap', 'Sunscreen', 'Shampoo', 'serum'}
res = cust1.intersection(cust2)
print(res)
cust1 = {'soap', "Brush", 'Shampoo', 'Facewash'}
cust2 = {'soap', 'Sunscreen', 'Shampoo', 'serum'}
res = cust1.difference(cust2)
print(res)
cust1 = {'soap', "Brush", 'Shampoo', 'Facewash'}
cust2 = {'soap', 'Sunscreen', 'Shampoo', 'serum'}
res = cust2.difference(cust1)
print(res)
cust1 = {'soap', "Brush", 'Shampoo', 'Facewash'}
cust2 = {'soap', 'Sunscreen', 'Shampoo', 'serum'}
res = cust1.union(cust1)
print(res)

