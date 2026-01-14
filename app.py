import streamlit as st
from mdp import GridWorld
from algorithms import value_iteration, policy_iteration

st.title("Grid World MDP Visualization")

# User selects algorithm
algorithm = st.selectbox("Select Algorithm", ["Value Iteration", "Policy Iteration"])

# User selects discount factor
gamma = st.slider("Discount Factor (γ)", 0.0, 1.0, 0.9, 0.1)

# Initialize environment
env = GridWorld()

# Run button
if st.button("Run"):
    if algorithm == "Value Iteration":
        V, policy = value_iteration(env, gamma)
    else:
        V, policy = policy_iteration(env, gamma)

    st.subheader("Value Function")
    for r in range(env.rows):
        row = ""
        for c in range(env.cols):
            if (r, c) == env.block:
                row += " BLOCK "
            else:
                row += f"{V[(r,c)]:6.2f} "
        st.text(row)

    st.subheader("Policy")
    for r in range(env.rows):
        row = ""
        for c in range(env.cols):
            if (r, c) == env.block:
                row += " BLOCK "
            else:
                row += f"  {policy[(r,c)]}  "
        st.text(row)
