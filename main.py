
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

