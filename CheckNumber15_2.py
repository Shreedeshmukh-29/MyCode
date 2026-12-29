# Write a program which contain one function named as ChkNum() which accept parameter as number, 
# if number us even it shuld display "Even Number" otherwise display "Odd Number" on console

def ChkNum(x):
    
    if (x % 2 == 0):
        print(x,": IS Even Number")
    else:
        print(x,": Is Odd Number")
    

def main():
    A = int(input("Enter the number: "))

    result = ChkNum(A)

    

if __name__ == "__main__":
    main()