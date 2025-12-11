def encrypt_vigenere(password, key):
    """
    Encrypts the given password using Vigenère Cipher.
    Supports ALL printable ASCII characters (32-126).
    
    Args:
        password (str): The password to encrypt.
        key (str): The encryption key.
        
    Returns:
        str: The encrypted password.
    """
    encrypted_text = []
    key_length = len(key)
    
    # Define our alphabet range: ASCII 32 (' ') to 126 ('~')
    # Total range size = 126 - 32 + 1 = 95
    MIN_ASCII = 32
    MAX_ASCII = 126
    RANGE_SIZE = MAX_ASCII - MIN_ASCII + 1
    
    for i, char in enumerate(password):
        # We only encrypt printable characters
        if MIN_ASCII <= ord(char) <= MAX_ASCII:
            # Get key character shift value
            key_char = key[i % key_length]
            shift = ord(key_char)
            
            # Apply shift within our defined range
            # Formula: (Char_Val - Min + Shift) % Size + Min
            encrypted_char_val = (ord(char) - MIN_ASCII + shift) % RANGE_SIZE + MIN_ASCII
            encrypted_text.append(chr(encrypted_char_val))
        else:
            # Non-printable characters (tabs, newlines) remain unchanged
            encrypted_text.append(char)
            
    return "".join(encrypted_text)

# Example usage for testing
if __name__ == "__main__":
    pwd = "Success@123"
    k = "KEY"
    print(f"Password: {pwd}")
    print(f"Key: {k}")
    print(f"Encrypted: {encrypt_vigenere(pwd, k)}")
