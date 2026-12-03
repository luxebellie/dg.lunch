
import streamlit as st
import random
import csv
import io

st.set_page_config(
    page_title="두근두근 급식실",
    page_icon="🎀",
    layout="centered"
)

# 테마 설정
themes = {
    "🎀 기본 코케트": {
        "bg": "#F8F6F0",
        "card": "#FFFDF8",
        "pink": "#E8B7C5",
        "accent": "#A66D7C",
        "green": "#829477",
        "text": "#514C45",
        "border": "#E5DCD0",
        "decoration": "୨୧ ♡ ୨୧ ♡ ୨୧",
        "subtitle": "LOVELY LUNCH TIME"
    },
    "🕯️ 고급 코케트": {
        "bg": "#EDE8DF",
        "card": "#FAF7F0",
        "pink": "#C9B69C",
        "accent": "#78634F",
        "green": "#8B8870",
        "text": "#403A34",
        "border": "#D4C8B7",
        "decoration": "✧･ﾟ: *✧･ﾟ:*",
        "subtitle": "ELEGANT LUNCH CLUB"
    },
    "🎄 크리스마스": {
        "bg": "#F5F1E9",
        "card": "#FFFCF6",
        "pink": "#D9A6AD",
        "accent": "#A74748",
        "green": "#647B60",
        "text": "#443D38",
        "border": "#DCCFC1",
        "decoration": "୨୧ ✧ 🎄 ✧ ୨୧",
        "subtitle": "MERRY CHRISTMAS"
    },
    "🎃 할로윈": {
        "bg": "#F1EAE3",
        "card": "#FFF9F1",
        "pink": "#D5A17C",
        "accent": "#80513F",
        "green": "#77745B",
        "text": "#40352F",
        "border": "#DCC8B6",
        "decoration": "୨୧ ☾ ✧ ☽ ୨୧",
        "subtitle": "SPOOKY BUT LOVELY"
    },
    "🌸 봄": {
        "bg": "#FBF3F0",
        "card": "#FFFCFA",
        "pink": "#EABCC8",
        "accent": "#C17F91",
        "green": "#91A887",
        "text": "#574A4A",
        "border": "#EBD9D7",
        "decoration": "୨୧ 🌸 ♡ 🌷 ୨୧",
        "subtitle": "BLOOMING SPRING"
    },
    "🫧 여름": {
        "bg": "#EFF7F5",
        "card": "#FCFFFF",
        "pink": "#A9D6D0",
        "accent": "#568F91",
        "green": "#82A99B",
        "text": "#405657",
        "border": "#D0E5E1",
        "decoration": "୨୧ 🫧 ♡ ✧ ୨୧",
        "subtitle": "SWEET SUMMER"
    },
    "🍂 가을": {
        "bg": "#F5EFE7",
        "card": "#FFFAF2",
        "pink": "#D6B5A1",
        "accent": "#A16F54",
        "green": "#8A8B68",
        "text": "#514338",
        "border": "#E2D4C3",
        "decoration": "୨୧ 🍂 ♡ ✧ ୨୧",
        "subtitle": "AUTUMN DAYS"
    },
    "❄️ 겨울": {
        "bg": "#EFF1F6",
        "card": "#FCFCFF",
        "pink": "#C5C9DF",
        "accent": "#777EAA",
        "green": "#91A7A8",
        "text": "#44495D",
        "border": "#D8DCEA",
        "decoration": "୨୧ ❄️ ♡ ✧ ୨୧",
        "subtitle": "WINTER WONDERLAND"
    },
    "🐱 고양이": {
        "bg": "#F5F0F1",
        "card": "#FFFBFC",
        "pink": "#E5B9C9",
        "accent": "#98758B",
        "green": "#A0A58F",
        "text": "#51454F",
        "border": "#E8D9E0",
        "decoration": "ฅ^•ﻌ•^ฅ ♡ ୨୧",
        "subtitle": "MEOW MEOW LUNCH"
    },
    "🐶 강아지": {
        "bg": "#F7F1E9",
        "card": "#FFFCF6",
        "pink": "#E7C2B0",
        "accent": "#A87963",
        "green": "#9BA17C",
        "text": "#51463D",
        "border": "#E8D9C9",
        "decoration": "૮₍ ˶ᵔ ᵕ ᵔ˶ ₎ა ♡",
        "subtitle": "HAPPY PUPPY TIME"
    }
}

