import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from matplotlib import font_manager

st.set_page_config(page_title='HR Benchmark Dashboard', page_icon=':material/monitoring:', layout='wide')

FONTS = {f.name for f in font_manager.fontManager.ttflist}
FONT = next((f for f in ["Malgun Gothic", "AppleGothic", "NanumGothic", "Noto Sans CJK KR"] if f in FONTS), "sans-serif")
sns.set_theme(style="whitegrid", font=FONT, rc={"axes.unicode_minus": False})

ACCENT, GRAY = "#8ECAE6", "#E9EEF2"

st.markdown("""
    <style>
    .stApp {
        background-color: #F4F7FA;
    }

    h1, h2, h3 {
        color: #334155;
    }

    [data-testid="stMetricValue"] {
        color: #4A9CCB;
        font-weight: 700;
    }

    </style>
""", unsafe_allow_html=True)

@st.cache_data
def load_data(path):
    df = pd.read_csv(path)
    return df

df = load_data('hr_benchmark.csv')

st.title('HR Benchmark Dashboard')
st.caption('2025년 기준 · 고용노동통계포털')
st.write('기업 인사 데이터 비교 분석')
st.divider()


# ---- KPI ----
c1, c2, c3 = st.columns(3)
c1.metric('분석 산업 수', df['산업분류'].nunique())
c2.metric('사업장 규모', df['규모'].nunique())
c3.metric('분석 대상 데이터 수', len(df))


# ---- 사이드바 ----
with st.sidebar:
    st.title('비교 설정')
    st.subheader('산업분류')
    industry = st.selectbox(
        '산업 선택',
        df['산업분류'].unique()
    )

filtered_df = df[df['산업분류'] == industry]
under = filtered_df[filtered_df['규모'] == '300인미만']
over = filtered_df[filtered_df['규모'] == '300인이상']

under_row = under.iloc[0]
over_row = over.iloc[0]

# ---- 종합현황 ----
st.divider()
st.header('종합 현황')
st.write(f'{industry} 산업의 사업장 규모별 인사 지표')

col1, col2 = st.columns(2)

with col1:
    st.subheader('300인 미만')
    st.metric(
        '임금총액',
        f"{under_row['상용임금총액 (원)']:,.0f}원"
    )
    st.metric(
        '특별상여금',
        f"{under_row['상용특별급여 (원)']:,.0f}원"
    )
    st.metric(
        '총근로시간',
        f"{under_row['상용총근로시간 (시간)']:,.1f}시간"
    )
    st.metric(
        '전체 이직률',
        f"{under_row['이직률_전체 (%)']:.1f}%"
    )
with col2:
    st.subheader('300인 이상')
    st.metric(
        '임금총액',
        f"{over_row['상용임금총액 (원)']:,.0f}원"
    )
    st.metric(
        '특별상여금',
        f"{over_row['상용특별급여 (원)']:,.0f}원"
    )
    st.metric(
        '총근로시간',
        f"{over_row['상용총근로시간 (시간)']:,.1f}시간"
    )
    st.metric(
        '전체 이직률',
        f"{over_row['이직률_전체 (%)']:.1f}%"
    )

st.divider()

# ---- 임금 ----
st.header('임금')
st.write(f'{industry} 산업의 사업장 규모별 임금총액 비교')

col1, col2 = st.columns(2)

with col1:
    st.metric(
        '300인 미만 임금총액',
        f"{under_row['상용임금총액 (원)']:,.0f}원"
    )
    st.subheader('산업별 임금총액 300인 미만')

    industry_chart = df[df['규모'] == '300인미만']
    industry_chart = industry_chart.sort_values('상용임금총액 (원)', ascending=False)

    colors = [ACCENT if x == industry else GRAY for x in industry_chart['산업분류']]

    fig, ax = plt.subplots(figsize=(5, 3))

    ax.barh(
        industry_chart['산업분류'],
        industry_chart['상용임금총액 (원)'],
        color=colors
    )

    ax.set_xlabel('임금총액 (원)')
    ax.set_ylabel('')
    ax.tick_params(axis='y', labelsize=9)

    st.pyplot(fig)
    plt.close(fig)

