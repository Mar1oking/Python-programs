def main():
    user_prompt = input("What do you want to ask? ")
    answer = get_str(user_prompt)                     
    print(f"The answer to {user_prompt} is {answer}")


def get_int(prompt):
    while True:
        try:
            return int(input(prompt + " "))
        except ValueError:
            ...


def get_str(prompt):
    return input(prompt + " ")                               

main()