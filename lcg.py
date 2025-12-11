def generate_otp(seed):
    """
    Generates a 6-digit OTP using Linear Congruential Generator (LCG).
    
    Args:
        seed (int): The initial seed value.
        
    Returns:
        str: A 6-digit OTP.
    """
    # LCG Parameters
    a = 1103515245
    c = 12345
    m = 2**31
    
    # Generate pseudo-random number
    # X_{n+1} = (a * X_n + c) % m
    random_num = (a * int(seed) + c) % m
    
    # Extract last 6 digits for OTP
    otp = str(random_num)[-6:]
    
    # Ensure it's 6 digits (pad with leading zeros if needed, though rare for large LCG outputs)
    return otp.zfill(6)

# Example usage for testing
if __name__ == "__main__":
    s = 12345
    print(f"Seed: {s}")
    print(f"OTP: {generate_otp(s)}")
