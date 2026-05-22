import argparse
import sys
import json
import base64
import os

import hashlib

VOTE_FILE = "votes.amk"

from typing import List, Dict

def load_votes(candidates: List[str]) -> Dict[str, int]:
    if not os.path.exists(VOTE_FILE):
        return {candidate: 0 for candidate in candidates}
    
    try:
        with open(VOTE_FILE, "rb") as f:
            encoded_data = f.read()
            decoded_data = base64.b64decode(encoded_data).decode('utf-8')
            full_data = json.loads(decoded_data)
            
            # Backward compatibility for old format (just dict)
            if isinstance(full_data, dict) and "votes" not in full_data:
                saved_votes = full_data
            else:
                saved_votes = full_data["votes"]
                checksum = full_data.get("checksum")
                
                # Verify checksum if it exists
                if checksum:
                    actual_checksum = hashlib.sha256(json.dumps(saved_votes, sort_keys=True).encode('utf-8')).hexdigest()
                    if checksum != actual_checksum:
                        print("\n[SECURITY WARNING]: Vote data integrity check failed! Data may have been tampered with.")
            
            # Ensure all current candidates are present
            for candidate in candidates:
                if candidate not in saved_votes:
                    saved_votes[candidate] = 0
            return saved_votes
    except Exception as e:
        print(f"Warning: Could not load existing votes ({e}). Starting fresh.")
        return {candidate: 0 for candidate in candidates}

def save_votes(votes: Dict[str, int]) -> None:
    try:
        data_str = json.dumps(votes, sort_keys=True)
        checksum = hashlib.sha256(data_str.encode('utf-8')).hexdigest()
        full_data = {"votes": votes, "checksum": checksum}
        
        encoded_data = base64.b64encode(json.dumps(full_data).encode('utf-8'))
        with open(VOTE_FILE, "wb") as f:
            f.write(encoded_data)
    except Exception as e:
        print(f"Error saving votes: {e}")

def voting_system() -> None:
    candidates = ["Aung Min Khant", "Ralph Lauren", "Shayy"]
    votes = load_votes(candidates)
    
    print("Welcome to the Persistent Voting System!")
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
                    save_votes(votes)
                    print(f"Thank you, {name}! Your vote for {chosen_candidate} has been recorded.")
                else:
                    print("Invalid choice. Vote not recorded.")
            else:
                print(f"Sorry {name}, you must be at least 18 years old to vote.")
        
        except KeyboardInterrupt:
            break
        except Exception as e:
            print(f"An error occurred: {e}")

    print("\n--- Current Voting Results ---")
    for candidate, count in votes.items():
        print(f"{candidate}: {count} votes")

if __name__ == "__main__":
    voting_system()
