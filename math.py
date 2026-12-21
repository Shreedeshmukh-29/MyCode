def math (no):
    return (no%2!=0)

def main():
    data = [1,2,3,4,5,6,7,8,9,10]

    fdata = list (filter(math ,data))

    print("odd:",fdata)

if __name__ == "__main__":
    main()