# Given an integer N, return the number of digits in N. 
def count_digits(num):
    num_digits = 0
    while num:
        num_digits += 1
        num //= 10
    return num_digits

def main():
    inputs = [10,20,30,1223,1233,8934,709123]
    outputs = list(map(count_digits, inputs))
    print(outputs)
    
if __name__ == "__main__":
    main()
