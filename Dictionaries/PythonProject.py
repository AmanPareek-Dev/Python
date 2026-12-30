# Silent Auction Program
import os #direct access to operting system (we can access files,terminal..etc)
name = input("enter the name of the person")
bid = int(input("enter the amount of the bid"))
Bidders = input("if there are any other bidders say Yes/NO").lower()

def info():
    name = input("enter the name of the person")
    bid = int(input("enter the amount of the bid"))
    Bidders = input("if there are any other bidders say Yes/NO").lower()
    newEntry = {
        "name":name,
        "bid":bid,
        "bidders":Bidders
    }
    return newEntry


Information = [{
    "name":name,
    "bid":bid,
}
]

while Bidders == "yes":
    os.system('cls')
    entry = info()
    Information.append(entry)
    Bidders = entry["bidders"]
maxBid = 0
winner = []
for entry in Information:
    bid = entry["bid"]
    if bid > maxBid:
        maxBid = bid
        winner = entry["name"]
print(f"the winner is {winner} with the highest bid of {maxBid} ")            


    
