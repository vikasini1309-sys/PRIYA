import streamlit as st
import time

st.set_page_config(page_title="For You ❤️", page_icon="❤️")

# ----------- SESSION STATE -----------
if "page" not in st.session_state:
    st.session_state.page = 0

if "no_clicked" not in st.session_state:
    st.session_state.no_clicked = False


# ----------- CUSTOM CSS -----------
st.markdown("""
<style>
body {
    background-color: black;
    color: white;
}

.block-container {
    text-align: center;
}

/* Floating hearts */
.heart {
    position: fixed;
    bottom: -10px;
    color: pink;
    font-size: 24px;
    animation: floatUp 5s linear infinite;
}

@keyframes floatUp {
    0% {transform: translateY(0); opacity:1;}
    100% {transform: translateY(-100vh); opacity:0;}
}

/* Buttons */
.stButton>button {
    background-color: pink;
    color: black;
    font-size: 18px;
    border-radius: 10px;
    padding: 10px 20px;
}
</style>
""", unsafe_allow_html=True)


# ----------- HEARTS ANIMATION -----------
for i in range(10):
    st.markdown(f"<div class='heart' style='left:{i*10}%'>💖</div>", unsafe_allow_html=True)


# ----------- PAGE 0 (ARE YOU SURE) -----------
if st.session_state.page == 0:

    st.markdown("<h2 style='color:pink;'>Are you sure you want to open this? 👀💖</h2>", unsafe_allow_html=True)

    # 🐱 Cute cat GIF
    st.markdown("""
    <style>
    img {
    border-radius: 20px;
    }
    </style>
    """, unsafe_allow_html=True)

    st.image("cat.jpg", width=300)
    if not st.session_state.no_clicked:
        col1, col2 = st.columns(2)

        with col1:
            if st.button("Yes ❤️"):
                st.session_state.page = 1

        with col2:
            if st.button("No 🙈"):
                st.session_state.no_clicked = True

    else:
        st.markdown("<h3 style='color:red;'>No option is not allowed 😤💖</h3>", unsafe_allow_html=True)

        if st.button("YESSSSS ❤️"):
            st.session_state.page = 1


# ----------- PAGE 1 -----------
elif st.session_state.page == 1:
    st.markdown("<h1 style='color:red;'>I LOVE YOU ❤️</h1>", unsafe_allow_html=True)

    if st.button("Click me 💌"):
        st.session_state.page = 2


# ----------- PAGE 2 (MESSAGE + MUSIC) -----------
elif st.session_state.page == 2:

    # 🎵 MUSIC (starts here + loops)
    st.markdown("""
    <audio autoplay loop>
      <source src="song.mp3" type="audio/mp3">
    </audio>
    """, unsafe_allow_html=True)

    message = """
    IDK HOW TO SAY THIS BUT...

    Nu sorry cheppaku ani cheppina idc 
    I'M SORRY PRIYA
    I promise this won't happen ever again...

    Just so you know you are one of the most important person in my life and I know I mess up a lot but 
    YOU ARE ONEOF MY CLOSEST PERSON THAT I'M SCARED TO LOSE.

     Ik neeku chaala mandhi friends unnaru but 
    you are really close to afew and ah few lo nenu unna anukunta... and ik how much our friendship means to you and I don't wanna hurt you againn...
    I LOVE SHOWING US TO THE WORLD!!! 
    AND I LOVE MYSELF WITHYOUU 

    Ig neek thelso ledho but nobody's ever seen me dance nen oka 6th tarvatha nunchi I became very shy and yeah I became an introvert so eppudu I didnt feel like dancing due to alottt of insecurities
    but YOU MADE MEE
    I JUST LOVE THATTTT

    I've never experienced oka sister unte ela feel avuthundho but I feel like I have a sister in you and I love that feeling so muchhh
    I do have sisters but yk not your own siblings so it's totally different


    Marii over avvatle gaa 

    I've made this longg back for you ivvali ankunna but endhuko idk I didn't

    ippud kuda ivvakapothe waste chesi kudaa 

    I just want you to know...
    You mean a lot to me ❤️
    """

    placeholder = st.empty()
    typed_text = ""

    for char in message:
        typed_text += char
        placeholder.markdown(f"<h3>{typed_text}</h3>", unsafe_allow_html=True)
        time.sleep(0.03)

    if st.button("One last thing ❤️"):
        st.session_state.page = 3


# ----------- PAGE 3 (FINAL) -----------
elif st.session_state.page == 3:
    st.markdown("<h1 style='color:pink;'>I LOVE YOU MY GURL!!! ❤️</h1>", unsafe_allow_html=True)

    st.image("your_photo.jpg", caption="Us ❤️", use_container_width=True)