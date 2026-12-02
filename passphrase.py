"""Passphrase generator built on the secrets module (cryptographically secure)."""
import math
import secrets

WORDS = (
    "acorn", "actor", "agent", "alarm", "album", "amber", "anchor", "angle",
    "apple", "arrow", "aspen", "atlas", "attic", "bacon", "badge", "baker",
    "bamboo", "banjo", "basil", "beach", "beard", "berry", "bison", "blade",
    "blaze", "bloom", "bonus", "brave", "bread", "brick", "bridge", "brook",
    "brush", "button", "cabin", "cable", "cactus", "camel", "camera",
    "candy", "canoe", "canyon", "cargo", "castle", "cedar", "chair", "chalk",
    "charm", "cherry", "chess", "chief", "cider", "civic", "cliff", "clock",
    "cloud", "clover", "coast", "cobra", "comet", "coral", "cotton", "crane",
    "crisp", "crown", "curve", "daisy", "dance", "delta", "denim", "diary",
    "diner", "dingo", "dolphin", "dozen", "dragon", "dream", "eagle",
    "earth", "ember", "empty", "engine", "fable", "falcon", "fancy", "farm",
    "feather", "fence", "ferry", "fiber", "field", "flame", "flint", "float",
    "flute", "focus", "forest", "fossil", "frost", "fruit", "galaxy",
    "garden", "garlic", "gecko", "ginger", "glacier", "globe", "grape",
    "grass", "gravel", "guitar", "habit", "hammer", "harbor", "hazel",
    "heart", "helmet", "honey", "horizon", "hotel", "humble", "icing",
    "igloo", "island", "ivory", "jacket", "jasmine", "jelly", "jewel",
    "jungle", "kayak", "kernel", "kettle", "kitten", "kiwi", "koala",
    "ladder", "lagoon", "lantern", "laser", "lemon", "lilac", "linen",
    "lizard", "lobster", "lotus", "magnet", "magpie", "mango", "maple",
    "marble", "meadow", "melon", "mirror", "mitten", "monkey", "mosaic",
    "nectar", "needle", "nickel", "noble", "nomad", "novel", "nugget",
    "nutmeg", "oasis", "ocean", "olive", "onion", "opal", "orbit", "orchid",
    "otter", "oyster", "paddle", "panda", "paper", "parrot", "pebble",
    "pencil", "pepper", "piano", "pickle", "pillow", "pilot", "planet",
    "plum", "pocket", "polar", "pond", "poppy", "prism", "pumpkin", "puzzle",
    "quartz", "quilt", "rabbit", "radar", "rain", "rainbow", "raven",
    "ribbon", "river", "robin", "rocket", "saddle", "safari", "salmon",
    "sand", "scarf", "shadow", "silver", "sketch", "slate", "smile", "snow",
    "solar", "spark", "spice", "spoon", "spring", "statue", "stone", "storm",
    "sugar", "summer", "sunset", "swan", "table", "thunder", "tiger",
    "timber", "toast", "tomato", "trail", "tulip", "tunnel", "turtle",
    "umbrella", "unicorn", "valley", "velvet", "violin", "wagon", "walnut",
    "walrus", "whale", "willow", "window", "winter", "wizard", "yacht",
    "yellow", "zebra", "zephyr", "zipper",
)


def generate_passphrase(num_words=5, separator="-", capitalize=False, add_number=False, words=WORDS):
    """Pick words with secrets.choice and join them with the separator."""
    if not 3 <= num_words <= 10:
        raise ValueError("num_words must be between 3 and 10")
    chosen = [secrets.choice(words) for _ in range(num_words)]
    if capitalize:
        chosen = [w.capitalize() for w in chosen]
    phrase = separator.join(chosen)
    if add_number:
        phrase += separator + str(secrets.randbelow(100))
    return phrase


def passphrase_entropy(num_words, add_number=False, wordlist_size=len(WORDS)):
    """Entropy in bits: each word adds log2(list size); a number adds log2(100)."""
    bits = num_words * math.log2(wordlist_size)
    if add_number:
        bits += math.log2(100)
    return round(bits, 2)