with col2:
    st.metric(
        '300인 이상 임금총액',
        f"{over_row['상용임금총액 (원)']:,.0f}원"
    )
    st.subheader('산업별 임금총액 300인 이상')

    industry_chart = df[df['규모'] == '300인이상']
    industry_chart = industry_chart.sort_values('상용임금총액 (원)', ascending=False)

    colors = [ACCENT if x == industry else GRAY for x in industry_chart['산업분류']]

    fig, ax = plt.subplots(figsize=(5, 3))

    ax.barh(
        industry_chart['산업분류'],
        industry_chart['상용임금총액 (원)'],
        color=colors
    )

    ax.set_xlabel('임금총액 (원)')
    ax.set_ylabel('')
    ax.tick_params(axis='y', labelsize=9)

    st.pyplot(fig)
    plt.close(fig)

# ---- 특별 상여금 ----
st.divider()
st.header('특별상여금')
st.write(f"{industry} 산업의 사업장 규모별 특별상여금 비교")

col1, col2 = st.columns(2)

with col1:
    st.metric(
        '300인 미만 특별상여금',
        f"{under_row['상용특별급여 (원)']:,.0f}원"
    )
    st.subheader('산업별 특별상여금 300인 미만')

    industry_chart = df[df['규모'] == '300인미만']
    industry_chart = industry_chart.sort_values('상용특별급여 (원)', ascending=False)

    colors = [ACCENT if x == industry else GRAY for x in industry_chart['산업분류']]
    
    fig, ax = plt.subplots(figsize=(5, 3))

    ax.barh(
        industry_chart['산업분류'],
        industry_chart['상용특별급여 (원)'],
        color=colors
    )

    ax.set_xlabel('특별상여금 (원)')
    ax.set_ylabel('')
    ax.tick_params(axis='y', labelsize=9)

    st.pyplot(fig)
    plt.close(fig)

with col2:
    st.metric(
        '300인 이상 특별상여금',
        f"{over_row['상용특별급여 (원)']:,.0f}원"
    )

    st.subheader('산업별 특별상여금 300인 이상')

    industry_chart = df[df['규모'] == '300인이상']
    industry_chart = industry_chart.sort_values('상용특별급여 (원)', ascending=False)

    colors = [ACCENT if x == industry else GRAY for x in industry_chart['산업분류']]
    
    fig, ax = plt.subplots(figsize=(5, 3))

    ax.barh(
        industry_chart['산업분류'],
        industry_chart['상용특별급여 (원)'],
        color=colors
    )

    ax.set_xlabel('특별상여금 (원)')
    ax.set_ylabel('')
    ax.tick_params(axis='y', labelsize=9)

    st.pyplot(fig)
    plt.close(fig)

# ---- 총근로시간 ----
st.divider()
st.header('총근로시간')
st.write(f'{industry} 산업의 사업장 규모별 총근로시간 비교')

col1, col2 = st.columns(2)

with col1:
    st.metric(
        '300인 미만 총근로시간',
        f"{under_row['상용총근로시간 (시간)']:,.1f}시간"
    )

    st.subheader('산업별 총근로시간 300인 미만')

    industry_chart = df[df['규모'] == '300인미만']
    industry_chart = industry_chart.sort_values('상용총근로시간 (시간)', ascending=False)

    colors = [ACCENT if x == industry else GRAY for x in industry_chart['산업분류']]

    fig, ax = plt.subplots(figsize=(5, 3))

    ax.barh(
        industry_chart['산업분류'],
        industry_chart['상용총근로시간 (시간)'],
        color=colors
    )

    ax.set_xlabel('총근로시간 (시간)')
    ax.set_ylabel('')
    ax.tick_params(axis='y', labelsize=9)

    st.pyplot(fig)
    plt.close(fig)

with col2:
    st.metric(
        '300인 이상 총근로시간',
        f"{over_row['상용총근로시간 (시간)']:,.1f}시간"
    )

    st.subheader('산업별 총근로시간 300인 이상')

    industry_chart = df[df['규모'] == '300인이상']
    industry_chart = industry_chart.sort_values('상용총근로시간 (시간)', ascending=False)

    colors = [ACCENT if x == industry else GRAY for x in industry_chart['산업분류']]
    
    fig, ax = plt.subplots(figsize=(5, 3))

    ax.barh(
        industry_chart['산업분류'],
        industry_chart['상용총근로시간 (시간)'],
        color=colors
    )

    ax.set_xlabel('총근로시간 (시간)')
    ax.set_ylabel('')
    ax.tick_params(axis='y', labelsize=9)

    st.pyplot(fig)
    plt.close(fig)

