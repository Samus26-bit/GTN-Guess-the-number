# Read README.md and HOW_AI_IS_USED.md first!
import random

# ANSI-Escape-Codes as a variable
RED = "\033[91m"
PURPLE = "\033[35m"  
GREEN = "\033[92m"
YELLOW = "\033[93m"
ORANGE = "\033[38;5;214m"
BLUE = "\033[94m"
CYAN = "\033[96m"
BOLD = "\033[1m"
RESET = "\033[0m" # to reset the color
DIFFICULTIES = {
    "very_easy": {"max_number": 3, "attempts": 2, "color": CYAN},
    "easy": {"max_number": 8, "attempts": 4, "color": BLUE},
    "medium": {"max_number": 14, "attempts": 4, "color": GREEN},
    "hard": {"max_number": 25, "attempts": 5, "color": YELLOW},
    "very_hard": {"max_number": 40, "attempts": 2, "color": RED},
    "impossible": {"max_number": 95, "attempts": 2, "color": PURPLE}
}
player = {
    "wins": 0,
    "losses": 0,
    "current_streak": 0,
    "highscore": 0
}
difficulty = "medium"
max_number = 14
attempts = 4
difficulty_color = GREEN
wins = 0
losses = 0
current_streak = 0
highscore = 0
unsaved_changes = False
FIRST_WIN_DESCRIPTION = "Win your first game"
WIN_10_DESCRIPTION = "Win 10 games"
WIN_50_DESCRIPTION = "Win 50 games"
STREAK_5_DESCRIPTION = "Win 5 games in a row"
first_win = False
win_10 = False
win_50 = False
streak_5 = False
DEBUG = True

def calculate_statistics():
    global wl_ratio
    global winrate

    if losses == 0:
        wl_ratio = float(player["wins"])
    else:
        wl_ratio = round(player["wins"] / losses, 2) # calculates win/loss ratio and rounds it up to two decimal places
    
    if (player["wins"] + losses) == 0:
        winrate = 0.0  # set the winrate 0 if the user hasn't played before 
    else:
        winrate = round((player["wins"] / (player["wins"] + losses)) * 100, 1) # calculates % and rounds it up to two decimal places

def save_game():
    calculate_statistics()
    with open("save_file.txt", "w") as file:
        file.write(str(player["wins"]) + "\n")
        file.write(str(losses) + "\n")
        file.write(str(current_streak) + "\n")
        file.write(str(highscore) + "\n")
        file.write(difficulty + "\n") # "str" isn't needed here since difficulty is already a string
        # Achievement variables
        file.write(str(first_win) + "\n")
        file.write(str(win_10) + "\n")
        file.write(str(win_50) + "\n")
        file.write(str(streak_5) + "\n")

def load_game():
    global losses, highscore, current_streak, difficulty, difficulty_color, max_number, attempts, first_win, win_10, win_50, streak_5
    try:
        with open("save_file.txt", "r") as file:
            data = file.readlines()
    
            player["wins"] = int(data[0].strip())
            losses = int(data[1].strip())
            current_streak = int(data[2].strip())
            highscore = int(data[3].strip())
            difficulty = data[4].strip()
            # Achievements
            first_win = data[5].strip() == "True"
            win_10 = data[6].strip() == "True"
            win_50 = data[7].strip() == "True"
            streak_5 = data[8].strip() == "True"

            if difficulty == "very_easy":
                difficulty_color, max_number, attempts = CYAN, 3, 2
            elif difficulty == "easy":
                difficulty_color, max_number, attempts = BLUE, 8, 4
            elif difficulty == "medium":
                difficulty_color, max_number, attempts = GREEN, 14, 4
            elif difficulty == "hard":
                difficulty_color, max_number, attempts = YELLOW, 25, 5
            elif difficulty == "very_hard":
                difficulty_color, max_number, attempts = RED, 40, 2
            elif difficulty == "impossible":
                difficulty_color, max_number, attempts = PURPLE, 95, 2

    except (FileNotFoundError, IndexError, ValueError):
        print(f"{RED}No save file found.{RESET}")
        pass

def credits_menu():
    while True:
        print() # create distance from whatever is before
        print("          === CREDITS ===     ")
        show_credits()
        back = input("Type 'menu' to return to Main Menu: ").strip().lower()
        if back == "menu":
            break

