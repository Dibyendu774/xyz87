# print(r"Hello\n\tworld")
# print('Hello', end=" ")
# print('World')

# # DataTypes
# print(type(54))
# print(type("54"))
# print(type(54.876))
# print(type(False))

# num = 90 + 90
# print(num)

# name = bool(input("Enter A Name: "))
# print("==" * 20)
# print(f"My Name is {type(name)}")


# n = 10
# if n == 10.0:
#     print('Both Value is Same')
# else:
#     print('Both Value is Different')
    
# num = int(input("Enter a Number:"))
# if num & 1:
#     print('This is Odd')
# else:
#     print('This Is Even')

# name = input('Enter A Name: ')
# print(len(name))

# a = 'xyz'
# x = a.replace('x', 'a')
# print(x)
# print(a)

x = [165,4,65465,4652,4658,4651,4655,4674,654,6547]
print(x[5])
print(x[2:9])
print(max(x))
print(min(x))
x.sort()
print(x[-2])
x.append(78)
print(x)
x.pop()
print(x)
a = x.index(4658)
print(a)
z = x.copy()
print(z)
x.remove(4651)
print(x)
print(sum(x))
x.insert(4, 6544)
print(x)