import streamlit as st

# 1. 페이지 기본 설정 (브라우저 탭 제목 및 아이콘)
st.set_page_config(
    page_title="두근두근 급식실",
    page_icon="🍱",
    layout="centered",
)

# 2. 앱 메인 제목과 날짜 안내
st.title("🍱 두근두근 급식실")
st.subheader("📅 12월 3일 (목) 점심 메뉴")
st.write("메뉴 옆의 버튼을 누르면 해당 음식 그림이 하나씩 추가됩니다!")

st.divider()  # 화면을 깔끔하게 나누는 가로 구분선

# 3. 점심 메뉴와 각 메뉴를 표현할 음식 그림(이모지) 정의
menu_items = [
    {"name": "친환경잡곡밥", "icon": "🍚"},
    {"name": "꿀호떡", "icon": "🥞"},
    {"name": "설렁탕", "icon": "🍲"},
    {"name": "고등어무조림", "icon": "🐟"},
    {"name": "시금치나물", "icon": "🥬"},
    {"name": "미트볼데리야끼볶음", "icon": "🧆"},
    {"name": "배추김치", "icon": "🌶️"},
]

# 4. 세션 상태(session_state) 초기화
# 스트림릿은 버튼을 누를 때마다 코드가 위에서부터 다시 실행됩니다.
# 추가된 음식 개수가 사라지지 않도록 저장 공간을 만듭니다.
if "food_counts" not in st.session_state:
    st.session_state.food_counts = {item["name"]: 0 for item in menu_items}

# 5. 각 메뉴를 한 줄씩 화면에 표시하고 버튼 및 음식 그림 출력
for item in menu_items:
    menu_name = item["name"]
    food_icon = item["icon"]
    current_count = st.session_state.food_counts[menu_name]

    # 한 줄을 왼쪽(메뉴 이름 + 추가된 음식 그림)과 오른쪽(추가 버튼)으로 나눕니다.
    col1, col2 = st.columns([3, 1.2])

    with col1:
        # 메뉴 이름을 글자로 출력
        st.markdown(f"### {menu_name}")

        # 추가된 개수만큼 음식 그림(이모지)을 이어서 화면에 표시
        if current_count > 0:
            st.markdown(f"## {food_icon * current_count}")

    with col2:
        # 버튼 라벨에 음식 아이콘과 현재 추가된 음식 수를 표시
        # key 값은 각 버튼이 서로 다른 버튼임을 구분하기 위해 꼭 필요합니다.
        button_label = f"{food_icon} 담기 ({current_count})"
        if st.button(button_label, key=f"btn_{menu_name}", use_container_width=True):
            # 버튼을 클릭하면 해당 메뉴의 음식 수를 1 증가시킵니다.
            st.session_state.food_counts[menu_name] += 1
            # 변경된 개수를 버튼과 화면에 즉시 반영하기 위해 새로고침합니다.
            st.rerun()

    st.divider()  # 메뉴별 구분선

# 6. 하단 정보 표시 구역 (총 개수, 1위 정보)
st.markdown("## 📊 담긴 음식 현황")
total_foods = sum(st.session_state.food_counts.values())

# 음식이 1개라도 담겼을 때 가장 많이 담긴 음식 정보 계산 및 표시
if total_foods > 0:
    # 1. 가장 많이 담긴 개수(최댓값) 구하기
    max_count = max(st.session_state.food_counts.values())
    
    # 2. 최댓값과 같은 개수를 가진 메뉴 이름과 아이콘 모두 찾기 (공동 1위 대비)
    top_items = [
        item for item in menu_items
        if st.session_state.food_counts[item["name"]] == max_count
    ]

    # 화면에 표시하기 위한 두 개의 칸 나누기
    info_col1, info_col2 = st.columns([1, 1])
    
    with info_col1:
        st.metric(label="🏆 가장 많이 담긴 개수", value=f"{max_count}개")

    with info_col2:
        # 1위 메뉴들의 이름과 아이콘을 합쳐서 문자열로 생성
        top_names = ", ".join([item["name"] for item in top_items])
        st.write(f"해당 메뉴: **{top_names}**")
        
    # 3. 가장 많이 담긴 음식의 그림(이모지)을 아래에 크게 그려줌
    st.info("가장 많이 담긴 음식 그림:")
    # 1위 메뉴들의 아이콘을 모두 연결(반복)해서 한 줄에 표시
    best_food_icons = "".join([item["icon"] * max_count for item in top_items])
    st.markdown(f"<h1 style='text-align: center;'>{best_food_icons}</h1>", unsafe_allow_html=True)

else:
    st.info("🍽️ 아직 식판이 비어있어요. 메뉴를 담아주세요!")

st.divider()

# 7. 초기화 버튼
if st.button("🔄 모든 음식 비우기", use_container_width=True):
    st.session_state.food_counts = {item["name"]: 0 for item in menu_items}
    st.rerun()
