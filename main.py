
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
# 2. 배경 및 디자인 설정
# -----------------------------------
st.markdown("""
<style>

/* 전체 배경은 하늘색 */
.stApp {
    background-color: #DDF4FF;
}

/* 제목과 기본 글자 색상 */
h1, h2, h3, p {
    color: #245477;
}

/* 메뉴 전체를 감싸는 하나의 파란색 선택창 */
.menu-container {
    background-color: #1769AA;
    border: 3px solid #0D5594;
    border-radius: 25px;
    padding: 15px;
    margin-top: 10px;
    margin-bottom: 20px;
    box-shadow: 0px 5px 12px rgba(0, 65, 120, 0.2);
}

/* 인기 메뉴 카드 */
.top-card {
    background-color: #1769AA;
    border: 2px solid #0D5594;
    border-radius: 20px;
    padding: 12px;
    margin-bottom: 10px;
}

/* 하트 버튼 */
.stButton button {
    border-radius: 15px;
    background-color: white;
    color: #FF4B75;
    border: 2px solid #FFB6C8;
    font-weight: bold;
}

/* 버튼에 마우스를 올렸을 때 */
.stButton button:hover {
    background-color: #FFE5EE;
    color: #FF2E65;
    border-color: #FF8EAD;
}

/* 구분선 */
hr {
    border-color: #A5D9F5;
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

# 하트 수가 많은 순서대로 정렬
sorted_menus = sorted(
    menus,
    key=lambda menu: st.session_state.hearts[menu["name"]],
    reverse=True
)

# 하트를 받은 메뉴 중 상위 3개 선정
popular_menus = [
    menu for menu in sorted_menus
    if st.session_state.hearts[menu["name"]] > 0
][:3]

if popular_menus:

    medals = ["🥇", "🥈", "🥉"]

    for rank, menu in enumerate(popular_menus):

        st.markdown(
            '<div class="top-card">',
            unsafe_allow_html=True
        )

        col1, col2, col3 = st.columns([1, 4, 2])

        with col1:
            st.markdown(f"### {medals[rank]}")

        with col2:
            st.image(menu["image"], width=65)
            st.markdown(
                f"<p style='color:white; font-weight:bold;'>"
                f"{menu['name']}</p>",
                unsafe_allow_html=True
            )

        with col3:
            st.markdown(
                f"<h3 style='color:white;'>"
                f"❤️ {st.session_state.hearts[menu['name']]}"
                f"</h3>",
                unsafe_allow_html=True
            )

        st.markdown("</div>", unsafe_allow_html=True)

else:
    st.info("아직 하트를 받은 메뉴가 없어요! 첫 하트를 눌러 주세요 ❤️")

st.divider()

# -----------------------------------
# 7. 전체 급식 메뉴 선택창
# -----------------------------------
st.markdown("## 🍱 오늘의 급식 메뉴")
st.write("마음에 드는 메뉴에 하트를 눌러 주세요!")

# 메뉴 전체를 하나의 큰 파란색 박스로 표시
st.markdown(
    '<div class="menu-container">',
    unsafe_allow_html=True
)

# 메뉴 7개를 원래 순서대로 표시
for i, menu in enumerate(menus):

    # 사진, 메뉴 이름, 하트 버튼을 한 줄에 배치
    col1, col2, col3 = st.columns([1.2, 3.8, 1.5])

    # 첫 번째 칸: 음식 사진
    with col1:
        st.image(
            menu["image"],
            width=65
        )

    # 두 번째 칸: 메뉴 이름
    with col2:
        st.markdown(
            f"""
            <div style="
                color: white;
                font-size: 16px;
                font-weight: bold;
                padding-top: 17px;
            ">
                {menu['name']}
            </div>
            """,
            unsafe_allow_html=True
        )

    # 세 번째 칸: 하트 버튼
    with col3:
        if st.button(
            f"❤️ {st.session_state.hearts[menu['name']]}",
            key=f"heart_{i}",
            use_container_width=True
        ):
            # 해당 메뉴의 하트만 1 증가
            st.session_state.hearts[menu["name"]] += 1

            # 변경된 하트 수와 순위를 다시 표시
            st.rerun()

    # 메뉴 사이에 구분선 표시
    if i < len(menus) - 1:
        st.markdown(
            """
            <hr style="
                border: none;
                border-top: 1px solid #6CA9D5;
                margin: 8px 0;
            ">
            """,
            unsafe_allow_html=True
        )

# 파란색 메뉴 선택창 닫기
st.markdown("</div>", unsafe_allow_html=True)

# -----------------------------------
# 8. 전체 하트 수
# -----------------------------------
total_hearts = sum(st.session_state.hearts.values())

st.markdown(
    f"""
    <h3 style="
        text-align: center;
        color: #2476A8;
    ">
        💖 오늘의 총 하트 수 : {total_hearts}
    </h3>
    """,
    unsafe_allow_html=True
)

# -----------------------------------
# 9. 마무리 문구
# -----------------------------------
st.markdown(
    """
    <p style="text-align:center; color:#245477;">
        맛있는 급식 먹고 오늘도 행복한 하루 보내세요! 💕
    </p>
    """,
    unsafe_allow_html=True
)
