import random

number_people = int(input("Enter the number of friends joining (including you):\n"))

if number_people <= 0:
    print("No one is joining for the party")
else:
    friends_dict = {}

    print("Enter the name of every friend (including you), each on a new line:")
    for _ in range(number_people):
        name = input()
        friends_dict[name] = 0

    total_bill = float(input("Enter the total bill value:\n"))

    lucky_choice = input(
        'Do you want to use the "Who is lucky?" feature? Write Yes/No:\n'
    ).lower()

    if lucky_choice == "yes":
        lucky_one = random.choice(list(friends_dict.keys()))
        print(f"\n{lucky_one} is the lucky one!")

        pay_per_person = round(total_bill / (number_people - 1), 2)

        for name in friends_dict:
            if name == lucky_one:
                friends_dict[name] = 0
            else:
                friends_dict[name] = pay_per_person
    else:
        print("\nNo one is going to be lucky")

        pay_per_person = round(total_bill / number_people, 2)
        for name in friends_dict:
            friends_dict[name] = pay_per_person

    print()
    print(friends_dict)