def unlock_achievements():
    global first_win
    global win_10
    global win_50
    global streak_5
    if player["wins"] >= 1 and not first_win:
        first_win = True

        print()
        print("=================================")
        print(f"{YELLOW}🏆 ACHIEVEMENT UNLOCKED!{RESET}")
        print(f"{GREEN}First Win{RESET}")
        print("=================================")
        print()

    if player["wins"] >= 10 and not win_10:
        win_10 = True

        print()
        print("=================================")
        print(f"{YELLOW}🏆 ACHIEVEMENT UNLOCKED!{RESET}")
        print(f"{GREEN}Win 10 Games{RESET}")
        print("=================================")
        print()

    if player["wins"] >= 50 and not win_50:
        win_50 = True

        print()
        print("=================================")
        print(f"{YELLOW}🏆 ACHIEVEMENT UNLOCKED!{RESET}")
        print(f"{GREEN}Win 50 Games{RESET}")
        print("=================================")
        print()
    if current_streak >= 5 and not streak_5:
        streak_5 = True

        print()
        print("=================================")
        print(f"{YELLOW}🏆 ACHIEVEMENT UNLOCKED!{RESET}")
        print(f"{GREEN}5 Win Streak{RESET}")
        print("=================================")
        print()

def show_achievements():
    global current_streak
    print("Achievements unlocked: \n")
    if first_win:
        print("🏆 First Win")
        print(FIRST_WIN_DESCRIPTION)
        print()
    else:
        print("🔒 First Win")
        print("  " + FIRST_WIN_DESCRIPTION)
        print()
    if win_10:
        print("🏆 Win 10 Games")
        print("  " + WIN_10_DESCRIPTION)
        print()
    else:
        print("🔒 Win 10 Games")
        print("  " + WIN_10_DESCRIPTION)
        print()
    if win_50:
        print("🏆 Win 50 Games")
        print("  " + WIN_50_DESCRIPTION)
        print()
    else:
        print("🔒 Win 50 Games")
        print("  " + WIN_50_DESCRIPTION)
        print()
    if streak_5:
        print("🏆 5 Win Streak")
        print("  " + STREAK_5_DESCRIPTION)
        print()
    else:
        print("🔒 5 Win Streak")
        print("  " + STREAK_5_DESCRIPTION)
        print()

def play_game():
    global current_streak
    global highscore
    global losses
    global unsaved_changes
    while True:  # game loop
            print()
            show_difficulty()
            number = random.randint(1, max_number)
            # guessing loop
            for i in range(attempts):
                print(f"\n--- Attempt {i + 1} of {attempts} ---")
                # input validation loop
                while True:
                    guess_input = input(f"Guess the number between 1 and {max_number}: ").strip()
                    if guess_input.isdigit():
                        guess = int(guess_input)

                        if 1 <= guess <= max_number:
                            break
                        else:
                            print(f"{RED}Number must be between 1 and {max_number}.{RESET}")

                    else:
                        print(f"{RED}Enter a valid number.{RESET}")
                # game logic
                if guess == number:
                    print(f"{GREEN}Correct!{RESET}")
                    player["wins"] += 1
                    current_streak += 1
                    unsaved_changes = True
                    unlock_achievements()
                    if current_streak > highscore:
                        highscore = current_streak
                    break
                else:
                    print(f"{RED}Wrong!{RESET}")
                    if guess < number:
                        print("(Too Low)")
                    else:
                        print("(Too High)")
                    print(f"{attempts - i - 1} Attempts left.")
            else:
                print(f"{RED}You lost!{RESET} The number was", number)
                losses += 1
                current_streak = 0
                unsaved_changes = True
                unlock_achievements()
            # play again
            again = input("Do you want to try again? (yes/no): ").strip().lower()
            if again != "yes":
                print(f"{YELLOW}Returning to Main Menu...{RESET}\n")
                print(f"{YELLOW}Changes not saved yet. Use 'Save' in Main Menu if you want to save the game{RESET}")

                print() # create distance
                break

def show_statistics():

    calculate_statistics()

    print(
    f"Games Played: {player['wins'] + losses}\n"
    f"{GREEN}Wins: {player['wins']}{RESET} | "
    f"{RED}Losses: {losses}{RESET}\n"
    "W/L Ratio:", wl_ratio,
    f"\nWinrate: {winrate}%\n"
    f"Win Streak: {current_streak}\n"
    f"Highscore: {highscore}"
    )
    print() # create distance

