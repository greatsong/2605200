import streamlit as st
import yfinance as yf
from datetime import datetime, timedelta

# 스트림릿 페이지 설정 (이모지 및 레이아웃)
st.set_page_config(page_title="타임머신 투자기", page_icon="🚀", layout="centered")

st.title("🎬 3단계: 탕후루와 치킨으로 보는 타임머신 투자")
st.write("만약 그때 그 주식을 샀다면... 지금 내 간식 창고의 운명은? 🍟")

# 사이드바 입력창 (친숙한 한글 이름 매칭)
stock_dict = {"애플 🍏": "AAPL", "테슬라 ⚡": "TSLA", "엔비디아 🎮": "NVDA", "삼성전자 📱": "005930.KS"}
selected_stock = st.sidebar.selectbox("어떤 브랜드에 투자해볼까요?", list(stock_dict.keys()))
ticker = stock_dict[selected_stock]

default_start = datetime.today() - timedelta(days=365*2)
start_date = st.sidebar.date_input("🗓️ 언제로 돌아갈까요?", default_start)
budget = st.sidebar.number_input("💵 얼마를 투자할까요? (원)", min_value=10000, value=1000000, step=100000)

# 데이터 로드
df = yf.download(ticker, start=start_date, end=datetime.today())

if not df.empty:
    start_price = df['Close'].iloc[0].item()
    current_price = df['Close'].iloc[-1].item()
    
    return_rate = ((current_price - start_price) / start_price) * 100
    current_value = budget * (1 + return_rate / 100)
    profit = current_value - budget

    # 결과 상자 구성
    st.success("🎉 타임머신 분석 완료!")
    
    col1, col2 = st.columns(2)
    col1.metric("🔮 현재 내 자산 가치", f"{int(current_value):,} 원", f"{return_rate:.2f} %")
    col2.metric("💸 내 통장 잔고의 변화", f"{int(profit):,} 원")

    # 📌 고등학생 취향 저격 현실 환산 로직
    st.info("💡 **현실 체감 결과 리포트**")
    
    CHICKEN_PRICE = 20000   # 치킨 1마리 2만원
    TANGHURU_PRICE = 4000   # 탕후루 1개 4천원
    PC_PRICE = 1000         # PC방 1시간 천원

    if profit > 0:
        chicken_count = int(profit // CHICKEN_PRICE)
        tanghuru_count = int(profit // TANGHURU_PRICE)
        st.balloons() # 축하 효과!
        st.markdown(f"🥳 축하합니다! 주식이 올라서 **치킨 {chicken_count}마리** 또는 **탕후루 {tanghuru_count}개**를 공짜로 먹을 수 있게 되었습니다! 친구들에게 한 턱 쏘세요! 🍗")
    elif profit < 0:
        lost_profit = abs(profit)
        pc_hours = int(lost_profit // PC_PRICE)
        st.markdown(f"😭 아이고... 주가가 떨어지는 바람에 **PC방 {pc_hours}시간**을 하늘로 날려 보냈습니다. 오늘 저녁은 조용히 집 밥을 먹도록 해요... 🎮")
    else:
        st.markdown("😐 본전입니다! 돈을 잃지 않은 것만으로도 당신은 훌륭한 투자자일지도 모릅니다.")

    # 주가 차트
    st.subheader("📊 내가 투자한 기간 동안의 변화")
    st.line_chart(df['Close'])

else:
    st.error("데이터를 불러오지 못했습니다. 날짜를 다시 확인해 주세요!")
