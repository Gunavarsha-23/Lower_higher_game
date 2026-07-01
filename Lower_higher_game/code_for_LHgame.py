import random
from data_set import data

score=0
result=True
while result:
    
    A=random.choice(data)
    B=random.choice(data)
    while A==B:
        B=random.choice(data)
    print(f"Compare A: {A['name']}, a {A['description']}, from {A['country']}." )
    print(f"Compare B: {B['name']}, a {B['description']}, from {B['country']}." )
    ans=input("Who has more followers? Type 'A' or 'B': ").lower()
    if ans=='a':
        if (A['followers']>B['followers']):
            score += 1
            print("You are right!")
            print(f"Score: {score}")
            print(f"{A['name']} has more followers than {B['name']}.")
            
        else:
            result=False
            print(f"You are wrong! and your score is {score}")
            print(f"{B['name']} has more followers than {A['name']}.")  
            print("Game Over!")
    if ans=='b':
        if (B['followers']>A['followers']):
            score += 1
            print("You are right!")
            print(f"Score: {score}")
            print(f"{B['name']} has more followers than {A['name']}.")  
            
        else:
            result=False
            print(f"You are wrong! and your score is {score}")
            print(f"{A['name']} has more followers than {B['name']}.")
            print("Game Over!")
