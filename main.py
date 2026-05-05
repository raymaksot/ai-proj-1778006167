import sys
import math
import string

def pool_size(password: str) -> int:
    """Compute the total size of the character pool used by the password."""
    has_lower = any(c in string.ascii_lowercase for c in password)
    has_upper = any(c in string.ascii_uppercase for c in password)
    has_digit = any(c in string.digits for c in password)

    # special characters: ASCII punctuation + space
    special_set = set(string.punctuation)
    special_set.add(' ')
    has_special = any(c in special_set for c in password)

    pool = 0
    if has_lower:
        pool += 26
    if has_upper:
        pool += 26
    if has_digit:
        pool += 10
    if has_special:
        pool += len(string.punctuation) + 1  # 32 + 1 = 33

    # If password contains characters outside the defined sets (e.g., tabs, Unicode),
    # we assume an extended pool of 95 (printable ASCII characters) as a fallback.
    allowed = set(string.ascii_lowercase + string.ascii_uppercase + string.digits)
    allowed.update(special_set)
    if any(c not in allowed for c in password):
        # Fallback to full printable ASCII set size minus already accounted ones,
        # but simpler: just return 95 as a rough extended pool.
        return 95  # complete printable ASCII range (0x20-0x7E)

    return pool

def compute_entropy(password: str) -> float:
    """Return entropy in bits: length * log2(pool_size)."""
    psize = pool_size(password)
    if psize == 0:
        return 0.0
    return len(password) * math.log2(psize)

def strength_category(entropy: float) -> str:
    """Return human-readable strength category."""
    if entropy < 28:
        return "Very Weak"
    elif entropy < 36:
        return "Weak"
    elif entropy < 60:
        return "Reasonable"
    elif entropy < 128:
        return "Strong"
    else:
        return "Very Strong"

def main():
    print("Password Entropy Calculator")
    print("-" * 30)
    # Read password from command-line argument instead of using blocked input()
    if len(sys.argv) < 2:
        print("Usage: python main.py <password>")
        return
    pw = sys.argv[1]
    if not pw:
        print("No password provided.")
        return

    entropy = compute_entropy(pw)
    psize = pool_size(pw)
    category = strength_category(entropy)

    print(f"Pool size          : {psize}")
    print(f"Length             : {len(pw)}")
    print(f"Entropy            : {entropy:.2f} bits")
    print(f"Strength           : {category}")

if __name__ == "__main__":
    main()