from art import logo,vs
print(logo)
from game_data import data
import random

def account_data(account):
    account_name = account["name"]
    account_prof = account["description"]
    account_place = account["country"]
    return f"{account_name}, {account_prof}, from {account_place}"

def check_ans(user_guess,a_followers,b_followers):
    if a_followers > b_followers:
        return user_guess=="a"
    else:
        return user_guess=="b"

score=0
account_b=random.choice(data)
should_continue=True
while should_continue:

    account_a=account_b
    account_b=random.choice(data)
    while account_a == account_b:
        account_b = random.choice(data)

    print(f" Compare A : {account_data(account_a)}.")
    print(vs)
    print(f" Against B : {account_data(account_b)}.")

    guess=input("Who has more followers? 'A' or 'B': ").lower()

    print("\n"*20)
    print(logo)

    a_followers=account_a["follower_count"]
    b_followers=account_b["follower_count"]
    is_correct=check_ans(guess,a_followers,b_followers)

    if is_correct:
        score+=1
        print(f"you are right! current score: {score}")
    else:
        print(f"you are wrong! current score: {score}")
        should_continue=False













