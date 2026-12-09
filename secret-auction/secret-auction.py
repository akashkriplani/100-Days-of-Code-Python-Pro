from utils.clear_console import clear

logo = '''
                         ___________
                         \         /
                          )_______(
                          |"""""""|_.-._,.---------.,_.-._
                          |       | | |               | | ''-.
                          |       |_| |_             _| |_..-'
                          |_______| '-' `'---------'` '-'
                          )"""""""(
                         /_________\\
                       .-------------.
                      /_______________\\
'''

print(logo)

print("Welcome to the Secret Auction Program.")

keep_bidding = True
total_bids = {}

while keep_bidding:
    bidder_name = input("What is your name? ")
    bidder_amount = int(input("What is your bid? $"))
    total_bids[bidder_name] = bidder_amount
    other_bids = input("Are there any other bidders? Type 'yes' or 'no'.\n").lower()

    if other_bids == "no":
        keep_bidding = False
        clear()
        winning_bidder = max(total_bids, key=total_bids.get)
        print(f"The winning bidder is {winning_bidder} with a bid of ${total_bids[winning_bidder]}.")
