import streamlit as st

from agents.understanding_agent import understand_issue
from agents.decision_agent import decide_action
from agents.action_agent import generate_action
from agents.validation_agent import validate_output

# Page config
st.set_page_config(page_title="AutoResolve AI", layout="centered")

# Title
st.title("🤖 AutoResolve AI")
st.markdown("🚀 Autonomous Customer Support Resolution Agent")

# Input box
user_input = st.text_area("Describe your issue:", placeholder="e.g., My order was delayed by 2 hours")

# Button
if st.button("Resolve Issue"):
    if user_input.strip() == "":
        st.warning("⚠️ Please enter your issue.")
    else:
        # Step 1: Understanding
        structured_data = understand_issue(user_input)

        # Step 2: Decision
        decision = decide_action(structured_data)

        # Step 3: Action
        action_output = generate_action(structured_data, decision)

        # Step 4: Validation
        final_output = validate_output(action_output, structured_data)

        # Output Section
        st.success("✅ Resolution Generated Successfully!")

        # Show extracted info
        st.subheader("🔍 Extracted Details")
        st.json(structured_data)

        # Show decision
        st.subheader("🧠 Decision")
        st.write(f"**{decision.upper()}**")

        # Show generated action
        st.subheader("✉️ Generated Response")
        st.code(final_output, language="text")