# Pair: Kakuru Peter Bingwa & Zulayika Nalukenge

def calculate_tax(earnings):
    if earnings < 12_000:
        return 0
    elif earnings <= 36_000:
        return 0.2 * earnings
    else:
        return 0.4 * earnings
