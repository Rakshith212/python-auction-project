from art import art

print("Welcome to auctioning system")
print(art)
bids = {}

while True:
    name = input("What is your name? ")
    bid = int(input("What is your bid amount : Rs "))

    bids[name] = bid
    bidder = input("Do you want to place a bid ? : ").lower()
    if bidder == "no":
       break
highest_bid = 0
winner = ""

for bidder in bids:
     if bids[bidder] > highest_bid:
         highest_bid = bids[bidder]
         winner = bidder
print(f"The winner is {winner} with a bid of ${highest_bid}")