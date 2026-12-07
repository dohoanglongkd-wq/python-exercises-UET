#  “Chuỗi” trong python là các kí tự được xâu lại với nhau như những hạt trên một chiếc dây chuyền. Chính vì thế “chuỗi” còn được gọi là “xâu”. Một chuỗi gồm các kí tự nằm trong dấu nháy đơn '' hoặc nháy đôi "”.• Mỗi chuỗi (str) là một chuỗi các kí tự trong bảng mã Unicode kể từ Python 3 trở đi (Unicode là một tiêu chuẩn mã hóa kí tự toàn cầu, cho phép biểu diễn hầu hết mọi kí tự trong tất cả các ngôn ngữ trên thế giới, bao gồm cả kí hiệu, biểu tượng, emoji,….). Bạn có thể dùng ord() và chr() để làm việc với mã Unicode.
# Hãy nhập vào một kí tự chữ cái thường ‘a’…’z’, in ra mã Unicode của nó sau đó chuyển nó thành kí tự hoa tương ứng, in kí tự hoa này ra màn hình.

# Viết chương trình sử dụng vòng lặp for để tính tổng các số nguyên từ 1 đến n.
# Đầu vào: Một số nguyên n (1 ≤ n ≤ 1000).
# Đầu ra: Một số nguyên là tổng 1 + 2 + ... + n.

n = int(input())
tong = 0

for i in range (1, n + 1):
  if i >= 1 and i <= 1000:
    tong += i

print(tong)

# def demscs(n):
#   if n == 0:
#     return 0
#   return demscs(n//10)+1

# VIết chương trình nhập vào một số tới khi được một số nguyên dương thì thôi. Kiểm tra số này có phải là số nguyên tố hay không?
# Output: True/False

# Viết chương trình tính giai thừa của một số nguyên n cho trước (n!=1×2×…×n) với 0 < n < 100.

# Viết chương trình nhập vào một số nguyên n và in ra màn hình số chữ số (trừ dấu) của số đó. Không dùng kiểu dữ liệu string.

# Khi Douglas Adam viết cuốn sách, The Hitchhiker’s Guide to the Galaxy, ông ta đã thêm vào đó một vài lời nói đùa, và theo năm tháng nó đã trở nên nổi tiếng hơn cả bản thân cuốn tiểu thuyết: “Câu trả lời cho câu hỏi lớn nhất về sự sống, về vũ trụ và tất cả mọi thứ là 42.” Một vài người cuồng tín đã tốn hàng năm trời, với mọi cố gắng nỗ lực để gán ghép ý nghĩa, biểu trưng cho con số 42 và các “sự cố” liên quan đến nó.
# Với mong muốn hái ra tiền từ sư “ám ảnh” điên rồ này, một cuốn sách mới vừa được xuất bản, 42: Douglas Adams’ Amazingly Accurate Answer to Life, the Universe and Everything. Cuốn sách được phát hành trùng với kỉ niệm 10 năm ngày mất của Adams.
# “Câu trả lời rất đơn giản”, như Adams đã nói, “Chỉ là một trò đùa. Tôi cần một con số, một con số be bé, một con số tầm thường, và tôi đã chọn nó. Hai chữ số, bội của 13, một con số hoàn toàn vô nghĩa đối với mấy tay thầy chùa. Tôi ngồi trên bàn làm việc, ngắm khu vườn và nghĩ rằng số 42 sẽ được việc lắm đây. Tôi gõ nó ra. Và hết.”
# Xuyên suốt lịch sử, các con số được gán cho những ý nghĩa đặc biệt nào đó. Plato gọi việc nghiên cứu các biểu tượng số học” là level cao nhất của tri thức. Trong khi Pythagoras tin rằng các con số đều có linh hồn cũng như sức mạnh kì diệu.
# Trong khi đó, hàng triệu người hâm hộ Hitchhiker cho đến ngày nay vẫn kiên trì giải mã những thứ họ cho rằng đó là những động cơ bí mật của Adams.
# Hãy viết một chương trình nhận vào một số nguyên dương n và một dãy gồm n số nguyên. Nếu n số nguyên đó có số 42 thì in ra màn hình dòng chữ "I′ve found the meaning of life!", ngược lại in ra dòng chữ "It′s a joke!".

# Nhập hai số nguyên dương a, b (a ≤ b). Hãy tính tổng các số nguyên tố trong đoạn [a, b].

# Nhập vào số nguyên dương n (n ≥ 2). Hãy in ra ước số nguyên tố lớn nhất của n.

