import argparse
import sys

def voting_system():
    candidates = ["Aung Min Khant", "Ralph Lauren", "Shayy"]
    votes = {candidate: 0 for candidate in candidates}
    
    print("Welcome to the Simple Voting System!")
    print(f"Candidates: {', '.join(candidates)}")
    
    while True:
        try:
            name = input("\nEnter your name (or type 'exit' to see results): ").strip()
            if name.lower() == 'exit':
                break
            
            age_input = input("Enter your age: ").strip()
            if not age_input.isdigit():
                print("Invalid input. Age must be a number.")
                continue
                
            age = int(age_input)
            
            if age >= 18:
                print(f"Hello {name}, you are eligible to vote.")
                print("Choose a candidate:")
                for i, candidate in enumerate(candidates, 1):
                    print(f"{i}. {candidate}")
                
                choice_input = input("Enter the number of your choice: ").strip()
                if choice_input.isdigit() and 1 <= int(choice_input) <= len(candidates):
                    chosen_candidate = candidates[int(choice_input) - 1]
                    votes[chosen_candidate] += 1
                    print(f"Thank you, {name}! Your vote for {chosen_candidate} has been recorded.")
                else:
                    print("Invalid choice. Vote not recorded.")
            else:
                print(f"Sorry {name}, you must be at least 18 years old to vote.")
        
        except KeyboardInterrupt:
            break
        except Exception as e:
            print(f"An error occurred: {e}")

    print("\n--- Voting Results ---")
    for candidate, count in votes.items():
        print(f"{candidate}: {count} votes")

if __name__ == "__main__":
    # If arguments are provided, we could implement a non-interactive mode,
    # but for a voting system, interactive input is often more intuitive.
    # For now, we'll run the interactive loop.
    voting_system()
