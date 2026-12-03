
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
# 2. 하늘색 배경 및 디자인 설정
# -----------------------------------
st.markdown("""
<style>
/* 전체 앱 배경을 하늘색으로 변경 */
.stApp {
    background-color: #DDF4FF;
}

/* 제목과 글자 색상 */
h1, h2, h3, p, label {
    color: #245477;
}

/* 메뉴 구역 디자인 */
.menu-box {
    background-color: #F0FAFF;
    border-radius: 15px;
    padding: 10px;
    margin-bottom: 8px;
}

/* 인기 메뉴 구역 디자인 */
.top-box {
    background-color: #B9E7FF;
    border: 2px solid #75C9F5;
    border-radius: 15px;
    padding: 12px;
    margin-bottom: 10px;
}

/* 버튼 디자인 */
.stButton button {
    border-radius: 12px;
    background-color: #FFFFFF;
    color: #FF4B75;
    border: 1px solid #FFB6C8;
    font-weight: bold;
}
</style>
""", unsafe_allow_html=True)

# -----------------------------------
# 3. 앱 제목
# -----------------------------------
st.title("💗 두근두근 급식실")
st.subheader("12월 3일 (목) 점심 메뉴 🍚")

st.write("오늘의 급식 메뉴에 하트를 눌러 주세요!")

st.divider()

# -----------------------------------
# 4. 급식 메뉴와 사진 주소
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
# 5. 하트 개수 초기화
# -----------------------------------
if "hearts" not in st.session_state:
    st.session_state.hearts = {
        menu["name"]: 0 for menu in menus
    }

# -----------------------------------
# 6. 인기 메뉴 TOP 3
# -----------------------------------
st.markdown("## 🏆 인기많은 메뉴 TOP 3")
st.write("친구들이 가장 좋아하는 급식 메뉴는?")

# 하트 개수가 많은 순서대로 정렬합니다.
# 원래 메뉴 목록은 변경하지 않습니다.
sorted_menus = sorted(
    menus,
    key=lambda menu: st.session_state.hearts[menu["name"]],
    reverse=True
)

# 하트가 1개 이상인 메뉴만 인기 메뉴로 선정합니다.
popular_menus = [
    menu for menu in sorted_menus
    if st.session_state.hearts[menu["name"]] > 0
][:3]

if popular_menus:

    for rank, menu in enumerate(popular_menus, start=1):

        col1, col2, col3 = st.columns([1, 4, 2])

        with col1:
            # 인기 순위 표시
            medals = ["🥇", "🥈", "🥉"]
            st.markdown(f"### {medals[rank - 1]}")

        with col2:
            # 인기 메뉴 사진과 이름 표시
            st.image(menu["image"], width=65)
            st.markdown(f"**{menu['name']}**")

        with col3:
            # 현재 하트 수 표시
            st.markdown(
                f"### ❤️ {st.session_state.hearts[menu['name']]}"
            )

        st.divider()

else:
    st.info("아직 하트를 받은 메뉴가 없어요! 첫 번째 하트를 눌러 주세요 ❤️")

st.divider()

# -----------------------------------
# 7. 전체 급식 메뉴
# -----------------------------------
st.markdown("## 🍱 오늘의 급식 메뉴")
st.write("마음에 드는 메뉴에 하트를 눌러 주세요!")

for i, menu in enumerate(menus):

    col1, col2, col3 = st.columns([1, 4, 1])

    # 음식 사진
    with col1:
        st.image(menu["image"], width=75)

    # 메뉴 이름
    with col2:
        st.write("")
        st.markdown(f"**{menu['name']}**")

    # 하트 버튼
    with col3:
        if st.button(
            f"❤️ {st.session_state.hearts[menu['name']]}",
            key=f"heart_{i}",
            use_container_width=True
        ):
            # 해당 메뉴의 하트만 1 증가
            st.session_state.hearts[menu["name"]] += 1

            # 화면 새로 고침
            st.rerun()

    st.divider()

# -----------------------------------
# 8. 전체 하트 수
# -----------------------------------
total_hearts = sum(st.session_state.hearts.values())

st.markdown(
    f"""
    <h3 style="text-align: center; color: #2476A8;">
        💖 오늘의 총 하트 수 : {total_hearts}
    </h3>
    """,
    unsafe_allow_html=True
)

# -----------------------------------
# 9. 마무리 문구
# -----------------------------------
st.markdown(
    "<p style='text-align:center;'>"
    "맛있는 급식 먹고 오늘도 행복한 하루 보내세요! 💕"
    "</p>",
    unsafe_allow_html=True
)
