import os

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import requests
import streamlit as st


인증키 = st.secrets["seoulkey"]

plt.rcParams["font.family"] = "NanumGothic"
plt.rcParams["axes.unicode_minus"] = False

st.set_page_config(
    page_title="서울 지하철 승하차 분석",
    page_icon="🚇",
    layout="wide",
)

st.markdown(
    """
    <style>
        .block-container {
            padding-top: 2rem;
            padding-bottom: 2.5rem;
        }
        [data-testid="stMetric"] {
            background-color: #f8fafc;
            border: 1px solid #e2e8f0;
            border-radius: 12px;
            padding: 14px 18px;
        }
        .rank-card {
            background-color: #ffffff;
            border: 1px solid #e2e8f0;
            border-left: 5px solid #2563eb;
            border-radius: 10px;
            padding: 12px 16px;
            margin-bottom: 8px;
        }
        .rank-title {
            font-size: 0.9rem;
            color: #64748b;
            font-weight: 600;
        }
        .rank-value {
            font-size: 1.15rem;
            color: #0f172a;
            font-weight: 700;
            margin-top: 2px;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown("<h1 style='text-align: center;'>서울 지하철 승하차 인원 분석</h1>", unsafe_allow_html=True)

with st.expander("프로젝트 설명서 보기(클릭해 보세요)"):
    st.write("서울 열린데이터광장 CardSubwayStatsNew OpenAPI를 활용하여 선택한 일자의 지하철 승하차 데이터를 수집합니다.")
    st.write("수집된 데이터의 결측치 및 중복 여부를 확인하고, 총승객수 통계와 상위 역 순위를 산출합니다.")
    st.write("역명(호선명) 기준 승하차 상위 10개 항목의 총승객수 및 승·하차 인원 추이를 시각화합니다.")

st.divider()

with st.sidebar:
    st.header("조회 조건")
    selected_date = st.date_input("사용일자를 선택하세요")
    st.caption("원하는 날짜를 선택하면 해당 일자의 서울 지하철 승하차 통계를 불러옵니다.")

use_ymd = selected_date.strftime("%Y%m%d")
url = f"http://openapi.seoul.go.kr:8088/{인증키}/json/CardSubwayStatsNew/1/1000/{use_ymd}"
response = requests.get(url)
data = response.json()

if "CardSubwayStatsNew" not in data or "row" not in data["CardSubwayStatsNew"] or len(data["CardSubwayStatsNew"]["row"]) == 0:
    st.warning("해당 사용일자의 데이터가 없습니다. 다른 날짜를 선택해주세요.")
    st.stop()

rows = data["CardSubwayStatsNew"]["row"]
df = pd.DataFrame(rows)
df["GTON_TNOPE"] = pd.to_numeric(df["GTON_TNOPE"], errors="coerce")
df["GTOFF_TNOPE"] = pd.to_numeric(df["GTOFF_TNOPE"], errors="coerce")
df["총승객수"] = df["GTON_TNOPE"] + df["GTOFF_TNOPE"]

formatted_date = f"{use_ymd[:4]}년 {use_ymd[4:6]}월 {use_ymd[6:8]}일"
st.caption(f"조회 기준일: **{formatted_date}**")

st.subheader("[데이터 기본 정보]")
col1, col2, col3 = st.columns(3)
col1.metric("총 수집된 역/노선 수", f"{len(df):,} 개", border=True)
col2.metric("결측치", f"{df.isnull().sum().sum():,} 개", border=True)
col3.metric("중복 행", f"{df.duplicated().sum():,} 개", border=True)

st.subheader("[총승객수 통계 요약]")
stat1, stat2, stat3 = st.columns(3)
stat1.metric("최대 총승객수", f"{df['총승객수'].max():,.0f} 명", border=True)
stat2.metric("최소 총승객수", f"{df['총승객수'].min():,.0f} 명", border=True)
stat3.metric("평균 총승객수", f"{df['총승객수'].mean():,.0f} 명", border=True)

top3 = df.groupby("SBWY_STNS_NM")["총승객수"].sum().sort_values(ascending=False).head(3)
st.subheader("[역명별 총승객수 상위 3개 역]")
top3_cols = st.columns(3)
medals = ["1위", "2위", "3위"]
for idx, (station, total) in enumerate(top3.items()):
    with top3_cols[idx]:
        st.markdown(
            f"""
            <div class="rank-card">
                <div class="rank-title">{medals[idx]} · {station}</div>
                <div class="rank-value">{total:,.0f}명</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

df["역명(호선명)"] = df["SBWY_STNS_NM"] + "(" + df["SBWY_ROUT_LN_NM"] + ")"
grouped = df.groupby("역명(호선명)", as_index=False)[["GTON_TNOPE", "GTOFF_TNOPE", "총승객수"]].sum()
top10 = grouped.sort_values(by="총승객수", ascending=False).head(10)

st.subheader("[상위 10개 역(호선명) 승하차 시각화]")
with st.container(border=True):
    fig, ax1 = plt.subplots(figsize=(14, 7))

    x = np.arange(len(top10))
    ax1.bar(x, top10["총승객수"], width=0.65, color="#7dd3fc", edgecolor="#0284c7", alpha=0.85, label="총승객수")
    ax1.set_ylabel("총승객수")
    ax1.yaxis.grid(True, linestyle="--", alpha=0.5)

    ax2 = ax1.twinx()
    ax2.plot(x, top10["GTON_TNOPE"], marker="o", linewidth=2, color="#ea580c", label="승차총승객수")
    ax2.plot(x, top10["GTOFF_TNOPE"], marker="s", linewidth=2, color="#1d4ed8", label="하차총승객수")
    ax2.set_ylabel("승하차 승객수")
    ax2.set_yticks(np.arange(0, 140001, 20000))
    ax2.set_ylim(0, 140000)

    ax1.set_xticks(x)
    ax1.set_xticklabels(top10["역명(호선명)"], rotation=35, ha="right")

    handles1, labels1 = ax1.get_legend_handles_labels()
    handles2, labels2 = ax2.get_legend_handles_labels()
    ax1.legend(handles1 + handles2, labels1 + labels2, loc="upper right", frameon=True, facecolor="white")

    plt.title(f"[{formatted_date}] 지하철 역명(호선명) 기준 승하차 인원 상위 10개 항목", pad=14)
    plt.tight_layout()
    st.pyplot(fig)

with st.expander("상위 10개 역(호선명) 집계 데이터 표 보기"):
    display_df = top10.rename(
        columns={
            "GTON_TNOPE": "승차총승객수",
            "GTOFF_TNOPE": "하차총승객수",
        }
    ).reset_index(drop=True)
    display_df.index = display_df.index + 1
    st.dataframe(display_df, use_container_width=True)