# Nhập số nguyên dương n. Lặp lại phép toán n = n + reverse(n) cho đến khi n là số đối xứng (palindrome). In ra số bước và giá trị palindrome thu được.

# Nhập vào số nguyên dương n. In ra tất cả các số chính phương ≤ n có các chữ số đôi một khác nhau (in theo thứ tự tăng dần, cùng hàng, cách nhau bởi một dấu cách). Nếu không có, in ra (no number).

# Dãy số Collatz (hay còn gọi là Giả thuyết Collatz) là một trong những bài toán toán học nổi tiếng nhất vì nó cực kỳ dễ hiểu nhưng lại cực kỳ khó giải. Đến nay, dù đã có nhiều nhà toán học lỗi lạc thử sức, nó vẫn chưa được chứng minh hoàn toàn.Dưới đây là cách nó hoạt động và tại sao nó lại thú vị đến vậy.

# Quy luật của dãy số: Dãy Collatz bắt đầu bằng một số nguyên dương bất kỳ n. Các số tiếp theo trong dãy được xác định theo quy tắc đơn giản sau:
# - Nếu n là số chẵn: Số tiếp theo sẽ là n / 2.
# - Nếu n là số lẻ: Số tiếp theo sẽ là 3n + 1.

# Nhập vào số nguyên dương n. Tìm số x trong [1, n] có độ dài dãy Collatz lớn nhất và in ra x cùng độ dài dãy tương ứng (x L). Nếu có nhiều số cùng độ dài, chọn số nhỏ nhất.

# Viết chương trình đếm số lượng ước số chẵn của số nguyên dương n với n < 10^6.  

# Một người có tài khoản tiết kiệm ở ngân hàng và gửi vào X đồng với lãi suất là 0.7% mỗi tháng. Viết chương trình tính số tiền sau N tháng người ấy rút được (cả gốc và lãi, bỏ qua phần lẻ thập phân).

# Hai số nguyên dương tạo thành một cặp số thân thiết khi chúng tuân theo quy luật: Số này bằng tổng tất cả các ước của số kia (trừ chính nó) và ngược lại.
# Ví dụ 220 và 284 là một cặp số thân thiết
# 220 ngoài chính nó ra, nó còn có 11 ước số khác là: 1, 2, 4, 5, 10, 11, 20, 44, 55, 110. Tổng của 11 ước này cho chúng ta 284
# 284 ngoài bản thân nó, còn có 5 ước số khác là: 1, 2, 4, 71, 142. Tổng của chúng vừa đúng bằng 220
# Nhập hai số từ bàn phím và kiểm tra xem chúng có phải là cặp số thân thiết không. Nếu có, in ra màn hình "true", ngược lại, in ra "false".

# Cho hai số m và n là hai số nguyên dương nhập từ bàn phím. Viết chương trình tìm ước chung lớn nhất của hai số m và n.

# "Vừa gà vừa chó,
# Bó lại cho tròn,
# Ba mươi sáu con,
# Một trăm chân chẵn"
# Từ bài toán dân gian trên, mở rộng thành chương trình nhận đầu vào là tổng số con và tổng số chân của gà và chó. Nếu tìm được số phù hợp, in ra số lượng gà và số lượng chó. Ngược lại, in ra "invalid".

  #Nhập vào 3 số nguyên dương a, b, c. Kiểm tra xem a, b, c có cấu thành độ dài cạnh của 1 tam giác được không. Nếu a, b, c cấu tạo thành được một tam giác, in ra "Yes". Ngược lại in ra "No".

a = int(input())
b = int(input())
c = int(input())
if a + b > c and a + c > b and b + c > a:
  print("Yes")
else:
  print ("No")

# Nhập vào hai chuỗi a, b gồm các chữ cái thường. In ra "True" nếu chuỗi a dài hơn chuỗi b. Ngược lại in ra "False".
  
a = input()
b = input()
if a > b:
  print ("True")
else:
  print ("False")

# Nhập vào hai số nguyên a, b. Nếu cả hai số a, b đều âm thì in ra "Yes", ngược lại in ra "No".

a, b = map (int, input().split())
if a < 0 and b < 0:
  print("Yes")
else:
  print("No")

# Nhập vào một số nguyên dương x, bạn hãy kiểm tra xem x là số chẵn hay lẻ. Nếu x là số chẵn, in ra "Even". Nếu x là số lẻ, in ra "Odd".

x = int(input())
if x % 2 == 0:
  print("Even")
else:
  print("Odd")

# Viết chương trình chia một số m cho n, kết quả thu được làm tròn lên.
# Đầu vào: 2 số m và n trên cùng 1 dòng, cách nhau bởi dấu cách.