#---- 이직률 ----
st.divider()
st.header('이직률')
st.write(f'{industry} 산업의 사업장 규모별 전체이직률 비교')

col1, col2 = st.columns(2)

with col1:
    st.metric(
        '300인 미만 이직률',
        f"{under_row['자발적_이직_상용_비중(%)']:,.1f}%"
    )

    st.subheader('산업별 이직률 300인 미만')

    industry_chart = df[df['규모'] == '300인미만']
    industry_chart = industry_chart.sort_values('자발적_이직_상용_비중(%)', ascending=False)

    colors = [ACCENT if x == industry else GRAY for x in industry_chart['산업분류']]

    fig, ax = plt.subplots(figsize=(5, 3))

    ax.barh(
        industry_chart['산업분류'],
        industry_chart['자발적_이직_상용_비중(%)'],
        color=colors
    )

    ax.set_xlabel('이직률 (%)')
    ax.set_ylabel('')
    ax.tick_params(axis='y', labelsize=9)

    st.pyplot(fig)
    plt.close(fig)

with col2:
    st.metric(
        '300인 이상 이직률',
        f"{over_row['자발적_이직_상용_비중(%)']:,.1f}%"
    )

    st.subheader('산업별 이직률 300인 이상')

    industry_chart = df[df['규모'] == '300인이상']
    industry_chart = industry_chart.sort_values('자발적_이직_상용_비중(%)', ascending=False)

    colors = [ACCENT if x == industry else GRAY for x in industry_chart['산업분류']]
    
    fig, ax = plt.subplots(figsize=(5, 3))

    ax.barh(
        industry_chart['산업분류'],
        industry_chart['자발적_이직_상용_비중(%)'],
        color=colors
    )

    ax.set_xlabel('이직률 (%)')
    ax.set_ylabel('')
    ax.tick_params(axis='y', labelsize=9)

    st.pyplot(fig)
    plt.close(fig)   

# ---- 임금, 특별상여 및 근로시간과 이직률의 관계 ----
st.divider()

col1, col2 = st.columns(2)

under = df[df['규모'] == '300인미만']
over = df[df['규모'] == '300인이상']

selected_under = under[under['산업분류'] == industry]
selected_over = over[over['산업분류'] == industry]

# ---- (1) 임금과 이직률 ----
with col1:
    st.subheader('임금총액과 이직률의 관계')

    fig, ax = plt.subplots(figsize=(5, 3))

    ax.scatter(
        under['상용임금총액 (원)'],
        under['자발적_이직_상용_비중(%)'],
        color = '#8B00FF',
        label = '300인 미만'
    )
    ax.scatter(
        over['상용임금총액 (원)'],
        over['자발적_이직_상용_비중(%)'],
        color = '#FF1493',
        label = '300인 이상'
    )

    for _, row in under.iterrows():
        ax.annotate(
            row['산업분류'],
            (row['상용임금총액 (원)'], row['자발적_이직_상용_비중(%)']),
            fontsize = 7
        )
    for _, row in over.iterrows():
        ax.annotate(
            row['산업분류'],
            (row['상용임금총액 (원)'], row['자발적_이직_상용_비중(%)']),
            fontsize = 7
        )

    #----선택 산업분야 강조!----
    for _, row in selected_under.iterrows():
        ax.annotate(
            industry,
            xy = (row['상용임금총액 (원)'], row['자발적_이직_상용_비중(%)']),
            xytext = (40,40),
            textcoords = 'offset points',
            arrowprops = dict(arrowstyle = '->', color = 'black'),
            bbox = dict(boxstyle = 'round,pad=0.4', fc = 'white', ec = 'black'),
            fontsize = 8,
            fontweight = 'bold'
        )

    for _, row in selected_over.iterrows():
        ax.annotate(
            industry,
            xy = (row['상용임금총액 (원)'], row['자발적_이직_상용_비중(%)']),
            xytext = (40,40),
            textcoords = 'offset points',
            arrowprops = dict(arrowstyle = '->', color = 'black'),
            bbox = dict(boxstyle = 'round,pad=0.4', fc = 'white', ec = 'black'),
            fontsize = 8,
            fontweight = 'bold'
        )
    
    ax.set_xlabel('임금총액 (원)')
    ax.set_ylabel('이직률 (%)')
    ax.legend()

    st.pyplot(fig)
    plt.close(fig)

