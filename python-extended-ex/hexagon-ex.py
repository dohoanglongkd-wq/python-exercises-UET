#Một "số sao" là một số hình học trung tâm đại diện cho một hình lục giác có tâm (ngôi sao sáu cánh), giống như hình dạng được sử dụng trong trò chơi cờ Trung Quốc.

#Biết công thức tính số sao thứ n: 6*n(n-1) + 1
#Viết chương trình nhận vào một số nguyên dương n và trả về "số sao" thứ n.
#-----------------------------------------------------------------------------------------------------------

#A 'star number' is a centered figurate number that represents a hexagram (six-pointed star), similar to the shape used in Chinese checkers.

#The formula to calculate the nth star number: 6*n*(n-1) + 1
#Write a program that takes a positive integer n and returns the nth 'star number'.

n = int(input())
print(6*n*(n-1) + 1)
