import streamlit as st

# 1. 페이지 기본 설정
st.set_page_config(
    page_title="두근두근 크리스마스 급식실",
    page_icon="🎄",
    layout="centered",
)

# 🎄 크리스마스 테마 배경 & 카드 스타일 CSS
st.markdown(
    """
    <style>
    /* 전체 배경: 크리스마스 트리 딥그린에서 따뜻한 레드로 이어지는 그라데이션 */
    .stApp {
        background: linear-gradient(135deg, #16422b 0%, #245c3c 50%, #8b1e24 100%);
    }
    
    /* 메인 컨테이너: 눈이 쌓인 포근한 크림 화이트 카드 + 골드 테두리 */
    .block-container {
        background-color: rgba(255, 252, 248, 0.94);
        border-radius: 22px;
        padding: 2.5rem 2rem;
        margin-top: 2rem;
        margin-bottom: 2rem;
        box-shadow: 0 12px 36px rgba(0, 0, 0, 0.35);
        border: 3px solid #d4af37;
    }

    /* 메뉴 담기 버튼: 크리스마스 레드 배경 + 골드 테두리 */
    div.stButton > button {
        background-color: #c82333;
        color: #ffffff;
        border: 2px solid #f1c40f;
        border-radius: 12px;
        font-weight: 700;
        width: 100%;
        transition: all 0.2s ease;
    }
    div.stButton > button:hover {
        background-color: #1e6b3b;
        border-color: #f1c40f;
        color: #ffffff;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# 구버전/신버전 모두 작동하는 새로고침 함수
def safe_rerun():
    if hasattr(st, "rerun"):
        st.rerun()
    else:
        st.experimental_rerun()

# 앱 첫 실행 시 눈 내리는 효과
if "snow_shown" not in st.session_state:
    st.snow()
    st.session_state.snow_shown = True

# 2. 앱 메인 제목과 날짜 안내
st.title("🎄 두근두근 크리스마스 급식실 🎅")
st.subheader("🎁 12월 3일 (목) 산타의 특별 점심 메뉴")
st.write("메뉴 옆의 선물 버튼을 누르면 해당 음식 그림이 하나씩 추가됩니다!")
st.markdown("---")

# 3. 점심 메뉴 정의
menu_items = [
    {"name": "친환경잡곡밥", "icon": "🍚"},
    {"name": "꿀호떡", "icon": "🥞"},
    {"name": "설렁탕", "icon": "🍲"},
    {"name": "고등어무조림", "icon": "🐟"},
    {"name": "시금치나물", "icon": "🥬"},
    {"name": "미트볼데리야끼볶음", "icon": "🧆"},
    {"name": "배추김치", "icon": "🌶️"},
]

# 4. 세션 상태 초기화
if "food_counts" not in st.session_state:
    st.session_state.food_counts = {item["name"]: 0 for item in menu_items}

# 5. 메뉴 출력 및 버튼
for item in menu_items:
    menu_name = item["name"]
    food_icon = item["icon"]
    current_count = st.session_state.food_counts[menu_name]

    col1, col2 = st.columns([3, 1.2])

    with col1:
        st.markdown(f"### {menu_name}")
        if current_count > 0:
            st.markdown(f"## {food_icon * current_count}")

    with col2:
        button_label = f"{food_icon} 담기 ({current_count})"
        if st.button(button_label, key=f"btn_{menu_name}"):
            st.session_state.food_counts[menu_name] += 1
            safe_rerun()

    st.markdown("---")

# 6. 하단 정보 표시 구역
st.markdown("## 🦌 담긴 음식 현황")
total_foods = sum(st.session_state.food_counts.values())

if total_foods > 0:
    max_count = max(st.session_state.food_counts.values())
    top_items = [
        item for item in menu_items
        if st.session_state.food_counts[item["name"]] == max_count
    ]

    info_col1, info_col2 = st.columns([1, 1])

    with info_col1:
        st.metric(label="🏆 산타의 선택 (최다 담기)", value=f"{max_count}개")

    with info_col2:
        top_names = ", ".join([item["name"] for item in top_items])
        st.write(f"해당 메뉴: **{top_names}**")

    st.info("🎄 가장 많이 담긴 음식 그림:")
    best_food_icons = "".join([item["icon"] * max_count for item in top_items])
    st.markdown(f"<h1 style='text-align: center;'>{best_food_icons}</h1>", unsafe_allow_html=True)
else:
    st.info("🍽️ 아직 식판이 비어있어요. 크리스마스 메뉴를 담아주세요!")

st.markdown("---")

# 7. 하단 버튼 구역
bottom_col1, bottom_col2 = st.columns([3, 1])

with bottom_col1:
    if st.button("🔄 모든 음식 비우기"):
        st.session_state.food_counts = {item["name"]: 0 for item in menu_items}
        safe_rerun()

with bottom_col2:
    if st.button("❄️ 눈 내리기"):
        st.snow()
