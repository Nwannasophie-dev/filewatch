from passguard import (estimate_entropy, pool_size, detect_patterns,
                       rate, crack_time)


def test_pool_size_lower_only():
    assert pool_size("abc") == 26

def test_pool_size_mixed():
    assert pool_size("aA1!") == 94

def test_entropy_formula():
    assert estimate_entropy("abcd") == round(4 * 4.7004, 2)

def test_entropy_empty():
    assert estimate_entropy("") == 0

def test_common_word_case_insensitive():
    assert any("common word" in p for p in detect_patterns("PASSWORD"))

def test_keyboard_sequence():
    assert any("keyboard" in p for p in detect_patterns("xqwertyx"))

def test_repeated_chars():
    assert "repeated characters" in detect_patterns("zzzzK9#m")

def test_year_pattern():
    assert "year pattern" in detect_patterns("kx2004mz")

def test_password2024_flagged():
    p = detect_patterns("Password2024!")
    assert any("common word" in x for x in p) and "year pattern" in p

def test_weak_example():
    assert rate("abc")["rating"] == "Weak"

def test_strong_random():
    assert rate("vT9#kLm2$Qx7")["rating"] == "Strong"

def test_long_but_patterned_is_lowered():
    assert rate("Password2024!")["rating"] != "Strong"

def test_crack_time_plain_english():
    assert "years" in crack_time(80)