def divide_by_5(binary_num):
    decimal_num = int(binary_num, 2)
    return decimal_num % 5 == 0

binary_number_string = input("Enter binary number string (separated by commas): ")
binary_list = binary_number_string.split(',')
numbers_divisible_by_5 = [num for num in binary_list if divide_by_5(num)]

if numbers_divisible_by_5:
    print("The binary numbers divisible by 5 are:", ','.join(numbers_divisible_by_5))
else:
    print("There is no binary number divisible by 5 in the entered string.")
