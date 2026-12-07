a = [11, 4, 7, 6, 9, 2, 13, 8]

# Approach 1: Lọc số chẵn và số lẻ
even = []
odd = []

for i in range(len(a)):
    if a[i] % 2 == 0:
        even.append(a[i])
    else:
        odd.append(a[i])

# Approach 2: Lấy phần tử ở index chẵn
index_even = a[::2]

# Sum of elements at even indices
total = sum(index_even)

# Output
print(even)
print(odd)
print(index_even)
print(total)

a = [12, 5, 8, 3, 10, 7, 8, 12, 8]

# 1. Đếm số chẵn
count = 0

for i in range (len (a)):
       If a[i] % 2 == 0:
            count += 1


# 2. Đếm số lần xuất hiện của 8
count = 0

for i in range (len (a)):
       If a[i] == 8:
            count += 1

# 3. Tìm max
maxi = a[0]
for i in range (len (a)):
       If a[i] > maxi:
            maxi = a[i]

# 4. Tìm min
mini = a[0]
for i in range (len (a)):
        If a[i] < mini:
            mini = a[i]

# 5. Tìm index đầu tiên của 8
a.index (8)
hoặc
for i in range (len (a)):
       If a[i] == 8:
            print(i)
            break

# 6. Tính tổng các số lớn hơn 7
total = 0
for i in range (len (a)):
       If a[i] > 7:
           total += a[i]
print(total)
hoặc
total = sum(a[i] for a[i] in a if a[i] > 7)
print(total)
# List comprehension:
# new_list = [expression for item in iterable if condition]
# [i for i in ... if i % 2 == 0]	                              Index chẵn
# [a[i] for i in ... if i % 2 == 0]	                              Giá trị tại index chẵn
# [a[i] for i in ... if a[i] % 2 == 0]                            Giá trị chẵn
# [i for i in ... if a[i] % 2 == 0]	                              Index của các giá trị chẵn
# b = [x for x in a]                                              Copy


# Search:
# If a[i] in a:                                                   Kiểm tra giá trị có trong danh sách
# for i in range( len(a) ):
#       If a[i] == value:
#           found = True
#           break

# Finding index of a value:
# a.index(value)                                                  Trả về index của value trong danh sách
# for i in range( len(a) ):
#       If a[i] == value:
#           print(i)
#           break

# Frequency counting:
# For i in range( len(a) ):
#       If a[i] == value:
#           count += 1
# a.count(value)                                                  Đếm số lần xuất hiện trong danh sách

# Max & min:
# max(a) & min(a)
# Maximum = a[0]
# For i in range ( 1, len(a) ):
#       if a[i] > maximum:
#           maximum = a[i]

# Copy & Shallow copy:
# copy():                   b = a.copy()
! Cannot copy a = [[1,3],[2,4]] => Use:
# copy.deepcopy()


# Slicing:                  a[start:end:step]
# Reverse by slicing:       b = a[::-1]                           Đảo ngược danh sách tại chỗ (không sắp xếp giảm dần)
# append():                 a.append()                            Thêm phần tử vào cuối danh sách
# pop():                    a.pop()                               Xóa phần tử cuối cùng của danh sách, có thể hiện giá trị vừa xoá
# pop(index):               a.pop(index)                          Xóa phần tử tại index, có thể hiện giá trị vừa xoá
# tuple:                                                          Không thể thay đổi giá trị của phần tử trong tuple
# a[-i]:                                                          Truy cập từ cuối danh sách
# a[i]:                                                           Truy cập từ đầu danh sách
# list():                   list(map(function, iterable))         Tạo list từ các phân từ
# remove:                   a.remove(value)                       Xóa phần tử có giá trị bằng value (xoá thằng xuất hiện đầu tiên)
# sorted():                 sorted(a)                             Sắp xếp danh sách (không thay đổi danh sách gốc)
# set():                    set(a)                                Tạo tập hợp từ danh sách (loại bỏ trùng lặp)
# sort():                   a.sort()                              Sắp xếp danh sách tại chỗ (tăng dần), sửa trực tiếp list
# sort(reverse = True):     a.sort(reverse = True)                Sắp xếp danh sách tại chỗ (tăng dần)
! Never use b = a.sort() => use: b = sorted(a)
# reverse():                a.reverse()                           Đảo ngược danh sách tại chỗ (không sắp xếp giảm dần)
# insert():                 a.insert(index, value)                Thêm phần tử vào danh sách tại index
# len():                    len(a)                                Độ dài của danh sách
# sum():                    sum(a)                                Tổng các phần tử trong danh sách
# max():                    max(a)                                Giá trị lớn nhất trong danh sách
# min():                    min(a)                                Giá trị nhỏ nhất trong danh sách
# sys.exit() & exit()	    Exit()				  Đôi khi một số chương trình không chạy được, những dòng sau không thực thi
			    sys.exit()				  Phải import sys, chạy được ở nhiều chương trình
# *                         *nnumbers                             Giải nén danh sách, [ a, b ] -> a, b
