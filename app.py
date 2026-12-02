"""PassGuard web UI (Streamlit). Passwords are never logged or stored."""
import streamlit as st

from breach_check import check_breach
from passguard import rate, crack_time
from passphrase import generate_passphrase, passphrase_entropy

st.set_page_config(page_title="PassGuard", page_icon="🔐")
st.title("🔐 PassGuard")
st.caption("Check password strength and breaches, or generate a secure passphrase.")


def show_results(pw):
    """Show strength, entropy and breach status for a password."""
    r = rate(pw)
    bits = r["entropy_bits"]
    col1, col2 = st.columns(2)
    col1.metric("Rating", r["rating"])
    col2.metric("Entropy", f"{bits} bits")
    st.progress(min(bits / 100, 1.0))
    st.write(f"**Patterns:** {', '.join(r['patterns']) or 'none'}")
    st.write(f"**Time to crack:** {crack_time(bits)}")
    count = check_breach(pw)
    if count is None:
        st.warning("Could not check breaches right now (offline or timeout).")
    elif count > 0:
        st.error(f"Breached! Seen {count:,} times in known breaches.")
    else:
        st.success("Not found in known breaches.")


tab_check, tab_gen = st.tabs(["Check a password", "Generate a passphrase"])

with tab_check:
    pw = st.text_input("Password", type="password")
    if st.button("Check"):
        if pw:
            show_results(pw)
        else:
            st.info("Type a password first.")
    st.caption(
        "Privacy: only the first 5 characters of the password's SHA-1 hash are "
        "sent for the breach check (k-anonymity). The password never leaves this computer."
    )

with tab_gen:
    num_words = st.slider("Number of words", 3, 10, 5)
    separator = st.text_input("Separator", value="-", max_chars=3)
    capitalize = st.checkbox("Capitalize words")
    add_number = st.checkbox("Add a number at the end")
    if st.button("Generate passphrase"):
        st.session_state["phrase"] = generate_passphrase(
            num_words, separator, capitalize, add_number
        )
        st.session_state["phrase_bits"] = passphrase_entropy(num_words, add_number)
    phrase = st.session_state.get("phrase")
    if phrase:
        st.code(phrase, language=None)  # hover the box to see the copy button
        st.write(f"**Entropy from word choice:** {st.session_state['phrase_bits']} bits")
        show_results(phrase)