# 테마 선택
if "theme" not in st.session_state:
    st.session_state.theme = "🎀 기본 코케트"

left, right = st.columns([3, 2])

with right:
    selected_theme = st.selectbox(
        "୨୧ Theme",
        list(themes.keys()),
        index=list(themes.keys()).index(st.session_state.theme),
        key="theme_selector"
    )

st.session_state.theme = selected_theme
theme = themes[selected_theme]


# 테마별 디자인
st.markdown(f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Gowun+Dodum&family=Nanum+Myeongjo:wght@700&display=swap');

.stApp {{
    background: {theme["bg"]};
    font-family: 'Gowun Dodum', sans-serif;
}}

.block-container {{
    max-width: 780px;
    padding-top: 1rem;
    padding-bottom: 3rem;
}}

h1, h2, h3 {{
    color: {theme["accent"]} !important;
    font-family: 'Nanum Myeongjo', serif !important;
}}

p, label {{
    color: {theme["text"]};
}}

.hero {{
    background: {theme["card"]};
    border: 1px solid {theme["border"]};
    border-radius: 25px;
    padding: 28px 15px;
    text-align: center;
    box-shadow: 0 4px 15px #0000000A;
}}

.hero-title {{
    font-family: 'Nanum Myeongjo', serif;
    font-size: 34px;
    color: {theme["accent"]};
    font-weight: bold;
    margin: 12px 0;
}}

.hero-sub {{
    color: {theme["green"]};
    font-size: 13px;
    letter-spacing: 3px;
}}

.decoration {{
    color: {theme["pink"]};
    font-size: 19px;
}}

div.stButton > button {{
    background: {theme["pink"]};
    color: {theme["text"]};
    border: 1px solid {theme["border"]};
    border-radius: 20px;
    font-weight: bold;
    transition: 0.2s;
}}

div.stButton > button:hover {{
    background: {theme["accent"]};
    color: white;
    border-color: {theme["accent"]};
}}

div[data-testid="stMetric"] {{
    background: {theme["card"]};
    border: 1px solid {theme["border"]};
    border-radius: 18px;
    padding: 15px;
}}

div[data-testid="stMetricValue"] {{
    color: {theme["accent"]};
}}

div[data-testid="stProgressBar"] > div {{
    background-color: {theme["border"]};
}}

div[data-testid="stProgressBar"] > div > div {{
    background-color: {theme["green"]};
}}

div[data-testid="stAlert"] {{
    background: {theme["card"]};
    border: 1px solid {theme["border"]};
    border-radius: 18px;
}}

.section-note {{
    color: {theme["green"]};
    text-align: center;
    letter-spacing: 2px;
    font-size: 13px;
}}

.footer {{
    text-align: center;
    color: {theme["green"]};
    padding: 25px 10px;
    line-height: 2.5;
    font-size: 14px;
}}

hr {{
    border-color: {theme["border"]};
}}
</style>
""", unsafe_allow_html=True)


# 제목
st.markdown(f"""
<div class="hero">
    <div class="decoration">{theme["decoration"]}</div>
    <div class="hero-title">두근두근 급식실</div>
    <div class="hero-sub">{theme["subtitle"]}</div>
    <br>
    <div style="color:{theme["green"]};font-size:22px;">
        (❁´◡`❁)
    </div>
    <br>
    <div style="color:{theme["accent"]};">
        12월 3일 (목) · 오늘의 점심
    </div>
    <div class="decoration">꒰ა ♡ ໒꒱</div>
</div>
""", unsafe_allow_html=True)

st.write("")

st.markdown("""
<p style="text-align:center; line-height:2;">
    ୨୧ 오늘의 급식을 즐겨 보세요! ୨୧<br>
    투표하고, 평가하고, 나만의 최애 메뉴도 골라 보세요 ♡
</p>
""", unsafe_allow_html=True)


# 메뉴 정보
menus = {
    "친환경잡곡밥": {
        "image": "https://greatsong.github.io/screens/meal/d/c53d23e437.webp",
        "category": "밥"
    },
    "꿀호떡": {
        "image": "https://greatsong.github.io/screens/meal/d/59b516dc57.webp",
        "category": "디저트"
    },
    "설렁탕": {
        "image": "https://greatsong.github.io/screens/meal/d/5e8289afa5.webp",
        "category": "국"
    },
    "고등어무조림": {
        "image": "https://greatsong.github.io/screens/meal/d/99642e7234.webp",
        "category": "반찬"
    },
    "시금치나물": {
        "image": "https://greatsong.github.io/screens/meal/d/84e0a53dd7.webp",
        "category": "반찬"
    },
    "미트볼데리야끼볶음": {
        "image": "https://greatsong.github.io/screens/meal/d/9a1ecd6e01.webp",
        "category": "반찬"
    },
    "배추김치": {
        "image": "https://greatsong.github.io/screens/meal/d/5c64fa15e3.webp",
        "category": "반찬"
    }
}


# 데이터 저장
if "hearts" not in st.session_state:
    st.session_state.hearts = {
        menu: 0 for menu in menus
    }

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


# 오늘의 메뉴
st.markdown("### ♡ Today's Menu")

st.markdown(
    '<p class="section-note">୨୧ FRESH & DELICIOUS ୨୧</p>',
    unsafe_allow_html=True
)

search = st.text_input(
    "⌕ 메뉴 검색하기",
    placeholder="먹고 싶은 메뉴를 검색해 보세요!"
)

category = st.selectbox(
    "메뉴 종류",
    ["전체", "밥", "국", "반찬", "디저트"]
)

filtered_menus = []

for menu, info in menus.items():
    search_match = search in menu
    category_match = (
        category == "전체"
        or info["category"] == category
    )

    if search_match and category_match:
        filtered_menus.append(menu)

if not filtered_menus:
    st.warning("검색 결과가 없어요. 다른 메뉴를 찾아보세요!")

for menu in filtered_menus:
    col1, col2, col3 = st.columns([1.2, 3, 1.3])

    with col1:
        st.image(menus[menu]["image"], width=85)

    with col2:
        st.markdown(f"**{menu}**")
        st.caption(f'{menus[menu]["category"]} · 오늘의 맛있는 메뉴 ♡')

    with col3:
        if st.session_state.my_vote == menu:
            button_text = "♥ 내 투표"
        else:
            button_text = "♡ 투표하기"

        if st.button(
            button_text,
            key=f"vote_{menu}",
            use_container_width=True
        ):
            previous_vote = st.session_state.my_vote

            if previous_vote == menu:
                st.session_state.hearts[menu] -= 1
                st.session_state.my_vote = None
            else:
                if previous_vote is not None:
                    st.session_state.hearts[previous_vote] -= 1

                st.session_state.hearts[menu] += 1
                st.session_state.my_vote = menu

            st.rerun()

    st.divider()


# 내 투표
st.markdown("### ♡ My Vote")

if st.session_state.my_vote is None:
    st.info("아직 투표하지 않았어요!")
else:
    st.success(f"내가 선택한 메뉴: {st.session_state.my_vote}")

    if st.button("투표 취소하기"):
        st.session_state.hearts[st.session_state.my_vote] -= 1
        st.session_state.my_vote = None
        st.rerun()


# 투표 현황
total_hearts = sum(st.session_state.hearts.values())

st.markdown("### ♡ Sweet Vote")

col1, col2 = st.columns(2)

with col1:
    st.metric("전체 하트", f"{total_hearts} ♡")

with col2:
    participated = sum(
        1 for count in st.session_state.hearts.values()
        if count > 0
    )
    st.metric("투표받은 메뉴", f"{participated} / 7")

st.subheader("୨୧ 메뉴별 인기 현황")

for menu, count in st.session_state.hearts.items():
    st.write(f"{menu} · {count}표")

    progress = count / total_hearts if total_hearts > 0 else 0
    st.progress(progress)


# 인기 순위
st.divider()
st.markdown("### ♡ Best Menu")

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

if total_hearts > 0:
    top_menu = ranking[0][0]
    top_count = ranking[0][1]
    st.success(f"현재 인기 메뉴 1위는 {top_menu}! ♡ ({top_count}표)")


# 랜덤 추천
st.divider()
st.markdown("### ♡ Lucky Menu")

st.markdown(
    '<p class="section-note">오늘의 행운 메뉴를 뽑아 보세요!</p>',
    unsafe_allow_html=True
)

if st.button("୨୧ 랜덤 메뉴 뽑기 ୨୧"):
    st.session_state.random_menu = random.choice(list(menus.keys()))

if st.session_state.random_menu is not None:
    lucky = st.session_state.random_menu
    st.balloons()
    st.markdown(f"## ✨ 오늘의 추천 메뉴는 {lucky}!")
    st.image(menus[lucky]["image"], width=200)


# 최애 메뉴
st.divider()
st.markdown("### ♡ My Favorite")

favorite = st.selectbox(
    "오늘 가장 기대되는 메뉴는?",
    list(menus.keys()),
    index=list(menus.keys()).index(st.session_state.favorite)
)

st.session_state.favorite = favorite
st.image(menus[favorite]["image"], width=200)
st.success(f"나의 최애 메뉴는 {favorite} ♡")


# 별점 평가
st.divider()
st.markdown("### ♡ Lunch Rating")

st.write("오늘 급식은 얼마나 만족스러웠나요?")

rating = st.slider(
    "오늘의 만족도",
    min_value=1,
    max_value=5,
    value=5,
    step=1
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
    st.success("소중한 평가가 등록되었어요 ♡")

if st.session_state.ratings:
    average = sum(st.session_state.ratings) / len(st.session_state.ratings)

    st.metric("평균 만족도", f"{average:.1f} / 5.0 ⭐")
    st.caption(f"총 {len(st.session_state.ratings)}개의 평가")


# 리뷰
st.divider()
st.markdown("### ♡ Lunch Review")

with st.form("review_form"):
    review = st.text_area(
        "한 줄 리뷰",
        placeholder="오늘 급식은 어땠나요?"
    )

    review_submit = st.form_submit_button("리뷰 등록하기")

    if review_submit:
        if review.strip():
            st.session_state.reviews.append(review.strip())
            st.success("리뷰가 등록되었어요 ♡")
        else:
            st.warning("리뷰 내용을 입력해 주세요!")

st.subheader("୨୧ 친구들의 리뷰")

if st.session_state.reviews:
    for review in reversed(st.session_state.reviews):
        st.info(f"♡ {review}")
else:
    st.caption("아직 등록된 리뷰가 없어요.")


# 투표 결과 다운로드
st.divider()
st.markdown("### ♡ Download Results")

csv_data = io.StringIO()
writer = csv.writer(csv_data)

writer.writerow(["메뉴", "카테고리", "하트 수"])

for menu, count in st.session_state.hearts.items():
    writer.writerow([
        menu,
        menus[menu]["category"],
        count
    ])

st.download_button(
    label="୨୧ 투표 결과 다운로드",
    data=csv_data.getvalue().encode("utf-8-sig"),
    file_name="lunch_vote_results.csv",
    mime="text/csv",
    use_container_width=True
)


# 초기화
st.divider()
st.markdown("### ୨୧ Menu Manager")

if st.button("♡ 모든 투표 및 리뷰 초기화", use_container_width=True):
    st.session_state.hearts = {
        menu: 0 for menu in menus
    }
    st.session_state.my_vote = None
    st.session_state.ratings = []
    st.session_state.reviews = []
    st.session_state.random_menu = None
    st.rerun()


# 마지막 장식
st.markdown(f"""
<div class="footer">
    <div style="font-size:20px;">
        {theme["decoration"]}
    </div>
    <div style="font-size:22px;">
        (❁´◡`❁)
    </div>
    오늘도 행복한 점심시간 보내세요!
    <br>
    ꒰ა Have a lovely day ໒꒱
    <br>
    <span style="color:{theme["accent"]};">
        made with love ♡
    </span>
</div>
""", unsafe_allow_html=True)
