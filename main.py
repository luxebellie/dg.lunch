
import streamlit as st
import random
import csv
import io

st.set_page_config(
    page_title="두근두근 급식실",
    page_icon="🎀",
    layout="centered"
)

# 디자인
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
    padding-bottom: 3rem;
}

h1, h2, h3 {
    color: #754F50 !important;
    font-family: 'Nanum Myeongjo', serif !important;
}

p, label {
    color: #514C45;
}

.hero {
    background: #FFFDF8;
    border: 1px solid #E5DCD0;
    border-radius: 25px;
    padding: 28px 15px;
    text-align: center;
    box-shadow: 0 4px 15px #ddd5ca55;
}

.hero-title {
    font-family: 'Nanum Myeongjo', serif;
    font-size: 34px;
    color: #A66D7C;
    font-weight: bold;
    margin: 12px 0;
}

.hero-sub {
    color: #75836B;
    font-size: 13px;
    letter-spacing: 3px;
}

.decoration {
    color: #C58B9D;
    font-size: 19px;
}

div.stButton > button {
    background: #E8B7C5;
    color: #603D43;
    border: 1px solid #D9A2B2;
    border-radius: 20px;
    font-weight: bold;
}

div.stButton > button:hover {
    background: #829477;
    color: white;
    border-color: #829477;
}

div[data-testid="stMetric"] {
    background: #FFFDF8;
    border: 1px solid #E6DDD1;
    border-radius: 18px;
    padding: 15px;
}

div[data-testid="stMetricValue"] {
    color: #A66D7C;
}

div[data-testid="stProgressBar"] > div {
    background-color: #E5E8DD;
}

div[data-testid="stProgressBar"] > div > div {
    background-color: #829477;
}

div[data-testid="stAlert"] {
    background: #EDF1E8;
    border: 1px solid #D7E0D0;
    border-radius: 18px;
}

.section-note {
    color: #829477;
    text-align: center;
    letter-spacing: 2px;
    font-size: 13px;
}

.footer {
    text-align: center;
    color: #829477;
    padding: 25px 10px;
    line-height: 2.5;
    font-size: 14px;
}

