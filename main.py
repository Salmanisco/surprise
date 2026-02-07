import streamlit as st

def main():
    if 'step' not in st.session_state:
        st.session_state.step = 1

    if st.session_state.step == 1:
        st.header("Step 1: Introduction")
        name = st.text_input("Enter your name")
        if st.button("Next"):
            if name:
                st.session_state.name = name
                st.session_state.step = 2
                st.rerun()
            else:
                st.warning("Please enter your name to continue.")

    elif st.session_state.step == 2:
        st.header("Step 2: A Very Important Question")
        love = st.slider("How much do you love me?", 0, 100, 50)
        
        if st.button("Next"):
            st.session_state.love = love
            st.session_state.step = 3
            st.rerun()

    elif st.session_state.step == 3:
        if 'name' in st.session_state:
            name = st.session_state.name
            love = st.session_state.get('love', 0)

            if name.lower() in ["sarah", "sara"]:
                if love == 100:
                    st.header("Hello, Sarah!!!!!")
                    st.subheader("You are the best!")
                    st.balloons()
                    st.video("https://www.youtube.com/watch?v=mOOjJs2cLQM")
                else:
                    st.header(f"Hello, {name}!")
                    st.write("I love you more!")
            else:
                st.header(f"Hello, {name}!")
                st.write("Welcome to the app.")
        
        if st.button("Start Over"):
            for key in ['step', 'name', 'love']:
                if key in st.session_state:
                    del st.session_state[key]
            st.rerun()

if __name__ == "__main__":
    main()
