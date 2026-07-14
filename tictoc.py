import streamlit as st

# ------------------ Page Config ------------------
st.set_page_config(page_title="Tic Tac Toe", page_icon="🎮", layout="centered")

# ------------------ CSS Styling ------------------
st.markdown("""
<style>

.stApp {
    background: linear-gradient(135deg,#74ebd5,#ACB6E5);
}

/* Title */
h1{
    color:#ffffff;
    text-align:center;
    font-size:50px;
    text-shadow:2px 2px 5px black;
}

/* Turn text */
h3{
    color:white;
    text-align:center;
}

/* Game Buttons */
div.stButton > button{
    width:100%;
    height:100px;
    font-size:40px;
    font-weight:bold;
    border-radius:20px;
    border:3px solid white;
    background:linear-gradient(135deg,#ff9a9e,#fad0c4);
    color:#222;
    transition:0.3s;
    box-shadow:0px 5px 15px rgba(0,0,0,0.3);
}

div.stButton > button:hover{
    background:linear-gradient(135deg,#84fab0,#8fd3f4);
    transform:scale(1.05);
}

/* Success */
.stSuccess{
    background:#2ecc71;
    color:white;
    border-radius:15px;
    padding:15px;
}

/* Info */
.stInfo{
    background:#3498db;
    color:white;
    border-radius:15px;
    padding:15px;
}

</style>
""", unsafe_allow_html=True)

# ------------------ Title ------------------
st.title("🎮 Tic Tac Toe")

# ------------------ Session State ------------------
if "board" not in st.session_state:
    st.session_state.board = [[" " for _ in range(3)] for _ in range(3)]

if "player" not in st.session_state:
    st.session_state.player = "X"

if "game_over" not in st.session_state:
    st.session_state.game_over = False

if "winner" not in st.session_state:
    st.session_state.winner = None


# ------------------ Winner Function ------------------
def have_won(board, player):

    for r in range(3):
        if board[r][0] == board[r][1] == board[r][2] == player:
            return True

    for c in range(3):
        if board[0][c] == board[1][c] == board[2][c] == player:
            return True

    if board[0][0] == board[1][1] == board[2][2] == player:
        return True

    if board[0][2] == board[1][1] == board[2][0] == player:
        return True

    return False


# ------------------ Draw Function ------------------
def is_draw(board):

    for row in board:
        for cell in row:
            if cell == " ":
                return False

    return True


# ------------------ Status ------------------
if not st.session_state.game_over:
    st.subheader(f"🎯 Player **{st.session_state.player}** Turn")
else:
    if st.session_state.winner:
        st.success(f"🏆 Player {st.session_state.winner} Wins!")
        st.balloons()
    else:
        st.info("🤝 Match Draw!")


# ------------------ Board ------------------
for r in range(3):

    cols = st.columns(3)

    for c in range(3):

        with cols[c]:

            value = st.session_state.board[r][c]

            if st.button(value if value != " " else " ", key=f"{r}{c}"):

                if (not st.session_state.game_over) and value == " ":

                    st.session_state.board[r][c] = st.session_state.player

                    if have_won(st.session_state.board, st.session_state.player):

                        st.session_state.game_over = True
                        st.session_state.winner = st.session_state.player

                    elif is_draw(st.session_state.board):

                        st.session_state.game_over = True

                    else:

                        if st.session_state.player == "X":
                            st.session_state.player = "O"
                        else:
                            st.session_state.player = "X"

                    st.rerun()


# ------------------ Restart ------------------
st.write("")

if st.button("🔄 Restart Game", use_container_width=True):

    st.session_state.board = [[" " for _ in range(3)] for _ in range(3)]
    st.session_state.player = "X"
    st.session_state.game_over = False
    st.session_state.winner = None

    st.rerun()