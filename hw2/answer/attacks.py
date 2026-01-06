import random

def adversarial_attack(word):
    """ Introduce adversarial spelling mistakes based on paper strategies """
    if len(word) < 4:
        return word  # Keep short words unchanged
    attack_type = random.choice(["swap", "drop", "add", "keyboard"])
    
    if attack_type == "swap" and len(word) > 3:
        i = random.randint(1, len(word) - 2)
        word = word[:i] + word[i+1] + word[i] + word[i+2:]

    elif attack_type == "drop" and len(word) > 3:
        i = random.randint(1, len(word) - 2)
        word = word[:i] + word[i+1:]

    elif attack_type == "add":
        i = random.randint(1, len(word) - 1)
        char = random.choice("abcdefghijklmnopqrstuvwxyz")
        word = word[:i] + char + word[i:]

    elif attack_type == "keyboard":
        keyboard_adjacent = {
            'q': 'wa', 'w': 'qesa', 'e': 'wsdr', 'r': 'edft', 't': 'rfgy', 'y': 'tghu',
            'u': 'yihj', 'i': 'uojk', 'o': 'ipkl', 'p': 'ol', 'a': 'qwsz', 's': 'aedxz',
            'd': 'serfcx', 'f': 'drtgcv', 'g': 'ftyhbv', 'h': 'gyujnb', 'j': 'huikmn',
            'k': 'jiolm', 'l': 'kop', 'z': 'asx', 'x': 'zsdc', 'c': 'xdfv', 'v': 'cfgb',
            'b': 'vghn', 'n': 'bhjm', 'm': 'njk'
        }
        i = random.randint(1, len(word) - 2)
        if word[i] in keyboard_adjacent:
            word = word[:i] + random.choice(keyboard_adjacent[word[i]]) + word[i+1:]

    return word

def generate_adversarial_sentence(sentence):
    return [adversarial_attack(word) for word in sentence]