m, n = map(float, input().split())
m = m / n
if m != 0:
  if m > int (m):
    print (int(m) + 1)
  else:
    print (int(m))

# Viết chương trình chia một số m cho n, kết quả thu được làm tròn xuống.

m, n = map (float, input().split())
if n != 0:
    print (int(m // n))

# Kiểm tra xem một số có phải là lũy thừa của 2 hay không
# Sử dụng các toán tử bitwise để xác định xem một số có phải là lũy thừa của 2 hay không.
# Gợi ý: Đối với lũy thừa của 2, n & (n-1) == 0
n = int(input())
if n > 0 and (n & (n-1)) == 0:
  print ("True")
else:
  print ("False")

#Hoán đổi hai số không sd biến tạm thời
#Sử dụng phép toán XOR bitwise để hoán đổi giá trị của hai biến.

a, b = map(int, input().split())

# Hoán đổi a và b bằng phép toán XOR, không dùng biến tạm
a = a ^ b
b = a ^ b
a = a ^ b

print(a, b)

# Nhập vào một dòng gồm các số nguyên. Hãy loại bỏ phần tử trùng nhưng giữ nguyên thứ tự xuất hiện đầu tiên, rồi in ra list kết quả.
# Yêu cầu in ra đúng dạng list Python, ví dụ [1, 2, 3].
  
# Nhập một dòng số nguyên. In ra list tổng tích lũy (phần tử i là tổng từ đầu tới vị trí i), giữ nguyên thứ tự.
  
# Nhập một tuple số nguyên (một dòng) và số nguyên k (dòng kế). In ra tuple sau khi xoay trái k vị trí. (Giữ nguyên thứ tự tương đối sau xoay; không sắp xếp)

# Nhập một dòng gồm các cặp key:value cách nhau bởi dấu cách. Tạo dictionary ánh xạ mỗi key -> list các value theo thứ tự xuất hiện. Nếu key lặp lại, thêm vào list của key đó..

# Nhập một list số nguyên, In ra dictionary {'positives': ..., 'negatives': ..., 'zeros': ...} (đếm số >0, <0, =0)

# Viết chương trình nhập vào một danh sách các số nguyên, sau đó in ra tổng các số trong list đó.

# Viết chương trình nhập vào một tuple, in ra phần tử đầu, phần tử cuối, và tuple đảo ngược.  

# Viết chương trình nhập vào một list các chuỗi, sau đó đếm số lần xuất hiện của từng chuỗi và lưu vào dictionary.

# Viết chương trình nhập vào hai dictionary. Sau đó gộp lại thành một dictionary mới trong đó nếu một key xuất hiện trong cả hai dict, giá trị sẽ được cộng lại, nếu chỉ có trong một dict thì giữ nguyên. In ra dictionary mới theo thứ tự từ điển tăng dần của key.

# Viết chương trình nhập vào một danh sách các số nguyên, và số nguyên dương k. In ra list gồm các cặp số khác nhau có tổng bằng k. Mỗi cặp là một tuple, hai số trong tuple có thể giống nhau, thứ tự xuất hiện trong danh sách của số thứ nhất nhỏ hơn thứ tự của số thứ hai. Các tuple trong list được sắp xếp theo thứ tự tăng dần của phần tử đầu tiên trong tuple.

# Nhập vào một tuple chứa các số nguyên. Hãy tạo ra hai tuple mới: một chứa tất cả các số chẵn và một chứa tất cả các số lẻ từ tuple ban đầu, giữ nguyên thứ tự tương đối. In ra hai tuple này trên hai dòng riêng biệt.

# Nhập vào một list các số nguyên. Hãy tìm số xuất hiện nhiều lần nhất trong list. Nếu có nhiều số cùng có số lần xuất hiện nhiều nhất, hãy in ra số nhỏ nhất trong số đó.

# Nhập vào một dictionary có value là duy nhất (không trùng nhau). Hãy tạo một dictionary mới bằng cách đảo ngược key và value của dictionary ban đầu. In ra dictionary mới.

# Nhập vào hai dòng, mỗi dòng là một danh sách các số nguyên. Hãy tìm các phần tử chung (giao) của hai danh sách này và in ra một list mới chứa các phần tử chung đó, không trùng lặp.

# Nhập vào một dictionary có key là chuỗi và value là số nguyên, và một số nguyên k ở dòng tiếp theo. Hãy tạo một dictionary mới chỉ chứa các cặp key-value từ dictionary ban đầu mà có value lớn hơn k. In ra dictionary mới.

  