def show_difficulty():
    current_difficulty = DIFFICULTIES[difficulty]

    color = current_difficulty["color"]

    print(
        f"Current difficulty: {color}{difficulty.replace('_', ' ')}{RESET}\n"
        f"Range: 1-{current_difficulty['max_number']}\n"
        f"Attempts: {current_difficulty['attempts']}\n"
        f"Unsaved Changes: {unsaved_changes}\n"
    )
def debug_menu():
    global losses, current_streak, highscore, first_win, win_10, win_50, streak_5, unsaved_changes
    while True:
        print("\n=== DEBUG MENU ===")
        command = input("Command: ").strip().lower()

        if command == "menu":
            break

        elif command == "wins":
            player["wins"] += 1
            unlock_achievements()
            print("+1 Win")

        elif command == "losses":
            losses += 1
            print("+1 Loss")

        elif command == "streak":
            current_streak += 1
            unlock_achievements()
            print("+1 Streak")

        elif command == "highscore":
            highscore += 1
            print("+1 Highscore")

        elif command == "stats":
            show_statistics()

        elif command == "vars":
            print(f"""
            wins = {player['wins']}
            losses = {losses}
            current_streak = {current_streak}
            highscore = {highscore}
            difficulty = {difficulty}
            unsaved_changes = {unsaved_changes}
            """)
        
        elif command == "reset":
            player["wins"] = 0
            losses = 0
            current_streak = 0
            highscore = 0
            unsaved_changes = True

            first_win = False
            win_10 = False
            win_50 = False
            streak_5 = False

            print("Everything reset.")

        else:
            print("Unknown command.")

def show_credits():
    print() # create distance
    print("Made by John Doe")
    print("Release 1.0")
    print() # create distance

def settings_menu():
    global difficulty, max_number, attempts, difficulty_color, unsaved_changes
    
    while True:
        print()
        print("=== SETTINGS ===")
        print()

        difficulty_input = input(f"Choose difficulty ({CYAN}very easy{RESET}/{BLUE}easy{RESET}/{GREEN}medium{RESET}/{YELLOW}hard{RESET}/{RED}very hard{RESET}/{PURPLE}impossible{RESET}): ").strip().lower().replace(" ", "_")

        if difficulty_input == "menu":
            break
        
        elif difficulty_input in DIFFICULTIES:

            difficulty = difficulty_input
            
            current_difficulty = DIFFICULTIES[difficulty]
            max_number = current_difficulty["max_number"]
            attempts = current_difficulty["attempts"]
            difficulty_color = current_difficulty["color"]
            
            difficulty_name = difficulty.capitalize().replace("_", " ")
            
            print()
            print(f"Difficulty set to {difficulty_color}{difficulty_name}{RESET}.")
            print()
            break
                
        else:
            print(f"{RED}Invalid difficulty, please type a valid difficulty.{RESET}")


load_game()

while True:
    print("         === MAIN MENU ===      ")
    print()
    show_statistics()
    show_difficulty()
    if DEBUG:
        print("Debug")

    choice = input(f"({GREEN}Play{RESET}/{BLUE}Settings{RESET}/{PURPLE}Achievements{RESET}/{ORANGE}Credits{RESET}/{RED}Quit{RESET}/{GREEN}Save{RESET}) ").strip().lower()
    
    if choice == "quit":
        print()

        if unsaved_changes:

            while True:
                choice = input(
                    "You didn't save, do you want to? (yes/no): "
                ).strip().lower()

                if choice == "yes":
                    save_game()
                    unsaved_changes = False
                    print(f"{GREEN}Goodbye!{RESET}")
                    break

                elif choice == "no":
                    print(f"{GREEN}Goodbye!{RESET}")
                    break

                else:
                    print(f"{RED}Please enter yes or no.{RESET}")

            break

        else:
            print(f"{GREEN}Goodbye!{RESET}")
            break
             
  
    elif choice == "play":
        play_game()
            
    elif choice == "credits":
        credits_menu()
            
    elif choice == "settings":
        settings_menu()

    elif choice == "achievements":
        show_achievements()

    elif choice == "debug" and DEBUG:
        debug_menu()

    elif choice == "save":
        save_game()
        unsaved_changes = False
        print(f"{GREEN}Game saved{RESET}")
        
    elif choice == "test" and DEBUG: # Debug Option to test out the saving-system 
        try:
            with open("save_file.txt", "r") as file:
                content = file.read()
                print(content)
        except FileNotFoundError:
            print(f"{RED}No save file found.{RESET}")
            pass
