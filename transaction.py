
def neft(amount):
    print("\nNEFT Transfer Selected")
    print("Processing time: 1–2 hours")
    print("Transaction charge: ₹2")
    print(f"Amount transferred: ₹{amount}")
    print("NEFT Transfer Successful")
def imps(amount):
    print("\nIMPS Transfer Selected")
    print("Processing time: Instant")
    print("Transaction charge: ₹5")
    print(f"Amount transferred: ₹{amount}")
    print("IMPS Transfer Successful")
def rtgs(amount):
    if amount < 200000:
        print("\nRTGS requires minimum ₹2,00,000")
    else:
        print("\nRTGS Transfer Selected")
        print("Processing time: 30 minutes")
        print("Transaction charge: ₹25")
        print(f"Amount transferred: ₹{amount}")
        print("RTGS Transfer Successful")
print("=== Fund Transfer System ===")
print("1. NEFT")
print("2. IMPS")
print("3. RTGS")
choice = int(input("Choose transfer type (1/2/3): "))
amount = float(input("Enter amount: ₹"))

if choice == 1:
    neft(amount)
elif choice == 2:
    imps(amount)
elif choice == 3:
    rtgs(amount)
else:
    print("Invalid choice")
