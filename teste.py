# %%
import random 

choice_number = input("Digite o numero teto do desafio: ")
n_choices = 0 

if choice_number.isdigit():
    choice_number = int(choice_number)
else:
    print("erro: valor informado não é um numero!!🤨🤨")

random_number = random.randint(0, choice_number)

while True:
    answer_user = input("Adivinhe o numero")

    if answer_user.isdigit():
        answer_user = int(answer_user)
    else:
        print("Erro: valor informado nao é um numero")
        continue
    
    n_choices = n_choices + 1

    if answer_user == random_number:
        print("🎉🎉🎉\033[33mAcertou!!\033[0m🎉🎉🎉")
        break

    elif answer_user > random_number:
        print(f"\033[32mChutou alto: \033[0m\033[31m{answer_user}\033[0m 👆🏽")
    
    else:
        print(f"\033[31mChutou baixo: \033[0m\033[32m{answer_user}\033[0m 👎🏽")
    

print(f"\033[36mNº de tentativas:\033[0m\033[33m {str(n_choices)}\033[0m ")

# %%
