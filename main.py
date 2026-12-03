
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
# 3. 급식 메뉴와 음식 사진 주소
# -----------------------------------
menus = [
    {
        "name": "친환경잡곡밥",
        "image": "https://greatsong.github.io/screens/meal/d/c53d23e437.webp"
    },
    {
        "name": "꿀호떡",
        "image": "https://greatsong.github.io/screens/meal/d/59b516dc57.webp"
    },
    {
        "name": "설렁탕",
        "image": "https://greatsong.github.io/screens/meal/d/5e8289afa5.webp"
    },
    {
        "name": "고등어무조림",
        "image": "https://greatsong.github.io/screens/meal/d/99642e7234.webp"
    },
    {
        "name": "시금치나물",
        "image": "https://greatsong.github.io/screens/meal/d/84e0a53dd7.webp"
    },
    {
        "name": "미트볼데리야끼볶음",
        "image": "https://greatsong.github.io/screens/meal/d/9a1ecd6e01.webp"
    },
    {
        "name": "배추김치",
        "image": "https://greatsong.github.io/screens/meal/d/5c64fa15e3.webp"
    }
]

# -----------------------------------
# 4. 하트 개수 초기화
# -----------------------------------
# session_state를 사용하면 버튼을 눌러도
# 현재 세션 동안 하트 개수가 유지됩니다.
if "hearts" not in st.session_state:
    st.session_state.hearts = {
        menu["name"]: 0 for menu in menus
    }

# -----------------------------------
# 5. 메뉴 사진, 이름, 하트 버튼 표시
# -----------------------------------
for i, menu in enumerate(menus):

    # 세 개의 칸으로 나누어 한 줄에 표시합니다.
    col1, col2, col3 = st.columns([1, 4, 1])

    # 첫 번째 칸: 음식 사진
    with col1:
        st.image(
            menu["image"],
            width=75
        )

    # 두 번째 칸: 메뉴 이름
    with col2:
        st.write("")
        st.markdown(f"**{menu['name']}**")

    # 세 번째 칸: 하트 버튼
    with col3:
        if st.button(
            f"❤️ {st.session_state.hearts[menu['name']]}",
            key=f"heart_{i}",
            use_container_width=True
        ):
            # 해당 메뉴의 하트만 1 증가시킵니다.
            st.session_state.hearts[menu["name"]] += 1

            # 화면을 새로 고쳐 변경된 숫자를 보여 줍니다.
            st.rerun()

    st.divider()

# -----------------------------------
# 6. 전체 하트 수 표시
# -----------------------------------
total_hearts = sum(st.session_state.hearts.values())

st.markdown(
    f"""
    <h3 style="text-align: center;">
        💖 오늘의 총 하트 수 : {total_hearts}
    </h3>
    """,
    unsafe_allow_html=True
)

# -----------------------------------
# 7. 마무리 문구
# -----------------------------------
st.caption("맛있는 급식 먹고 오늘도 행복한 하루 보내세요! 💕")
