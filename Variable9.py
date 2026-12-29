#Swap Two Variables Without Directly Assigning New Numbers

def main():
    A = 10
    B = 20

    print("Before Swapping")
    print(A)
    print(B)

    A, B = B, A

    print("After SWapping: ")
    print(A)
    print(B)

if __name__ == "__main__":
    main()