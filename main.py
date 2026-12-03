
import streamlit as st
import random
import csv
import io
from datetime import datetime

st.set_page_config(
    page_title="두근두근 급식실",
    page_icon="🎀",
    layout="centered"
)

# 테마 모음
themes = {
    "🎀": {
        "bg": "linear-gradient(135deg,#FCEEF3,#F8F6F0,#F7E5EC)",
        "card": "#FFF9FC",
        "accent": "#A45E79",
        "main": "#E9B6C8",
        "sub": "#829477",
        "text": "#51404A",
        "border": "#E8C9D6",
        "shadow": "0 8px 24px #C58BAA30",
        "radius": "25px",
        "font": "'Gowun Dodum', sans-serif",
        "decoration": "୨୧ ♡ ୨୧ ♡ ୨୧",
        "subtitle": "LOVELY LUNCH TIME",
        "pattern": "radial-gradient(#E8B7C555 1px, transparent 1px)",
        "pattern_size": "18px 18px",
        "button": "#E8B7C5"
    },
    "🕯️": {
        "bg": "linear-gradient(135deg,#E8DDCA,#F5EFE5,#D9C7AE)",
        "card": "#FBF6EC",
        "accent": "#72563B",
        "main": "#C5A77D",
        "sub": "#8D8A6B",
        "text": "#46392D",
        "border": "#CBB99D",
        "shadow": "0 9px 25px #765B3A25",
        "radius": "12px",
        "font": "'Georgia', serif",
        "decoration": "✧ ───── ♡ ───── ✧",
        "subtitle": "THE ELEGANT LUNCH CLUB",
        "pattern": "linear-gradient(90deg,#C5A77D12 1px,transparent 1px)",
        "pattern_size": "22px 22px",
        "button": "#C5A77D"
    },
    "🎄": {
        "bg": "linear-gradient(135deg,#E7EFE5,#F9F2E9,#E7EDE3)",
        "card": "#FFFDF6",
        "accent": "#A74748",
        "main": "#C98283",
        "sub": "#55765A",
        "text": "#443D38",
        "border": "#C8D7C4",
        "shadow": "0 8px 24px #456B4830",
        "radius": "22px",
        "font": "'Georgia', serif",
        "decoration": "❄ ✧ ୨୧ ✧ ❄",
        "subtitle": "MERRY LITTLE LUNCH",
        "pattern": "radial-gradient(#A7474830 1px,transparent 1px)",
        "pattern_size": "24px 24px",
        "button": "#A74748"
    },
    "🎃": {
        "bg": "linear-gradient(135deg,#302536,#463247,#292432)",
        "card": "#49364A",
        "accent": "#F0AE70",
        "main": "#C47B48",
        "sub": "#C0A27C",
        "text": "#FFF0E1",
        "border": "#79536C",
        "shadow": "0 8px 26px #130D1A80",
        "radius": "16px",
        "font": "'Georgia', serif",
        "decoration": "☾ ✧ ♡ ✧ ☽",
        "subtitle": "A LITTLE SPOOKY LUNCH",
        "pattern": "radial-gradient(#F0AE7030 1px,transparent 1px)",
        "pattern_size": "25px 25px",
        "button": "#C47B48"
    },
    "🌸": {
        "bg": "linear-gradient(135deg,#FFF0F3,#FDE7EF,#F7EAF5)",
        "card": "#FFFAFC",
        "accent": "#C47E9A",
        "main": "#EAB6C9",
        "sub": "#91A887",
        "text": "#654B58",
        "border": "#F0C9D8",
        "shadow": "0 9px 24px #DBA6BD35",
        "radius": "30px",
        "font": "'Gowun Dodum', sans-serif",
        "decoration": "✿ ୨୧ ♡ ୨୧ ✿",
        "subtitle": "BLOOMING SPRING",
        "pattern": "radial-gradient(#EAB6C955 2px,transparent 2px)",
        "pattern_size": "28px 28px",
        "button": "#EAB6C9"
    },
    "🫧": {
        "bg": "linear-gradient(135deg,#DDF4F3,#EAF8F8,#D9EDF5)",
        "card": "#F8FFFF",
        "accent": "#438D99",
        "main": "#A8DCDD",
        "sub": "#76AAA0",
        "text": "#365A61",
        "border": "#B7DFE1",
        "shadow": "0 9px 25px #70B9C535",
        "radius": "28px",
        "font": "'Gowun Dodum', sans-serif",
        "decoration": "○ ｡ﾟﾟ･｡･ﾟﾟ｡ ♡",
        "subtitle": "SWEET SUMMER DAYS",
        "pattern": "radial-gradient(circle,#75C5CF45 2px,transparent 3px)",
        "pattern_size": "35px 35px",
        "button": "#A8DCDD"
    },
    "🍂": {
        "bg": "linear-gradient(135deg,#F3E2D0,#F8EDE0,#E9D6BF)",
        "card": "#FFF9F0",
        "accent": "#9B633D",
        "main": "#D7A77F",
        "sub": "#8A8B68",
        "text": "#594434",
        "border": "#DDC5AB",
        "shadow": "0 9px 25px #A46B4430",
        "radius": "15px",
        "font": "'Georgia', serif",
        "decoration": "୨୧ ❧ ♡ ❧ ୨୧",
        "subtitle": "SWEET AUTUMN",
        "pattern": "linear-gradient(135deg,#B77B4E18 1px,transparent 1px)",
        "pattern_size": "20px 20px",
        "button": "#D7A77F"
    },
    "❄️": {
        "bg": "linear-gradient(135deg,#E7EFFB,#F6F8FF,#E2EAF7)",
        "card": "#FCFDFF",
        "accent": "#687DAF",
        "main": "#C4D0EB",
        "sub": "#91A7B8",
        "text": "#45536C",
        "border": "#CAD5EB",
        "shadow": "0 9px 25px #829BCB35",
        "radius": "25px",
        "font": "'Georgia', serif",
        "decoration": "❄ ｡ﾟ･ ♡ ･ﾟ｡ ❄",
        "subtitle": "WINTER WONDERLAND",
        "pattern": "radial-gradient(#91A7B855 1px,transparent 1px)",
        "pattern_size": "22px 22px",
        "button": "#C4D0EB"
    },
    "🐱": {
        "bg": "linear-gradient(135deg,#F5EAF2,#F9F1F6,#EEE5F1)",
        "card": "#FFFAFE",
        "accent": "#A5799D",
        "main": "#E2BED6",
        "sub": "#A0A58F",
        "text": "#57475B",
        "border": "#E4CDE0",
        "shadow": "0 9px 25px #A5799D35",
        "radius": "28px",
        "font": "'Gowun Dodum', sans-serif",
        "decoration": "ฅ^•ﻌ•^ฅ ♡ ฅ^•ﻌ•^ฅ",
        "subtitle": "MEOW MEOW LUNCH",
        "pattern": "radial-gradient(#C9A6C955 2px,transparent 2px)",
        "pattern_size": "25px 25px",
        "button": "#E2BED6"
    },
    "🐶": {
        "bg": "linear-gradient(135deg,#F8EBD9,#FFF6E9,#F0E1CD)",
        "card": "#FFFCF6",
        "accent": "#A67A56",
        "main": "#E7C2A3",
        "sub": "#9BA17C",
        "text": "#594839",
        "border": "#E8D2B8",
        "shadow": "0 9px 25px #A67A5635",
        "radius": "20px",
        "font": "'Gowun Dodum', sans-serif",
        "decoration": "૮₍ ˶ᵔ ᵕ ᵔ˶ ₎ა ♡",
        "subtitle": "HAPPY PUPPY TIME",
        "pattern": "radial-gradient(#C49A7040 2px,transparent 2px)",
        "pattern_size": "26px 26px",
        "button": "#E7C2A3"
    },
    "🍽️": {
        "bg": "linear-gradient(135deg,#211916,#3A2925,#211916)",
        "card": "#342723",
        "accent": "#D8B77A",
        "main": "#B58B55",
        "sub": "#C5A98A",
        "text": "#F5EBDD",
        "border": "#806447",
        "shadow": "0 12px 35px #100B0870",
        "radius": "8px",
        "font": "'Georgia', serif",
        "decoration": "✧ ─── ♡ ─── ✧",
        "subtitle": "THE GRAND LUNCH RESTAURANT",
        "pattern": "linear-gradient(45deg,#D8B77A12 1px,transparent 1px)",
        "pattern_size": "24px 24px",
        "button": "#B58B55"
    }
}



