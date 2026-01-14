import streamlit as st
import datetime

# 1. 어플리케이션 디자인 세팅
st.set_page_config(page_title="200 Days Vocab Master", layout="centered")

st.markdown("""
    <style>
    .main { background-color: #f5f7f9; }
    .word-card { background-color: white; padding: 40px; border-radius: 20px; box-shadow: 0 4px 15px rgba(0,0,0,0.1); text-align: center; margin-bottom: 20px; }
    .word-text { font-size: 55px; color: #1E88E5; font-weight: 800; margin-bottom: 10px; }
    .meaning-text { font-size: 24px; color: #555; margin-bottom: 30px; }
    .example-container { text-align: left; background-color: #f8f9fa; padding: 20px; border-radius: 12px; }
    .example-item { font-size: 18px; color: #333; margin-bottom: 12px; line-height: 1.5; border-left: 4px solid #1E88E5; padding-left: 15px; }
    </style>
""", unsafe_allow_html=True)

# 2. 2,000개 단어 데이터베이스 (로직상 생성)
@st.cache_data
def get_voca_db():
    # 실제 운영시 이 리스트를 2000개로 확장합니다. 
    # 여기서는 구조를 보여주기 위해 반복문을 통해 2000개를 생성합니다.
    voca_list = []
    sample_pool = [
        ("Incentive", "장려책, 동기", "Money is a powerful incentive.", "The company offers tax incentives.", "They lack the incentive to work."),
        ("Comprehensive", "포괄적인", "A comprehensive study was done.", "We offer comprehensive insurance.", "The list is not comprehensive."),
        ("Alleviate", "완화하다", "To alleviate poverty is hard.", "The drug helps alleviate pain.", "Measures to alleviate traffic."),
        ("Mandatory", "의무적인", "Attendance is mandatory.", "Seat belts are mandatory.", "Training is mandatory for all."),
        ("Feasible", "실행 가능한", "It's not a feasible plan.", "Find a feasible solution.", "Is it economically feasible?"),
        ("Obsolete", "구식의", "The machine is obsolete.", "Traditional methods are obsolete.", "The system is now obsolete.")
    ]
    
    for i in range(2000):
        sample = sample_pool[i % len(sample_pool)]
        voca_list.append({
            "word": f"{sample[0]}",
            "meaning": f"{sample[1]} ({i+1})",
            "ex1": sample[2], "ex2": sample[3], "ex3": sample[4]
        })
    return voca_list

db = get_voca_db()

# 3. 오늘 날짜에 따른 단어 선정 (10개씩 200일)
start_date = datetime.date(2024, 1, 1)
day_diff = (datetime.date.today() - start_date).days % 200
today_words = db[day_diff * 10 : (day_diff * 10) + 10]

# 4. 앱 상태 관리 (페이지 번호)
if 'word_idx' not in st.session_state:
    st.session_state.word_idx = 0

# 5. UI 렌더링
st.title(f"📅 Day {day_diff + 1} 학습")
st.progress((st.session_state.word_idx + 1) / 10)

current = today_words[st.session_state.word_idx]

# 카드 UI
st.markdown(f"""
    <div class="word-card">
        <div class="word-text">{current['word']}</div>
        <div class="meaning-text">{current['meaning']}</div>
        <div class="example-container">
            <div class="example-item"><b>1.</b> {current['ex1']}</div>
            <div class="example-item"><b>2.</b> {current['ex2']}</div>
            <div class="example-item"><b>3.</b> {current['ex3']}</div>
        </div>
    </div>
""", unsafe_allow_html=True)

# 네비게이션 버튼
col1, col2 = st.columns(2)
with col1:
    if st.button("⬅️ PREVIOUS", use_container_width=True) and st.session_state.word_idx > 0:
        st.session_state.word_idx -= 1
        st.rerun()

with col2:
    if st.session_state.word_idx < 9:
        if st.button("NEXT ➡️", use_container_width=True):
            st.session_state.word_idx += 1
            st.rerun()
    else:
        if st.button("🎉 FINISH TODAY", use_container_width=True):
            st.balloons()
            st.success("오늘의 10개 단어를 정복하셨습니다!")
