import random

print("1.Always defects\n2.Random\n3.Tit-for-Tat\n4.Grudger")
#input for teh stratrgies 
stratergy1 = int(input("enter startergy one (1-4) :"))
stratergy2 = int(input("enter startergy two (1-4) :"))
total_rounds = int(input("Enter the total number of rounds you want :"))

#Selection function based on the input 
def getchoice(strat):
    if strat == 1:
        return always_cooperate
    elif strat ==2 :
        return random_strategy
    elif strat ==3:
        return tit_for_tat
    elif strat ==4:
        return gruder
    else :
        print("enter valid input")

# Payoff matrix
PAYOFF = {
    ("C", "C"): (3, 3),
    ("C", "D"): (0, 5),
    ("D", "C"): (5, 0),
    ("D", "D"): (1, 1),
}

# --- Strategies ---
def always_cooperate(history_self, history_opp):
    return "C"

def always_defect(history_self, history_opp):
    return "D"

def tit_for_tat(history_self, history_opp):
    # first move cooperate, then copy opponent
    if not history_opp:
        return "C"
    return history_opp[-1]

def random_strategy(history_self, history_opp):
    return random.choice(["C", "D"])

#coopertates until opp defects and defects always after then 
def gruder(history_self,history_opp):
    if "D" in history_opp:
        return "D"
    return "C"

# --- Simulation Runner ---
def play_game(strategyA, strategyB, rounds=50):
    historyA, historyB = [], []
    scoreA, scoreB = 0, 0

    for _ in range(rounds):
        moveA = strategyA(historyA, historyB)
        moveB = strategyB(historyB, historyA)

        historyA.append(moveA)
        historyB.append(moveB)

        payoffA, payoffB = PAYOFF[(moveA, moveB)]
        scoreA += payoffA
        scoreB += payoffB

    return scoreA, scoreB


stratA = getchoice(stratergy1)
stratB = getchoice(stratergy2)

# --- Run Simulation ---
if __name__ == "__main__":
    score1,score2= play_game(stratA,stratB,rounds=total_rounds)
    print("the results are as following :")
    print("Score A:", score1)
    print("Score B:", score2)
