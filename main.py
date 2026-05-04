# Tournament Scoring System
# DATA STRUCTURES

individuals = []
teams = []
events = []

MAX_INDIVIDUALS = 20
MAX_TEAMS = 4
MAX_TEAM_MEMBERS = 5
MAX_EVENTS = 10

INDIVIDUAL_POINTS = {1: 25, 2: 18, 3: 15, 4: 12, 5: 10,
                     6: 8, 7: 6, 8: 4, 9: 2, 10: 1}

TEAM_POINTS = {1: 5, 2: 3, 3: 2, 4: 1}

# MENU DISPLAY

def show_menu():
    """Display the main menu options."""
    print("—————————————— TOURNAMENT SCORING SYSTEM ——————————————")
    print("1. Add individual participant")
    print("2. Add team")
    print("3. Define an event")
    print("4. Enter event result")
    print("5. View rankings")
    print("6. Clear all data")
    print("7. Exit")
    print("———————————————————————————★———————————————————————————")

# VALIDATIONS

def validations(name):
    name_no_spaces = name.strip().replace(" ", "")

    if len(name_no_spaces) < 3:
        print("Name must have at least 3 letters.")
        return False

    if not name_no_spaces.isalpha():
        print("Name must contain only letters, no numbers or special characters.")
        return False

    return True

# OPTION 1 – ADD INDIVIDUAL PARTICIPANT
def add_individual():
    spots_left = MAX_INDIVIDUALS - len(individuals)
    print(f"Individual spots available: {spots_left}/{MAX_INDIVIDUALS}")

    if len(individuals) >= MAX_INDIVIDUALS:
        print("There is no more space for individual participants.")
        return

    while True:
        name = input("Enter individual participant name: ").strip()
        if validations(name):
            break

    individuals.append({"name": name, "points": 0})
    print(f"Individual participant {name} has been saved.")

# OPTION 2 – ADD TEAM

def add_team():
    spots_left = MAX_TEAMS - len(teams)
    print(f"Team spots available: {spots_left}/{MAX_TEAMS}")

    if len(teams) >= MAX_TEAMS:
        print("There is no more space for another team.")
        return

    while True:
        team_name = input("Enter team name: ").strip()
        if validations(team_name):
            break

    members = []

    while len(members) < MAX_TEAM_MEMBERS:
        member_name = input(
            f"Enter name for team member {len(members) + 1} (or press Enter to stop): "
        ).strip()

        if not member_name:
            if len(members) == 0:
                print("The team must have at least one member.")
                continue
            break

        if validations(member_name):
            members.append(member_name)
            print(f"Team member {member_name} has been saved.")

            if len(members) == MAX_TEAM_MEMBERS:
                print("Team is full.")

    teams.append({"name": team_name, "members": members, "points": 0})
    print(f"Team {team_name} has been saved.")

# OPTION 3 – DEFINE AN EVENT

def define_event():
    spots_left = MAX_EVENTS - len(events)
    print(f"Event spots available: {spots_left}/{MAX_EVENTS}")

    if len(events) >= MAX_EVENTS:
        print(f"Maximum number of events ({MAX_EVENTS}) reached.")
        return

    while True:
        event_name = input("Enter event name: ").strip()
        if validations(event_name):
            break

    valid_categories = {"team event": "Team Event", "individual event": "Individual Event"}
    while True:
        print("Event category options: Team Event | Individual Event")
        category_input = input("Enter event category: ").strip().lower()
        if category_input in valid_categories:
            category = valid_categories[category_input]
            break
        else:
            print("The input needs to be one of the given options")

    valid_types = {"sports": "Sports", "logic": "Logic", "creativity": "Creativity", "educational": "Educational"}
    while True:
        print("Event type options: Sports | Logic | Creativity | Educational")
        event_type_input = input("Enter event type: ").strip().lower()
        if event_type_input in valid_types:
            event_type = valid_types[event_type_input]
            break
        else:
            print("The input needs to be one of the given options")

    events.append({"name": event_name, "category": category, "event_type": event_type})
    print(f"Event details {event_name} has been saved")

# OPTION 4 – ENTER EVENT RESULT