# ---- (2) 특별급여와 이직률 ----
with col2:
    st.subheader('특별급여와 이직룰')

    fig, ax = plt.subplots(figsize=(5, 3))

    ax.scatter(
        under['상용특별급여 (원)'],
        under['자발적_이직_상용_비중(%)'],
        color = '#8B00FF',
        label = '300인 미만',
    )
    ax.scatter(
        over['상용특별급여 (원)'],
        over['자발적_이직_상용_비중(%)'],
        color = '#FF1493',
        label='300인 이상',
    )

    #----선택 산업분야 강조!----
    for _, row in selected_under.iterrows():
        ax.annotate(
            industry,
            xy = (row['상용특별급여 (원)'], row['자발적_이직_상용_비중(%)']),
            xytext = (40,40),
            textcoords = 'offset points',
            arrowprops = dict(arrowstyle = '->', color = 'black'),
            bbox = dict(boxstyle = 'round,pad=0.4', fc = 'white', ec = 'black'),
            fontsize = 8,
            fontweight = 'bold'
        )

    for _, row in selected_over.iterrows():
        ax.annotate(
            industry,
            xy = (row['상용특별급여 (원)'], row['자발적_이직_상용_비중(%)']),
            xytext = (40,40),
            textcoords = 'offset points',
            arrowprops = dict(arrowstyle = '->', color = 'black'),
            bbox = dict(boxstyle = 'round,pad=0.4', fc = 'white', ec = 'black'),
            fontsize = 8,
            fontweight = 'bold'
        )

    ax.set_xlabel('특별급여 (원)')
    ax.set_ylabel('이직률 (%)')
    ax.legend()

    st.pyplot(fig)
    plt.close(fig)

# ---- 근로시간과 이직률의 관계 ---- 
st.divider()

col1, col2 = st.columns(2)

under = df[df['규모'] == '300인미만']
over = df[df['규모'] == '300인이상']

selected_under = under[under['산업분류'] == industry]
selected_over = over[over['산업분류'] == industry]

# ---- (3) 근로시간과 이직률 ----
with col1:
    st.subheader('근로시간과 이직률의 관계')

    fig, ax = plt.subplots(figsize=(5, 3))

    ax.scatter(
        under['상용총근로시간 (시간)'],
        under['자발적_이직_상용_비중(%)'],
        color = '#8B00FF',
        label = '300인 미만'
    )
    ax.scatter(
        over['상용총근로시간 (시간)'],
        over['자발적_이직_상용_비중(%)'],
        color = '#FF1493',
        label = '300인 이상'
    )

    for _, row in under.iterrows():
        ax.annotate(
            row['산업분류'],
            (row['상용총근로시간 (시간)'], row['자발적_이직_상용_비중(%)']),
            fontsize = 7
        )
    for _, row in over.iterrows():
        ax.annotate(
            row['산업분류'],
            (row['상용총근로시간 (시간)'], row['자발적_이직_상용_비중(%)']),
            fontsize = 7
        )

    #----선택 산업분야 강조!----
    for _, row in selected_under.iterrows():
        ax.annotate(
            industry,
            xy = (row['상용총근로시간 (시간)'], row['자발적_이직_상용_비중(%)']),
            xytext = (40,40),
            textcoords = 'offset points',
            arrowprops = dict(arrowstyle = '->', color = 'black'),
            bbox = dict(boxstyle = 'round,pad=0.4', fc = 'white', ec = 'black'),
            fontsize = 8,
            fontweight = 'bold'
        )

    for _, row in selected_over.iterrows():
        ax.annotate(
            industry,
            xy = (row['상용총근로시간 (시간)'], row['자발적_이직_상용_비중(%)']),
            xytext = (40,40),
            textcoords = 'offset points',
            arrowprops = dict(arrowstyle = '->', color = 'black'),
            bbox = dict(boxstyle = 'round,pad=0.4', fc = 'white', ec = 'black'),
            fontsize = 8,
            fontweight = 'bold'
        )
    
    ax.set_xlabel('총근로시간 (시간)')
    ax.set_ylabel('이직률 (%)')
    ax.legend()

    st.pyplot(fig)
    plt.close(fig)