import sys
import os
import time
from vigenere import encrypt_vigenere
from lcg import generate_otp
from strength import check_password_strength

PASSWORD_FILE = "passwords.txt"

def save_password(service, encrypted_password):
    with open(PASSWORD_FILE, "a") as f:
        f.write(f"{service} | {encrypted_password}\n")
    print(f"Success: Password for '{service}' saved to {PASSWORD_FILE}")

def view_passwords():
    if not os.path.exists(PASSWORD_FILE):
        print("\n[Safe is Empty] No passwords saved yet.")
        return
    
    print("\n--- My Safe (Encrypted) ---")
    with open(PASSWORD_FILE, "r") as f:
        lines = f.readlines()
        if not lines:
            print("[Empty File]")
        for line in lines:
            print(line.strip())
    print("---------------------------")

def main():
    while True:
        print("\n==================================================")
        print(" Secure Password Storage & OTP Verification System")
        print("==================================================")
        print("1. Encrypt & Save Password")
        print("2. Generate & Verify OTP")
        print("3. View Saved Passwords")
        print("4. Exit")
        print("==================================================")
        
        choice = input("Enter your choice (1-4): ").strip()
        
        if choice == '1':
            print("\n--- Encrypt Password ---")
            service = input("Enter Service Name (e.g. Gmail): ")
            password = input("Enter Password: ")
            key = input("Enter Key: ")
            
            if not password or not key:
                print("Error: Fields cannot be empty.")
                continue

            # Strength check
            strength = check_password_strength(password)
            if not strength['is_strong']:
                print("\n[Weak Password Warning]")
                for tip in strength['feedback']:
                    print(tip)
                confirm = input("Proceed anyway? (y/n): ").lower()
                if confirm != 'y':
                    continue

            encrypted = encrypt_vigenere(password, key)
            print(f"\n[RESULT]")
            print(f"Encrypted Password: {encrypted}")
            
            save_q = input("Save to safe? (y/n): ").lower()
            if save_q == 'y':
                save_password(service, encrypted)
            
        elif choice == '2':
            print("\n--- Generate & Verify OTP ---")
            seed_input = input("Enter Seed (integer): ")
            
            if not seed_input.isdigit():
                print("Error: Seed must be a valid integer.")
                continue
                
            seed = int(seed_input)
            generated_otp = generate_otp(seed)
            print(f"Generating OTP...")
            time.sleep(1)
            print(f"Your OTP is: {generated_otp}")
            print("(Memorize it!)")
            
            # Simple simulation: clear screen or just ask
            verify_input = input("\n[Verification] Enter the OTP you just saw: ")
            
            if verify_input == generated_otp:
                print("✅ ACCESS GRANTED: OTP Matches.")
            else:
                print(f"❌ ACCESS DENIED: Incorrect OTP.")

        elif choice == '3':
            view_passwords()
            
        elif choice == '4':
            print("Exiting...")
            sys.exit()
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()