def enter_event_result():
    if not individuals and not teams:
        print("There are no participants registered. Cannot enter results.")
        return

    if not events:
        print("No events have been defined yet.")
        return

    print("\nAvailable events:")
    for i, event in enumerate(events):
        print(f"  {i + 1}. {event['name']} ({event['category'].title()} - {event['event_type'].title()})")

    while True:
        try:
            event_num = int(input("Enter event number: ").strip())
            if 1 <= event_num <= len(events):
                event_index = event_num - 1
                break
            else:
                print("That event does not exist.")
        except ValueError:
            print("Please enter a valid number.")

    selected_event = events[event_index]
    print(f"\nRecording results for: {selected_event['name']}")

    used_positions = set()

    # INDIVIDUAL EVENT 
    if selected_event["category"] == "Individual Event":
        if not individuals:
            print("There are no individual participants.")
            return

        for participant in individuals:
            while True:
                position_input = input(f"Enter finishing position for {participant['name']} (1-20): ").strip()

                if "." in position_input or "," in position_input:
                    print("Position must be a whole number, no decimals allowed.")
                    continue

                try:
                    position = int(position_input)
                    if not (1 <= position <= 20):
                        print("Position must be between 1 and 20.")
                        continue

                    if position in used_positions:
                        print("This position has already been assigned. Try again.")
                        continue

                    used_positions.add(position)
                    break

                except ValueError:
                    print("Please enter a valid integer.")

            earned_points = INDIVIDUAL_POINTS.get(position, 0)
            participant["points"] += earned_points

    # TEAM EVENT 
    elif selected_event["category"] == "Team Event":
        if not teams:
            print("There are no teams registered.")
            return

        for team in teams:
            while True:
                position_input = input(f"Enter finishing position for team {team['name']} (1-4): ").strip()

                if "." in position_input or "," in position_input:
                    print("Position must be a whole number, no decimals allowed.")
                    continue

                try:
                    position = int(position_input)

                    if not (1 <= position <= 4):
                        print("Position must be between 1 and 4.")
                        continue

                    if position in used_positions:
                        print("This position has already been assigned. Try again.")
                        continue

                    used_positions.add(position)
                    break

                except ValueError:
                    print("Please enter a valid integer.")

            earned_points = TEAM_POINTS.get(position, 0)
            team["points"] += earned_points

    print(f"Results for event {selected_event['name']} have been saved.")

# OPTION 5 – VIEW RANKINGS

def view_rankings():
    """Display current rankings for both teams and individuals."""
    print("\n————————————————————— RANKINGS —————————————————————")

    print("\n——————————— Team Rankings ———————————")
    if teams:
        sorted_teams = sorted(teams, key=lambda t: t["points"], reverse=True)
        for rank, team in enumerate(sorted_teams, start=1):
            print(f"  {rank}. {team['name']} – {team['points']} points")
    else:
        print("  No teams registered yet.")

    print("\n———————— Individual Rankings ————————")
    if individuals:
        sorted_individuals = sorted(individuals, key=lambda p: p["points"], reverse=True)
        for rank, participant in enumerate(sorted_individuals, start=1):
            print(f"  {rank}. {participant['name']} – {participant['points']} points")
    else:
        print("  No individual participants registered yet.")

    print("———————————————————————————★———————————————————————————")

# OPTION 6 – CLEAR ALL DATA

def clear_all():
    """Clear all stored data after confirmation."""
    print("\n This will delete ALL participants, teams, and events.")

    while True:
        confirm = input("Are you sure you want to clear all data? (yes/no): ").strip().lower()
        if confirm == "yes":
            individuals.clear()
            teams.clear()
            events.clear()
            print("All data has been cleared successfully.")
            break
        elif confirm == "no":
            print("Clear cancelled. Returning to menu.")
            break
        else:
            print("Please type 'yes' or 'no'.")

# MAIN PROGRAM LOOP

def main():
    """Main program loop: show menu and dispatch to feature functions."""
    print("Welcome to the Tournament Scoring System!")

    while True:
        show_menu()

        user_input = input("Enter your choice (1-7): ").strip()

        if not user_input.isdigit() or not (1 <= int(user_input) <= 7):
            print("Enter a number between 1 to 7 only")
            continue

        choice = int(user_input)

        if choice == 1:
            add_individual()
        elif choice == 2:
            add_team()
        elif choice == 3:
            define_event()
        elif choice == 4:
            enter_event_result()
        elif choice == 5:
            view_rankings()
        elif choice == 6:
            clear_all()
        elif choice == 7:
            while True:
                confirm = input("Are you sure you want to exit? (yes/no): ").strip().lower()
                if confirm == "yes":
                    print("\nGoodbye! Thanks for using the Tournament Scoring System.")
                    return
                elif confirm == "no":
                    print("Returning to menu.")
                    break
                else:
                    print("Please type 'yes' or 'no'.")


# Entry point
if __name__ == "__main__":
    main()