hr {
    border-color: #E6DDD1;
}
</style>
""", unsafe_allow_html=True)


# 제목
st.markdown("""
<div class="hero">
    <div class="decoration">୨୧ ♡ ୨୧ ♡ ୨୧</div>
    <div class="hero-title">두근두근 급식실</div>
    <div class="hero-sub">LOVELY LUNCH TIME</div>
    <br>
    <div style="color:#829477;font-size:20px;">
        (❁´◡`❁)
    </div>
    <br>
    <div style="color:#A66D7C;">
        12월 3일 (목) · 오늘의 점심
    </div>
    <div class="decoration">꒰ა ♡ ໒꒱</div>
</div>
""", unsafe_allow_html=True)

st.write("")

st.markdown("""
<p style="text-align:center; color:#75836B; line-height:2;">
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


# 투표 데이터 저장
if "hearts" not in st.session_state:
    st.session_state.hearts = {
        menu: 0 for menu in menus
    }

# 내가 투표한 메뉴
if "my_vote" not in st.session_state:
    st.session_state.my_vote = None

# 최애 메뉴
if "favorite" not in st.session_state:
    st.session_state.favorite = list(menus.keys())[0]

# 리뷰 저장
if "reviews" not in st.session_state:
    st.session_state.reviews = []

# 별점 저장
if "ratings" not in st.session_state:
    st.session_state.ratings = []

# 랜덤 추천 결과
if "random_menu" not in st.session_state:
    st.session_state.random_menu = None


# 오늘의 메뉴
st.markdown("### ♡ Today's Menu")

st.markdown(
    '<p class="section-note">୨୧ FRESH & DELICIOUS ୨୧</p>',
    unsafe_allow_html=True
)


# 메뉴 검색
search = st.text_input(
    "⌕ 메뉴 검색하기",
    placeholder="먹고 싶은 메뉴를 검색해 보세요!"
)

# 카테고리 선택
category = st.selectbox(
    "메뉴 종류",
    ["전체", "밥", "국", "반찬", "디저트"]
)

# 검색과 카테고리에 맞는 메뉴만 보여 주기
filtered_menus = []

for menu, info in menus.items():
    search_match = search in menu
    category_match = (
        category == "전체"
        or info["category"] == category
    )

    if search_match and category_match:
        filtered_menus.append(menu)


# 메뉴 목록
if not filtered_menus:
    st.warning("검색 결과가 없어요. 다른 메뉴를 찾아보세요!")

for menu in filtered_menus:

    col1, col2, col3 = st.columns([1.2, 3, 1.3])

    with col1:
        st.image(
            menus[menu]["image"],
            width=85
        )

    with col2:
        st.markdown(f"**{menu}**")
        st.caption(
            f"{menus[menu]['category']} · 오늘의 맛있는 메뉴 ♡"
        )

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

            # 이미 투표한 메뉴를 다시 누르면 취소
            if previous_vote == menu:
                st.session_state.hearts[menu] -= 1
                st.session_state.my_vote = None

            else:
                # 이전 투표가 있으면 먼저 취소
                if previous_vote is not None:
                    st.session_state.hearts[previous_vote] -= 1

                # 새로운 메뉴에 투표
                st.session_state.hearts[menu] += 1
                st.session_state.my_vote = menu

            st.rerun()

    st.divider()


# 투표 취소
st.markdown("### ♡ My Vote")

if st.session_state.my_vote is None:
    st.info("아직 투표하지 않았어요!")
else:
    st.success(
        f"내가 선택한 메뉴: {st.session_state.my_vote}"
    )

    if st.button("투표 취소하기"):
        st.session_state.hearts[st.session_state.my_vote] -= 1
        st.session_state.my_vote = None
        st.rerun()


# 전체 투표 현황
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


# 메뉴별 인기 그래프
st.subheader("୨୧ 메뉴별 인기 현황")

for menu, count in st.session_state.hearts.items():

    st.write(f"{menu} · {count}표")

    progress = (
        count / total_hearts
        if total_hearts > 0
        else 0
    )

    st.progress(progress)


st.divider()


# 인기 메뉴 순위
st.markdown("### ♡ Best Menu")

ranking = sorted(
    st.session_state.hearts.items(),
    key=lambda x: x[1],
    reverse=True
)

medals = ["🥇", "🥈", "🥉"]

for i, (menu, count) in enumerate(ranking, start=1):

    if i <= 3:
        st.markdown(
            f"**{medals[i-1]} {i}위 · {menu}**"
        )
    else:
        st.write(f"{i}위 · {menu}")

    st.caption(f"♡ {count}표")


# 1위 메뉴 강조
if total_hearts > 0:
    top_menu = ranking[0][0]
    top_count = ranking[0][1]

    st.success(
        f"현재 인기 메뉴 1위는 {top_menu}! ♡ ({top_count}표)"
    )


st.divider()


# 랜덤 메뉴 추천
st.markdown("### ♡ Lucky Menu")

st.markdown(
    '<p class="section-note">오늘의 행운 메뉴를 뽑아 보세요!</p>',
    unsafe_allow_html=True
)

if st.button("୨୧ 랜덤 메뉴 뽑기 ୨୧"):
    st.session_state.random_menu = random.choice(
        list(menus.keys())
    )

if st.session_state.random_menu is not None:
    lucky = st.session_state.random_menu

    st.balloons()

    st.markdown(f"## ✨ 오늘의 추천 메뉴는 {lucky}!")

    st.image(
        menus[lucky]["image"],
        width=200
    )


st.divider()


# 최애 메뉴
st.markdown("### ♡ My Favorite")

favorite = st.selectbox(
    "오늘 가장 기대되는 메뉴는?",
    list(menus.keys()),
    index=list(menus.keys()).index(
        st.session_state.favorite
    )
)

st.session_state.favorite = favorite

st.image(
    menus[favorite]["image"],
    width=200
)

st.success(f"나의 최애 메뉴는 {favorite} ♡")


st.divider()


# 급식 별점 평가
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


# 별점 평균
if st.session_state.ratings:
    average = (
        sum(st.session_state.ratings)
        / len(st.session_state.ratings)
    )

    st.metric(
        "평균 만족도",
        f"{average:.1f} / 5.0 ⭐"
    )

    st.caption(
        f"총 {len(st.session_state.ratings)}개의 평가"
    )


st.divider()


# 한 줄 리뷰
st.markdown("### ♡ Lunch Review")

st.write("오늘 급식에 대한 생각을 남겨 주세요!")

with st.form("review_form"):
    review = st.text_area(
        "한 줄 리뷰",
        placeholder="오늘 급식은 어땠나요?"
    )

    review_submit = st.form_submit_button(
        "리뷰 등록하기"
    )

    if review_submit:
        if review.strip():
            st.session_state.reviews.append(review.strip())
            st.success("리뷰가 등록되었어요 ♡")
        else:
            st.warning("리뷰 내용을 입력해 주세요!")


# 등록된 리뷰 보여 주기
st.subheader("୨୧ 친구들의 리뷰")

if st.session_state.reviews:
    for i, review in enumerate(
        reversed(st.session_state.reviews),
        start=1
    ):
        st.info(f"♡ {review}")
else:
    st.caption("아직 등록된 리뷰가 없어요.")


st.divider()


# 투표 결과 다운로드
st.markdown("### ♡ Download Results")

st.write("오늘의 투표 결과를 CSV 파일로 저장할 수 있어요.")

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


st.divider()


# 투표 초기화
st.markdown("### ୨୧ Menu Manager")

if st.button(
    "♡ 모든 투표 초기화",
    use_container_width=True
):
    st.session_state.hearts = {
        menu: 0 for menu in menus
    }

    st.session_state.my_vote = None
    st.session_state.ratings = []
    st.session_state.reviews = []
    st.session_state.random_menu = None

    st.rerun()


# 마지막 장식
st.markdown("""
<div class="footer">
    <div style="font-size:20px; color:#C58B9D;">
        ୨୧ ───── ♡ ───── ୨୧
    </div>
    <div style="font-size:22px;">
        (❁´◡`❁)
    </div>
    오늘도 행복한 점심시간 보내세요!
    <br>
    ꒰ა Have a lovely day ໒꒱
    <br>
    <span style="color:#A66D7C;">
        made with love ♡
    </span>
</div>
""", unsafe_allow_html=True)
