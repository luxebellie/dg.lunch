
# 1. 프로젝트 폴더 만들기
mkdir lunch-app
cd lunch-app

# 2. 가상환경 만들기
python -m venv .venv

# 3. 가상환경 실행
.\.venv\Scripts\Activate.ps1

# 4. Streamlit 설치
python -m pip install streamlit

# 5. requirements.txt 만들기
"streamlit" | Out-File -Encoding utf8 requirements.txt

# 6. main.py 파일 만들기
@'
import streamlit as st

st.set_page_config(
    page_title="두근두근 급식실",
    page_icon="🎀",
    layout="centered"
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Gowun+Dodum&family=Nanum+Myeongjo:wght@700&display=swap');

.stApp {
    background: #F8F6F0;
    font-family: 'Gowun Dodum', sans-serif;
}

.block-container {
    max-width: 780px;
    padding-top: 2rem;
}

h1, h2, h3 {
    color: #754F50 !important;
    font-family: 'Nanum Myeongjo', serif !important;
}

p {
    color: #514C45;
}

.hero {
    background: #FFFDF8;
    border: 1px solid #E5DCD0;
    border-radius: 25px;
    padding: 28px 15px;
    text-align: center;
}

.hero-title {
    font-family: 'Nanum Myeongjo', serif;
    font-size: 34px;
    color: #A74748;
    font-weight: bold;
    margin: 12px 0;
}

.hero-sub {
    color: #75836B;
    font-size: 14px;
    letter-spacing: 2px;
}

div.stButton > button {
    background: #E8B7C5;
    color: #603D43;
    border: 1px solid #D9A2B2;
    border-radius: 20px;
    font-weight: bold;
}

div.stButton > button:hover {
    background: #A74748;
    color: white;
}

div[data-testid="stMetric"] {
    background: #FFFDF8;
    border: 1px solid #E6DDD1;
    border-radius: 18px;
    padding: 15px;
}

div[data-testid="stProgressBar"] > div {
    background-color: #E5E8DD;
}

div[data-testid="stProgressBar"] > div > div {
    background-color: #829477;
}

.footer {
    text-align: center;
    color: #829477;
    padding: 25px 10px;
    line-height: 2.2;
}

</style>
""", unsafe_allow_html=True)

# 제목
st.markdown("""
<div class="hero">
    <div style="color:#D69BAA;">୨୧ ♡ ୨୧ ♡ ୨୧</div>
    <div class="hero-title">두근두근 급식실</div>
    <div class="hero-sub">LOVELY LUNCH TIME</div>
    <br>
    <div style="color:#829477;font-size:20px;">
        (❁´◡`❁)
    </div>
    <br>
    <div style="color:#A74748;">
        12월 3일 (목) · 오늘의 점심
    </div>
</div>
""", unsafe_allow_html=True)

st.write("오늘 가장 좋아하는 메뉴에 하트를 눌러 주세요 ♡")

# 메뉴와 사진 주소
menus = {
    "친환경잡곡밥": "https://greatsong.github.io/screens/meal/d/c53d23e437.webp",
    "꿀호떡": "https://greatsong.github.io/screens/meal/d/59b516dc57.webp",
    "설렁탕": "https://greatsong.github.io/screens/meal/d/5e8289afa5.webp",
    "고등어무조림": "https://greatsong.github.io/screens/meal/d/99642e7234.webp",
    "시금치나물": "https://greatsong.github.io/screens/meal/d/84e0a53dd7.webp",
    "미트볼데리야끼볶음": "https://greatsong.github.io/screens/meal/d/9a1ecd6e01.webp",
    "배추김치": "https://greatsong.github.io/screens/meal/d/5c64fa15e3.webp"
}

# 하트 저장
if "hearts" not in st.session_state:
    st.session_state.hearts = {
        menu: 0 for menu in menus
    }

# 최애 메뉴 저장
if "favorite" not in st.session_state:
    st.session_state.favorite = list(menus.keys())[0]

# 메뉴 표시
st.header("🍒 Today's Menu")

for menu, image_url in menus.items():

    col1, col2, col3 = st.columns([1.2, 3, 1.3])

    with col1:
        st.image(image_url, width=85)

    with col2:
        st.markdown(f"**{menu}**")
        st.caption("오늘의 맛있는 메뉴 ♡")

    with col3:
        if st.button(
            f"♡ {st.session_state.hearts[menu]}",
            key=menu,
            use_container_width=True
        ):
            st.session_state.hearts[menu] += 1
            st.rerun()

    st.divider()

# 전체 투표 현황
total_hearts = sum(st.session_state.hearts.values())

st.header("🌿 Sweet Vote")

col1, col2 = st.columns(2)

with col1:
    st.metric("전체 하트", f"{total_hearts} ♡")

with col2:
    participated = sum(
        1 for count in st.session_state.hearts.values()
        if count > 0
    )
    st.metric("인기 메뉴 수", f"{participated} / 7")

# 투표 그래프
st.subheader("♡ 메뉴별 인기 현황")

for menu, count in st.session_state.hearts.items():
    st.write(f"{menu} · {count}표")

    progress = count / total_hearts if total_hearts > 0 else 0
    st.progress(progress)

st.divider()

# 인기 순위
st.header("🏆 Best Menu")

ranking = sorted(
    st.session_state.hearts.items(),
    key=lambda x: x[1],
    reverse=True
)

medals = ["🥇", "🥈", "🥉"]

for i, (menu, count) in enumerate(ranking, start=1):
    if i <= 3:
        st.write(f"{medals[i-1]} {i}위 · {menu}")
    else:
        st.write(f"{i}위 · {menu}")

    st.caption(f"♡ {count}표")

st.divider()

# 최애 메뉴
st.header("💌 My Favorite")

favorite = st.selectbox(
    "오늘 가장 기대되는 메뉴는?",
    list(menus.keys()),
    index=list(menus.keys()).index(st.session_state.favorite)
)

st.session_state.favorite = favorite

st.image(menus[favorite], width=200)
st.success(f"나의 최애 메뉴는 {favorite} ♡")

st.divider()

# 투표 초기화
st.header("🧸 Menu Manager")

if st.button("♡ 하트 투표 초기화"):
    st.session_state.hearts = {
        menu: 0 for menu in menus
    }
    st.rerun()

# 마지막 장식
st.markdown("""
<div class="footer">
    ୨୧ ♡ ୨୧ ♡ ୨୧<br>
    <span style="font-size:22px;">(❁´◡`❁)</span><br>
    오늘도 행복한 점심시간 보내세요!<br>
    ෆ Have a lovely day ෆ
</div>
""", unsafe_allow_html=True)
'@ | Out-File -Encoding utf8 main.py

# 7. Streamlit 앱 실행
python -m streamlit run main.py
