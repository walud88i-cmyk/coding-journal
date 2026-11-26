def ask_yes_no(prompt):
    """Helper to handle y/n inputs cleanly."""
    while True:
        answer = input(prompt + " (y/n): ").strip().lower()
        if answer in ("y", "yes"):
            return True
        elif answer in ("n", "no"):
            return False
        print("⚠️ Please answer 'y' or 'n'.")

def club_bouncer():
    print("\n" + "=" * 40)
    print("          🎉 CLUB BOUNCER 🎉")
    print("=" * 40)

    running = True      
    admitted = 0
    denied = 0

    while running:
        print("\n--- NEXT PERSON ---")
        name = input("Name: ").strip()
        
        # If they just hit enter without typing a name
        if not name:
            name = "Mystery Guest"

        # Handle age safely so the program doesn't crash on typos
        try:
            age = int(input("Age: "))
        except ValueError:
            print("❌ Invalid age entered. Next person please!")
            continue

        # Get boolean answers
        has_id = ask_yes_no("Has ID?")
        is_sober = ask_yes_no("Sober?")
        on_guest_list = ask_yes_no("On guest list?")

        # --- BOOLEAN LOGIC ---
        old_enough = age >= 18
        meets_rules = old_enough and has_id and is_sober
        
        # VIPs must be on the list, sober, and at least 18
        vip_override = on_guest_list and is_sober and old_enough
        
        # Can they enter? (If they meet the rules OR they are a valid VIP)
        can_enter = meets_rules or vip_override

        if can_enter:
            admitted += 1
            print(f"✅ {name}, come on in!")
        else:
            denied += 1
            reasons = []
            if not old_enough:  reasons.append("too young")
            if not has_id:      reasons.append("no ID")
            if not is_sober:    reasons.append("not sober")
            print(f"❌ {name}, denied: {', '.join(reasons)}")

        # Keep looping?
        running = ask_yes_no("Let in another person?")

    print("\n" + "=" * 40)
    print(f"📊 FINAL TALLY: {admitted} Admitted | {denied} Denied")
    print("Club closed. 🌙")

# This line actually STARTS the program!
club_bouncer()