
import streamlit as st

st.set_page_config(
    page_title="두근두근 급식실",
    page_icon="💗",
    layout="centered"
)

# 제목
st.title("💗 두근두근 급식실")
st.subheader("12월 3일 (목) 점심 메뉴")
st.write("오늘 가장 좋아하는 급식 메뉴에 하트를 눌러 주세요!")

st.divider()

# 급식 메뉴 목록
menus = [
    "친환경잡곡밥",
    "꿀호떡",
    "설렁탕",
    "고등어무조림",
    "시금치나물",
    "미트볼데리야끼볶음",
    "배추김치"
]

# 하트 수 저장
if "hearts" not in st.session_state:
    st.session_state.hearts = {
        menu: 0 for menu in menus
    }

# 최애 메뉴 저장
if "favorite" not in st.session_state:
    st.session_state.favorite = menus[0]

# 메뉴별 하트 버튼
st.subheader("🍽️ 오늘의 급식")

for menu in menus:
    col1, col2 = st.columns([4, 1])

    with col1:
        st.write(f"🍴 {menu}")

    with col2:
        if st.button(
            f"❤️ {st.session_state.hearts[menu]}",
            key=menu
        ):
            st.session_state.hearts[menu] += 1
            st.rerun()

    st.divider()

# 전체 하트 수 계산
total_hearts = sum(st.session_state.hearts.values())

# 전체 투표 현황
st.subheader("💗 전체 투표 현황")
st.metric("전체 하트 수", f"{total_hearts}개")

# 메뉴별 투표 그래프
st.write("📊 메뉴별 인기 현황")

for menu, count in st.session_state.hearts.items():
    st.write(f"{menu} ({count}개)")

    # 전체 하트 수가 0일 때 오류가 나지 않도록 설정
    if total_hearts == 0:
        progress = 0
    else:
        progress = count / total_hearts

    st.progress(progress)

st.divider()

# 인기 메뉴 순위
st.subheader("🏆 오늘의 인기 메뉴 순위")

ranking = sorted(
    st.session_state.hearts.items(),
    key=lambda x: x[1],
    reverse=True
)

for i, (menu, count) in enumerate(ranking, start=1):
    if i == 1:
        st.write(f"🥇 {i}위 {menu} - {count}개")
    elif i == 2:
        st.write(f"🥈 {i}위 {menu} - {count}개")
    elif i == 3:
        st.write(f"🥉 {i}위 {menu} - {count}개")
    else:
        st.write(f"{i}위 {menu} - {count}개")

st.divider()

# 나의 최애 메뉴 선택
st.subheader("💝 나의 최애 메뉴")

favorite = st.selectbox(
    "오늘 가장 기대되는 메뉴는?",
    menus,
    index=menus.index(st.session_state.favorite)
)

st.session_state.favorite = favorite

st.success(f"나의 최애 메뉴는 💗 {favorite}!")

st.divider()

# 안내 문구
st.caption("두근두근 급식실 💗 맛있는 점심시간 보내세요!")
