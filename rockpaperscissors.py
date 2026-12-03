#rock paper scissors python
import random
ys=0
ms=0
options=["rock","paper","scissors"]
q="yes"
q=input("\033[96mWant to play rock paper scissors?\033[0m\n\033[38;5;245m(say yes to play):\033[0m")
while q.lower()=="yes":
    ans=input("\033[94mRock,paper,scissors shoot\033[0m\n>")
    cc=random.choice(options)
    print(cc)
    if  cc=="rock":
         if ans.lower()=="rock":
             print(f"\033[93mDraw,{ms}-{ys}\033[0m")
         elif ans.lower()=="scissors":
            ms=ms+1
            print(f"\033[91mI won,{ms}-{ys}\033[0m")
         elif ans.lower()=="paper":
            ys=ys+1
            print(f"\033[92mYou win,{ms}-{ys}\033[0m")
    elif  cc=="scissors":
        if ans.lower()=="scissors":
            print(f"\033[93mDraw,{ms}-{ys}\033[0m")
        elif ans.lower()=="paper":
            ms=ms+1
            print(f"\033[91mI won,{ms}-{ys}\033[0m")
        elif ans.lower()=="rock":
            ys=ys+1
            print(f"\033[92mYou win,{ms}-{ys}\033[0m")
    elif  cc=="paper":
        if ans.lower()=="paper":
            print(f"\033[93mDraw,{ms}-{ys}\033[0m")
        elif ans.lower()=="rock":
            ms=ms+1
            print(f"\033[91mI won,{ms}-{ys}\033[0m")
        elif ans.lower()=="scissors":
            ys=ys+1
            print(f"\033[92mYou win,{ms}-{ys}\033[0m")
    else:
        print("\033[93mWrong input\033[0m")
    q=input("\033[96mWant to play again?\033[0m")
print("\033[96mThanks for playing!\033[0m")


