import random


import random
from difflib import get_close_matches

# === MENU DATA ===
menu = {
    "Shumai": {"flavor": "savory", "spiciness": "low", "price": 5},
    "Har Gow": {"flavor": "savory", "spiciness": "low", "price": 6},
    "Siu Mai": {"flavor": "savory", "spiciness": "medium", "price": 7},
    "Egg Tart": {"flavor": "sweet", "spiciness": "none", "price": 4},
    "Pineapple Bun": {"flavor": "sweet", "spiciness": "none", "price": 3}
}

# === CUSTOMER PROFILE ===
customer_profile = {
    "flavor_preference": None,
    "spiciness_preference": None,
    "budget": None
}

# === WELCOME ===
def welcome_message():
    print("👋 Hello! Welcome to Alvin's DimsumGo!")
    print("Here’s our menu today:")
    for item, info in menu.items():
        print(f" - {item} (${info['price']}) [{info['flavor']}, {info['spiciness']} spice]")
    print("\nLet's find the perfect dimsum for you!\n")

# === GATHER PREFERENCES ===
def gather_preferences():
    print("🧾 Let's personalize your order!")
    customer_profile["flavor_preference"] = input("Do you prefer savory or sweet? ").strip().lower()
    customer_profile["spiciness_preference"] = input("What spiciness level do you like (none/low/medium/high)? ").strip().lower()
    while True:
        try:
            customer_profile["budget"] = float(input("What’s your budget per item (in $)? "))
            break
        except ValueError:
            print("❌ Please enter a valid number for budget.")

# === RECOMMENDATION LOGIC ===
def recommend_items():
    recommendations = []
    for item, details in menu.items():
        if (customer_profile["flavor_preference"] in details["flavor"] and
            customer_profile["spiciness_preference"] in details["spiciness"] and
            details["price"] <= customer_profile["budget"]):
            recommendations.append(item)
    return recommendations

# === TYPO HANDLER ===
def correct_item_name(user_input):
    all_items = list(menu.keys())
    matches = get_close_matches(user_input.title(), all_items, n=1, cutoff=0.5)
    return matches[0] if matches else None

# === ORDER SIMULATION ===
def simulate_order():
    recommendations = recommend_items()
    if recommendations:
        print("\n🥟 Based on your preferences, we recommend:")
        for item in recommendations:
            print(f" - {item}")
        choice = input("\nWould you like to order one of these? (yes/no): ").strip().lower()
        if choice == "yes":
            order_name = input("Please type the item name you’d like to order: ").strip()
            corrected = correct_item_name(order_name)
            if corrected and corrected in recommendations:
                print(f"✅ You ordered: {corrected}! It’ll be ready soon 🍴")
            elif corrected:
                print(f"⚠️ {order_name.title()} isn’t in your recommendations, but we found {corrected}.")
                confirm = input(f"Would you like to order {corrected} instead? (yes/no): ").strip().lower()
                if confirm == "yes":
                    print(f"✅ Order confirmed for {corrected}!")
                else:
                    print("No worries! Maybe next time 😄")
            else:
                print(f"❌ Sorry, '{order_name}' is not on our menu.")
        else:
            print("👍 No problem! You can explore again anytime.")
    else:
        print("😕 We couldn’t find any items matching your preferences. Try adjusting your answers!")

# === MAIN LOOP ===
while True:
    print("\n-----------------------------")
    welcome_message()
    gather_preferences()
    simulate_order()
    again = input("\nWould you like to simulate another session? (yes/no): ").strip().lower()
    if again != "yes":
        print("\n👋 Thank you for visiting Alvin's DimsumGo! Have a delicious day!")
        break