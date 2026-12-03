
import streamlit as st

# -----------------------------------
# 1. 페이지 기본 설정
# -----------------------------------
st.set_page_config(
    page_title="두근두근 급식실",
    page_icon="❤️",
    layout="centered"
)

# -----------------------------------
# 2. 앱 제목
# -----------------------------------
st.title("💗 두근두근 급식실")
st.subheader("12월 3일 (목) 점심 메뉴 🍚")

st.write("오늘의 급식 메뉴에 하트를 눌러 주세요!")

st.divider()

# -----------------------------------
# 3. 급식 메뉴 목록
# -----------------------------------
menus = [
    "친환경잡곡밥",
    "꿀호떡",
    "설렁탕",
    "고등어무조림",
    "시금치나물",
    "미트볼데리야끼볶음",
    "배추김치"
]

# -----------------------------------
# 4. 하트 개수 초기화
# -----------------------------------
# session_state를 사용하면 버튼을 눌러도
# 각 메뉴의 하트 개수가 유지됩니다.
if "hearts" not in st.session_state:
    st.session_state.hearts = {
        menu: 0 for menu in menus
    }

# -----------------------------------
# 5. 메뉴와 하트 버튼 표시
# -----------------------------------
for i, menu in enumerate(menus):

    # 메뉴와 버튼을 나란히 배치합니다.
    col1, col2 = st.columns([5, 1])

    with col1:
        st.write(f"🍴 {menu}")

    with col2:
        # 버튼을 누르면 해당 메뉴의 하트가 1 증가합니다.
        if st.button(
            f"❤️ {st.session_state.hearts[menu]}",
            key=f"heart_{i}",
            use_container_width=True
        ):
            st.session_state.hearts[menu] += 1
            st.rerun()

    st.divider()

# -----------------------------------
# 6. 전체 하트 수 표시
# -----------------------------------
total_hearts = sum(st.session_state.hearts.values())

st.markdown(
    f"<h3 style='text-align:center;'>"
    f"💖 오늘의 총 하트 수 : {total_hearts}"
    f"</h3>",
    unsafe_allow_html=True
)

st.caption("맛있는 급식 먹고 오늘도 행복한 하루 보내세요! 💕")
