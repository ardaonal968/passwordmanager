import secrets
import string

def generate_password(length):
    # mix of all character types to make it strong
    chars = string.ascii_letters + string.digits + "!@#$%&*?"
    password = ""
    for i in range(length):
        password += secrets.choice(chars)
    return password

def main():
    print("-- Password Generator --")
    
    try:
        length = int(input("How long should the password be? (min 8): "))
        if length < 8:
            print("Too short, setting to 8")
            length = 8
    except ValueError:
        print("Invalid input, using default length 12")
        length = 12

    # generate a few options so the user can pick one they like
    print("\nHere are some suggested passwords:")
    for i in range(3):
        print(f"  {i+1}. {generate_password(length)}")

if __name__ == "__main__":
    main()
