def kiem_tra_nguyen_number(n):
    if n <= 1:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True

number = int(input("Enter the number to check: "))

if kiem_tra_nguyen_number(number):
    print(number, "is a prime number.")
else:
    print(number, "is not a prime number.")
