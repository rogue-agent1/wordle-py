#!/usr/bin/env python3
"""Wordle clone."""
import random,argparse
WORDS=["crane","slate","trace","audio","raise","stare","arise","irate","snare","crate","adore","adobe","flame","grape","shame","blade","brave","chase","dance","eagle"]
def check(guess,answer):
    result=["⬛"]*5;used=[False]*5
    for i in range(5):
        if guess[i]==answer[i]: result[i]="🟩";used[i]=True
    for i in range(5):
        if result[i]=="🟩": continue
        for j in range(5):
            if not used[j] and guess[i]==answer[j]: result[i]="🟨";used[j]=True;break
    return result
def main():
    p=argparse.ArgumentParser();p.add_argument("--answer")
    a=p.parse_args();answer=(a.answer or random.choice(WORDS)).lower()
    for attempt in range(6):
        try: guess=input(f"Guess {attempt+1}/6: ").lower().strip()
        except EOFError: return
        if len(guess)!=5: print("Must be 5 letters");continue
        result=check(guess,answer);print("  "+"".join(result))
        if guess==answer: print(f"🎉 Got it in {attempt+1}!");return
    print(f"Answer was: {answer}")
if __name__=="__main__": main()
