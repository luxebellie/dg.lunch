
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
        {decoration["face"]}
    </div>
    오늘도 행복한 점심시간 보내세요!
    <br>
    ꒰ა Have a lovely day ໒꒱
    <br>
    <span>made with love ♡</span>
</div>
""", unsafe_allow_html=True)