# 테마 선택
if "theme" not in st.session_state:
    st.session_state.theme = "🎀"

# 현재 테마가 목록에 없으면 기본 테마로 변경
if st.session_state.theme not in themes:
    st.session_state.theme = "🎀"

left, right = st.columns([3, 2])

with right:
    selected_theme = st.selectbox(
        "୨୧",
        list(themes.keys()),
        index=list(themes.keys()).index(st.session_state.theme),
        key="theme_selector"
    )

st.session_state.theme = selected_theme

t = themes[st.session_state.theme]



# 테마별 디자인 적용
st.markdown(f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Gowun+Dodum&family=Nanum+Myeongjo:wght@700&display=swap');

.stApp {{
    background: {t["bg"]};
    background-attachment: fixed;
    font-family: {t["font"]};
}}

.block-container {{
    max-width: 820px;
    padding-top: 1rem;
    padding-bottom: 3rem;
}}

h1, h2, h3 {{
    color: {t["accent"]} !important;
    font-family: {t["font"]} !important;
}}

p, label, .stMarkdown {{
    color: {t["text"]};
}}

.hero {{
    background: {t["card"]};
    background-image: {t["pattern"]};
    background-size: {t["pattern_size"]};
    border: 2px solid {t["border"]};
    border-radius: {t["radius"]};
    padding: 35px 18px;
    text-align: center;
    box-shadow: {t["shadow"]};
}}

.hero-title {{
    font-family: {t["font"]};
    font-size: 36px;
    color: {t["accent"]};
    font-weight: bold;
    margin: 15px 0;
}}

.hero-sub {{
    color: {t["sub"]};
    font-size: 13px;
    letter-spacing: 4px;
}}

.decoration {{
    color: {t["main"]};
    font-size: 22px;
}}

.section-card {{
    background: {t["card"]};
    border: 1px solid {t["border"]};
    border-radius: {t["radius"]};
    padding: 17px;
    margin: 8px 0;
    box-shadow: {t["shadow"]};
}}

div.stButton > button {{
    background: {t["button"]};
    color: {t["text"]};
    border: 1px solid {t["border"]};
    border-radius: {t["radius"]};
    font-weight: bold;
    min-height: 42px;
    transition: 0.25s;
}}

div.stButton > button:hover {{
    background: {t["accent"]};
    color: white;
    border-color: {t["accent"]};
    transform: translateY(-2px);
}}

div[data-testid="stMetric"] {{
    background: {t["card"]};
    border: 1px solid {t["border"]};
    border-radius: {t["radius"]};
    padding: 17px;
    box-shadow: {t["shadow"]};
}}

div[data-testid="stMetricValue"] {{
    color: {t["accent"]};
}}

div[data-testid="stProgressBar"] > div {{
    background-color: {t["border"]};
}}

div[data-testid="stProgressBar"] > div > div {{
    background-color: {t["sub"]};
}}

div[data-testid="stAlert"] {{
    background: {t["card"]};
    border: 1px solid {t["border"]};
    border-radius: {t["radius"]};
}}

div[data-testid="stExpander"] {{
    background: {t["card"]};
    border: 1px solid {t["border"]};
    border-radius: {t["radius"]};
}}

div[data-testid="stTextInput"] input,
div[data-testid="stTextArea"] textarea {{
    background: {t["card"]};
    color: {t["text"]};
    border-color: {t["border"]};
    border-radius: 15px;
}}

div[data-testid="stSelectbox"] div[data-baseweb="select"] > div {{
    background: {t["card"]};
    border-color: {t["border"]};
    border-radius: 15px;
}}

.stSlider [data-baseweb="slider"] {{
    color: {t["accent"]};
}}

div[data-testid="stForm"] {{
    background: {t["card"]};
    border: 1px solid {t["border"]};
    border-radius: {t["radius"]};
    padding: 18px;
}}

.footer {{
    background: {t["card"]};
    border: 1px solid {t["border"]};
    border-radius: {t["radius"]};
    text-align: center;
    color: {t["sub"]};
    padding: 25px 10px;
    line-height: 2.5;
    box-shadow: {t["shadow"]};
}}

hr {{
    border-color: {t["border"]};
}}
</style>
""", unsafe_allow_html=True)


# 메뉴 정보
menus = {
    "친환경잡곡밥": {
        "image": "https://greatsong.github.io/screens/meal/d/c53d23e437.webp",
        "category": "밥",
        "description": "건강한 잡곡이 들어간 든든한 밥이에요.",
        "tag": "든든한 한 끼"
    },
    "꿀호떡": {
        "image": "https://greatsong.github.io/screens/meal/d/59b516dc57.webp",
        "category": "디저트",
        "description": "달콤한 꿀이 들어간 오늘의 디저트예요.",
        "tag": "달콤한 디저트"
    },
    "설렁탕": {
        "image": "https://greatsong.github.io/screens/meal/d/5e8289afa5.webp",
        "category": "국",
        "description": "따뜻하고 든든한 국물 메뉴예요.",
        "tag": "따뜻한 국물"
    },
    "고등어무조림": {
        "image": "https://greatsong.github.io/screens/meal/d/99642e7234.webp",
        "category": "반찬",
        "description": "고등어와 무를 함께 조린 반찬이에요.",
        "tag": "밥도둑"
    },
    "시금치나물": {
        "image": "https://greatsong.github.io/screens/meal/d/84e0a53dd7.webp",
        "category": "반찬",
        "description": "담백한 시금치나물이에요.",
        "tag": "건강 반찬"
    },
    "미트볼데리야끼볶음": {
        "image": "https://greatsong.github.io/screens/meal/d/9a1ecd6e01.webp",
        "category": "반찬",
        "description": "달콤짭짤한 데리야끼 소스의 미트볼이에요.",
        "tag": "인기 반찬"
    },
    "배추김치": {
        "image": "https://greatsong.github.io/screens/meal/d/5c64fa15e3.webp",
        "category": "반찬",
        "description": "한국 식탁에 빠질 수 없는 김치예요.",
        "tag": "기본 반찬"
    }
}


# 데이터 초기화
if "hearts" not in st.session_state:
    st.session_state.hearts = {menu: 0 for menu in menus}

if "my_vote" not in st.session_state:
    st.session_state.my_vote = None

if "favorite" not in st.session_state:
    st.session_state.favorite = list(menus.keys())[0]

if "reviews" not in st.session_state:
    st.session_state.reviews = []

if "ratings" not in st.session_state:
    st.session_state.ratings = []

if "random_menu" not in st.session_state:
    st.session_state.random_menu = None

if "meal_date" not in st.session_state:
    st.session_state.meal_date = "12월 3일 (목)"


# 메인 제목
st.markdown(f"""
<div class="hero">
    <div class="decoration">{t["decoration"]}</div>
    <div class="hero-title">두근두근 급식실</div>
    <div class="hero-sub">{t["subtitle"]}</div>
    <br>
    <div style="font-size:25px;color:{t["sub"]};">
        (❁´◡`❁)
    </div>
    <br>
    <div style="color:{t["accent"]};">
        {st.session_state.meal_date} · 오늘의 점심
    </div>
    <div class="decoration">꒰ა ♡ ໒꒱</div>
</div>
""", unsafe_allow_html=True)

st.write("")

st.markdown(
    f'<p style="text-align:center;color:{t["sub"]};">'
    '오늘의 급식을 즐겨 보세요! ♡<br>'
    '투표하고, 리뷰하고, 나만의 최애 메뉴도 골라 보세요.'
    '</p>',
    unsafe_allow_html=True
)


# 메뉴 검색 및 필터
st.markdown("## ♡ Today's Menu")

search = st.text_input(
    "⌕ 메뉴 검색",
    placeholder="메뉴 이름을 검색해 보세요!"
)

category = st.selectbox(
    "메뉴 종류",
    ["전체", "밥", "국", "반찬", "디저트"]
)

filtered = []

for menu, info in menus.items():
    if search in menu and (
        category == "전체" or info["category"] == category
    ):
        filtered.append(menu)

if not filtered:
    st.warning("검색 결과가 없어요!")

for menu in filtered:
    col1, col2, col3 = st.columns([1.2, 3, 1.3])

    with col1:
        st.image(menus[menu]["image"], width=85)

    with col2:
        st.markdown(f"**{menu}**")
        st.caption(
            f'{menus[menu]["category"]} · {menus[menu]["tag"]}'
        )

    with col3:
        if st.session_state.my_vote == menu:
            text = "♥ 선택됨"
        else:
            text = "♡ 투표"

        if st.button(text, key=f"vote_{menu}", use_container_width=True):
            previous = st.session_state.my_vote

            if previous == menu:
                st.session_state.hearts[menu] -= 1
                st.session_state.my_vote = None
            else:
                if previous is not None:
                    st.session_state.hearts[previous] -= 1

                st.session_state.hearts[menu] += 1
                st.session_state.my_vote = menu

            st.rerun()

    with st.expander(f"♡ {menu} 자세히 보기"):
        st.image(menus[menu]["image"], width=180)
        st.write(menus[menu]["description"])
        st.write(f'종류: {menus[menu]["category"]}')
        st.write(f'현재 하트: {st.session_state.hearts[menu]}개')

    st.divider()


# 내 투표
st.markdown("## ♡ My Vote")

if st.session_state.my_vote is None:
    st.info("아직 선택한 메뉴가 없어요.")
else:
    st.success(f"내가 선택한 메뉴: {st.session_state.my_vote}")

    if st.button("내 투표 취소하기"):
        st.session_state.hearts[st.session_state.my_vote] -= 1
        st.session_state.my_vote = None
        st.rerun()


# 투표 현황
total = sum(st.session_state.hearts.values())

st.markdown("## ♡ Sweet Vote")

c1, c2, c3 = st.columns(3)

with c1:
    st.metric("전체 하트", f"{total} ♡")

with c2:
    st.metric(
        "투표받은 메뉴",
        f"{sum(1 for v in st.session_state.hearts.values() if v > 0)}개"
    )

with c3:
    st.metric("전체 메뉴", f"{len(menus)}개")

st.subheader("୨୧ 인기 현황")

for menu, count in st.session_state.hearts.items():
    st.write(f"{menu} · {count}표")
    st.progress(count / total if total else 0)


# 순위
st.markdown("## ♡ Best Menu")

ranking = sorted(
    st.session_state.hearts.items(),
    key=lambda x: x[1],
    reverse=True
)

medals = ["🥇", "🥈", "🥉"]

for i, (menu, count) in enumerate(ranking, start=1):
    if i <= 3:
        st.markdown(f"**{medals[i-1]} {i}위 · {menu}**")
    else:
        st.write(f"{i}위 · {menu}")

    st.caption(f"♡ {count}표")

if total:
    st.success(f"현재 1위는 {ranking[0][0]}이에요! ♡")


# 랜덤 추천
st.markdown("## ♡ Lucky Menu")

if st.button("୨୧ 오늘의 랜덤 메뉴 뽑기"):
    st.session_state.random_menu = random.choice(list(menus.keys()))

if st.session_state.random_menu:
    lucky = st.session_state.random_menu
    st.balloons()
    st.markdown(f"### ✨ {lucky}")
    st.image(menus[lucky]["image"], width=200)
    st.caption(menus[lucky]["description"])


# 최애 메뉴
st.markdown("## ♡ My Favorite")

favorite = st.selectbox(
    "가장 기대되는 메뉴는?",
    list(menus.keys()),
    index=list(menus.keys()).index(st.session_state.favorite)
)

st.session_state.favorite = favorite

st.image(menus[favorite]["image"], width=200)
st.success(f"나의 최애 메뉴는 {favorite} ♡")


# 별점
st.markdown("## ♡ Lunch Rating")

rating = st.slider(
    "오늘 급식 만족도",
    min_value=1,
    max_value=5,
    value=5
)

rating_labels = {
    1: "아쉬워요",
    2: "조금 아쉬워요",
    3: "보통이에요",
    4: "맛있어요!",
    5: "최고예요!"
}

st.write(f"⭐ {rating}점 · {rating_labels[rating]}")

if st.button("별점 제출하기"):
    st.session_state.ratings.append(rating)
    st.success("평가가 등록되었어요 ♡")

if st.session_state.ratings:
    average = sum(st.session_state.ratings) / len(st.session_state.ratings)
    st.metric("평균 만족도", f"{average:.1f} / 5.0 ⭐")
    st.caption(f"총 {len(st.session_state.ratings)}개 평가")


# 리뷰
st.markdown("## ♡ Lunch Review")

with st.form("review_form"):
    name = st.text_input("닉네임", value="익명", max_chars=15)
    review = st.text_area(
        "오늘 급식 한 줄 리뷰",
        placeholder="오늘 급식은 어땠나요?"
    )

    submit = st.form_submit_button("리뷰 등록하기")

    if submit:
        if review.strip():
            st.session_state.reviews.append({
                "name": name.strip() or "익명",
                "content": review.strip(),
                "time": datetime.now().strftime("%H:%M")
            })
            st.success("리뷰가 등록되었어요 ♡")
        else:
            st.warning("리뷰를 입력해 주세요!")

st.subheader("୨୧ 친구들의 리뷰")

if st.session_state.reviews:
    for i, item in enumerate(st.session_state.reviews):
        with st.container(border=True):
            st.markdown(f"**♡ {item['name']}**")
            st.caption(item["time"])
            st.write(item["content"])

            if st.button("이 리뷰 삭제", key=f"delete_{i}"):
                st.session_state.reviews.pop(i)
                st.rerun()
else:
    st.caption("아직 리뷰가 없어요.")


# 메뉴 통계
st.markdown("## ♡ Menu Statistics")

most_voted = max(
    st.session_state.hearts,
    key=st.session_state.hearts.get
)

least_voted = min(
    st.session_state.hearts,
    key=st.session_state.hearts.get
)

c1, c2 = st.columns(2)

with c1:
    st.metric("가장 인기 있는 메뉴", most_voted)

with c2:
    st.metric("하트가 가장 적은 메뉴", least_voted)


# 투표 결과 다운로드
st.markdown("## ♡ Download")

csv_data = io.StringIO()
writer = csv.writer(csv_data)

writer.writerow(["메뉴", "종류", "하트"])

for menu, count in st.session_state.hearts.items():
    writer.writerow([
        menu,
        menus[menu]["category"],
        count
    ])

st.download_button(
    "୨୧ 투표 결과 다운로드",
    data=csv_data.getvalue().encode("utf-8-sig"),
    file_name="lunch_results.csv",
    mime="text/csv",
    use_container_width=True
)


# 관리자 기능
st.markdown("## ♡ Manager")

with st.expander("관리자 기능 열기"):
    st.warning("초기화하면 현재 세션의 투표와 리뷰가 모두 사라져요.")

    if st.button("모든 데이터 초기화"):
        st.session_state.hearts = {
            menu: 0 for menu in menus
        }
        st.session_state.my_vote = None
        st.session_state.reviews = []
        st.session_state.ratings = []
        st.session_state.random_menu = None
        st.rerun()


# 푸터
st.markdown(f"""
<div class="footer">
    <div style="font-size:24px;color:{t["accent"]};">
        {t["decoration"]}
    </div>
    <div style="font-size:25px;">
        (❁´◡`❁)
    </div>
    오늘도 행복한 점심시간 보내세요!
    <br>
    ꒰ა Have a lovely day ໒꒱
    <br>
    <span>made with love ♡</span>
</div>
""", unsafe_allow_html=True)
