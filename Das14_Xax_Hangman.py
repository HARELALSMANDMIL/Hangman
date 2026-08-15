from Hangmanart import stages, logo, word_list
import random

patahakan_bar = random.choice(word_list)
erkarutyun =len(patahakan_bar)

kyanqer = 6

print(logo)

tareri_qanak = []
for i in range(erkarutyun):
    tareri_qanak.append("_")

print(f"Բառը: {tareri_qanak}")
print(f"Կյանքեր: {kyanqer}")

game_should_contine = True
gushakac_tarer = []

while game_should_contine:
    guess = input("Գուշակիր որևէ տառ՝ ")
    
    if guess in gushakac_tarer:
        print(f"Արդեն գրել ես {guess} տառը")
        continue
    
    gushakac_tarer.append(guess)
    
    chgtnvac_tar = False
    
    for j in range(len(patahakan_bar)):
        if patahakan_bar[j] == guess:
            tareri_qanak[j] = guess
            chgtnvac_tar = True
    
    if not chgtnvac_tar:
        kyanqer -= 1
        print("Սխալ է !!!")
    
    print("Բառը։", end = " ")
    for t in tareri_qanak:
        print(t, end = " ")
    print()
    
    print(f"Կյանքեր։ {kyanqer}")
    print(stages[kyanqer])
    
    if "_" not in tareri_qanak:
        print(f"Հաղթեցիր։ {patahakan_bar}")
        game_should_contine = False
    
    if kyanqer == 0:
        print(f"Պարտվեցիր։ {patahakan_bar}")
        game_should_contine = False