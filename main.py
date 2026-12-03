
import streamlit as st

st.set_page_config(
    page_title="두근두근 급식실",
    page_icon="💗",
    layout="centered"
)

# 좋아요와 싫어요 개수 저장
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

if "dislikes" not in st.session_state:
    st.session_state.dislikes = {
        menu: 0 for menu in st.session_state.hearts
    }

# 메뉴 정보와 설명, 농담
menus = [
    {
        "name": "친환경잡곡밥",
        "english": "Eco-friendly Mixed Grain Rice",
        "image": "https://greatsong.github.io/screens/meal/d/c53d23e437.webp",
        "description": "여러 가지 곡물이 모여 만들어진 든든하고 고소한 밥이에요.",
        "joke": "잡곡들이 모여서 회의를 했대요. 오늘도 밥상을 책임지자!"
    },
    {
        "name": "꿀호떡",
        "english": "Sweet Honey Pancake",
        "image": "https://greatsong.github.io/screens/meal/d/59b516dc57.webp",
        "description": "따뜻하고 달콤한 꿀이 들어 있는 인기 간식이에요.",
        "joke": "꿀호떡이 가장 좋아하는 말은? 달콤한 칭찬!"
    },
    {
        "name": "설렁탕",
        "english": "Beef Bone Soup",
        "image": "https://greatsong.github.io/screens/meal/d/5e8289afa5.webp",
        "description": "진하고 따뜻한 국물이 매력적인 든든한 국물 요리예요.",
        "joke": "설렁탕이 추운 날 하는 말은? 나랑 국물 한잔할래?"
    },
    {
        "name": "고등어무조림",
        "english": "Braised Mackerel with Radish",
        "image": "https://greatsong.github.io/screens/meal/d/99642e7234.webp",
        "description": "고등어와 무를 양념에 졸여 만든 짭짤하고 맛있는 반찬이에요.",
        "joke": "고등어가 무에게 말했대요. 우리 오늘 무조건 맛있어지자!"
    },
    {
        "name": "시금치나물",
        "english": "Seasoned Spinach",
        "image": "https://greatsong.github.io/screens/meal/d/84e0a53dd7.webp",
        "description": "시금치를 고소하게 무쳐 만든 초록빛 나물 반찬이에요.",
        "joke": "시금치가 운동을 좋아하는 이유는? 힘이 쑥쑥 나니까!"
    },
    {
        "name": "미트볼데리야끼볶음",
        "english": "Teriyaki Meatball Stir-fry",
        "image": "https://greatsong.github.io/screens/meal/d/9a1ecd6e01.webp",
        "description": "동글동글한 미트볼에 달콤짭짤한 데리야끼 소스를 입힌 요리예요.",
        "joke": "미트볼이 축구를 하면? 골~ 미트볼!"
    },
    {
        "name": "배추김치",
        "english": "Napa Cabbage Kimchi",
        "image": "https://greatsong.github.io/screens/meal/d/5c64fa15e3.webp",
        "description": "아삭하고 새콤한 맛으로 식탁을 완성해 주는 대표 반찬이에요.",
        "joke": "김치가 가장 좋아하는 운동은? 배추 배구!"
    }
]

# 메뉴 설명 열림 상태
if "opened_menu" not in st.session_state:
    st.session_state.opened_menu = None

# 배경 및 디자인
st.markdown("""
<style>
.stApp {
    background-color: #3399FF !important;
}

/* 구름 애니메이션 */
.cloud-area {
    position: fixed;
    inset: 0;
    overflow: hidden;
    pointer-events: none;
    z-index: 0;
}

.cloud {
    position: absolute;
    left: -180px;
    color: white;
    font-size: 65px;
    opacity: 0.85;
    white-space: nowrap;
    animation: moveCloud linear infinite;
}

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

@keyframes moveCloud {
    from {
        transform: translateX(0);
    }
    to {
        transform: translateX(calc(100vw + 360px));
    }
}

/* 메뉴 박스 */
div[data-testid="stVerticalBlockBorderWrapper"] {
    background-color: #1769aa !important;
    border: 3px solid #07549c !important;
    border-radius: 22px !important;
    padding: 20px !important;
}

div[data-testid="stVerticalBlockBorderWrapper"] > div {
    background-color: transparent !important;
}

/* 메뉴 이름 */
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

/* 메뉴 설명 */
.menu-description {
    background-color: rgba(255,255,255,0.90);
    border-radius: 12px;
    padding: 12px;
    margin: 8px 0 14px 0;
    color: #123456;
    font-size: 15px;
}

.menu-divider {
    border: 0;
    border-top: 1px solid rgba(255,255,255,0.65);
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

# 전체 투표 수
total_hearts = sum(st.session_state.hearts.values())
total_dislikes = sum(st.session_state.dislikes.values())

col1, col2 = st.columns(2)

with col1:
    st.metric("💗 전체 좋아요", total_hearts)

with col2:
    st.metric("💔 전체 싫어요", total_dislikes)

# 인기 메뉴 TOP 3
st.markdown("## 🏆 인기 메뉴 TOP 3")

ranking = sorted(
    [
        (
            menu["name"],
            menu["english"],
            st.session_state.hearts[menu["name"]]
        )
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

# 인기 없는 메뉴 TOP 1
st.markdown("## 💔 인기 없는 메뉴 TOP 1")

dislike_ranking = sorted(
    [
        (
            menu["name"],
            menu["english"],
            st.session_state.dislikes[menu["name"]]
        )
        for menu in menus
        if st.session_state.dislikes[menu["name"]] > 0
    ],
    key=lambda x: x[2],
    reverse=True
)

if dislike_ranking:
    name, english, count = dislike_ranking[0]
    st.markdown(
        f"💔 **{name}** ({english}) — 💔 {count}"
    )
else:
    st.info("아직 싫어요를 받은 메뉴가 없어요!")

st.divider()

# 오늘의 메뉴
st.markdown("## 🍽️ 오늘의 메뉴")
st.caption("메뉴 이름이나 사진을 눌러 재미있는 설명을 확인해 보세요!")

with st.container(border=True):
    for i, menu in enumerate(menus):
        name = menu["name"]

        col1, col2, col3, col4 = st.columns([1, 3, 1, 1])

        with col1:
            st.image(menu["image"], width=90)

        with col2:
            # 메뉴 이름 클릭 버튼
            if st.button(
                f"{name} ({menu['english']})",
                key=f"detail_{i}",
                use_container_width=True
            ):
                if st.session_state.opened_menu == name:
                    st.session_state.opened_menu = None
                else:
                    st.session_state.opened_menu = name

        # 좋아요 버튼
        with col3:
            if st.button(
                f"💗 {st.session_state.hearts[name]}",
                key=f"heart_{i}"
            ):
                st.session_state.hearts[name] += 1
                st.rerun()

        # 싫어요 버튼
        with col4:
            if st.button(
                f"💔 {st.session_state.dislikes[name]}",
                key=f"dislike_{i}"
            ):
                st.session_state.dislikes[name] += 1
                st.rerun()

        # 선택한 메뉴의 설명과 농담 표시
        if st.session_state.opened_menu == name:
            st.markdown(
                f"""
                <div class="menu-description">
                    <b>🍽️ 음식 설명</b><br>
                    {menu["description"]}
                    <br><br>
                    <b>😆 오늘의 음식 농담</b><br>
                    {menu["joke"]}
                </div>
                """,
                unsafe_allow_html=True
            )

        # 메뉴 사이 구분선
        if i < len(menus) - 1:
            st.markdown(
                '<hr class="menu-divider">',
                unsafe_allow_html=True
            )
