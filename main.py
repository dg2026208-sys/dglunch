
import streamlit as st

st.set_page_config(
    page_title="두근두근 급식실",
    page_icon="💗",
    layout="centered"
)

# 하트 개수 저장
if "hearts" not in st.session_state:
    st.session_state.hearts = {
        "친환경잡곡밥": 0,
        "꿀호떡": 0,
        "설렁탕": 0,
        "고등어무조림": 0,
        "시금치나물": 0,
        "미트볼데리야끼볶음": 0,
        "배추김치": 0
    }

# 메뉴와 영어 이름, 사진 주소
menus = [
    {
        "name": "친환경잡곡밥",
        "english": "Eco-friendly Mixed Grain Rice",
        "image": "https://greatsong.github.io/screens/meal/d/c53d23e437.webp"
    },
    {
        "name": "꿀호떡",
        "english": "Sweet Honey Pancake",
        "image": "https://greatsong.github.io/screens/meal/d/59b516dc57.webp"
    },
    {
        "name": "설렁탕",
        "english": "Beef Bone Soup",
        "image": "https://greatsong.github.io/screens/meal/d/5e8289afa5.webp"
    },
    {
        "name": "고등어무조림",
        "english": "Braised Mackerel with Radish",
        "image": "https://greatsong.github.io/screens/meal/d/99642e7234.webp"
    },
    {
        "name": "시금치나물",
        "english": "Seasoned Spinach",
        "image": "https://greatsong.github.io/screens/meal/d/84e0a53dd7.webp"
    },
    {
        "name": "미트볼데리야끼볶음",
        "english": "Teriyaki Meatball Stir-fry",
        "image": "https://greatsong.github.io/screens/meal/d/9a1ecd6e01.webp"
    },
    {
        "name": "배추김치",
        "english": "Napa Cabbage Kimchi",
        "image": "https://greatsong.github.io/screens/meal/d/5c64fa15e3.webp"
    }
]

# 배경과 구름 애니메이션 디자인
st.markdown("""
<style>
.stApp {
    background-color: #d9f1ff;
}

/* 구름이 움직이는 넓은 배경 영역 */
.cloud-area {
    position: fixed;
    top: 0;
    left: 0;
    width: 100%;
    height: 100%;
    overflow: hidden;
    pointer-events: none;
    z-index: 0;
}

/* 구름 모양과 움직임 */
.cloud {
    position: absolute;
    color: white;
    font-size: 65px;
    opacity: 0.85;
    white-space: nowrap;
    animation: moveCloud 45s linear infinite;
}

/* 구름마다 다른 높이와 속도 */
.cloud:nth-child(1) {
    top: 10%;
    animation-duration: 48s;
}

.cloud:nth-child(2) {
    top: 28%;
    animation-duration: 65s;
    animation-delay: -25s;
    font-size: 85px;
}

.cloud:nth-child(3) {
    top: 52%;
    animation-duration: 58s;
    animation-delay: -40s;
    font-size: 55px;
}

.cloud:nth-child(4) {
    top: 75%;
    animation-duration: 72s;
    animation-delay: -15s;
    font-size: 75px;
}

/* 왼쪽 바깥에서 오른쪽 바깥으로 이동 */
@keyframes moveCloud {
    from {
        transform: translateX(-180px);
    }
    to {
        transform: translateX(calc(100vw + 180px));
    }
}

/* 앱 내용은 구름 앞에 표시 */
[data-testid="stAppViewContainer"] > .main {
    position: relative;
    z-index: 1;
}

/* 메뉴 창 */
div[data-testid="stVerticalBlockBorderWrapper"] {
    background-color: rgba(20, 100, 175, 0.82);
    border: 2px solid #1769aa;
    border-radius: 20px;
    padding: 18px;
}

/* 메뉴 글씨 */
.menu-name {
    color: black;
    font-size: 19px;
    font-weight: bold;
}

.menu-english {
    color: black;
    font-size: 14px;
    margin-left: 7px;
}
</style>

<div class="cloud-area">
    <div class="cloud">☁️</div>
    <div class="cloud">☁️</div>
    <div class="cloud">☁️</div>
    <div class="cloud">☁️</div>
</div>
""", unsafe_allow_html=True)

# 제목
st.title("💗 두근두근 급식실")
st.subheader("12월 3일 (목) 점심 메뉴 🍚")

# 전체 하트 수
total_hearts = sum(st.session_state.hearts.values())
st.metric("💗 전체 하트 수", total_hearts)

# 인기 메뉴 TOP 3
st.markdown("## 🏆 인기 메뉴 TOP 3")

ranking = sorted(
    [
        (menu["name"], menu["english"], st.session_state.hearts[menu["name"]])
        for menu in menus
        if st.session_state.hearts[menu["name"]] > 0
    ],
    key=lambda x: x[2],
    reverse=True
)[:3]

if ranking:
    medals = ["🥇", "🥈", "🥉"]
    for i, (name, english, count) in enumerate(ranking):
        st.markdown(
            f"{medals[i]} **{name}** ({english}) — 💗 {count}"
        )
else:
    st.info("아직 하트를 받은 메뉴가 없어요!")

st.divider()

# 오늘의 메뉴
st.markdown("## 🍽️ 오늘의 메뉴")

with st.container(border=True):
    for i, menu in enumerate(menus):
        col1, col2, col3 = st.columns([1, 3, 1])

        with col1:
            st.image(menu["image"], width=90)

        with col2:
            st.markdown(
                f"""
                <div class="menu-name">
                    {menu["name"]}
                    <span class="menu-english">({menu["english"]})</span>
                </div>
                """,
                unsafe_allow_html=True
            )

        with col3:
            if st.button(
                f"💗 {st.session_state.hearts[menu['name']]}",
                key=f"heart_{i}"
            ):
                st.session_state.hearts[menu["name"]] += 1
                st.rerun()

        # 메뉴 사이 구분선
        if i < len(menus) - 1:
            st.markdown(
                "<hr style='border: 0; border-top: 1px solid rgba(255,255,255,0.5);'>",
                unsafe_allow_html=True
            )
