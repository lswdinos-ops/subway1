# 🚇 서울 지하철 승하차 인원 분석 대시보드

서울 열린데이터광장의 **지하철 호선별 역별 승하차 인원 정보(`CardSubwayStatsNew`) OpenAPI**를 활용하여, 사용자가 선택한 날짜의 서울 지하철 이용 현황을 수집·분석하고 시각화하는 **Streamlit** 기반 웹 대시보드입니다.

\---

## ✨ 주요 기능

1. **일자별 실시간 데이터 조회**

   * 사이드바에서 원하는 날짜를 선택하면 해당 일자의 서울 지하철 승하차 데이터를 OpenAPI를 통해 실시간으로 수집합니다.
2. **데이터 품질 및 기본 정보 요약**

   * 수집된 전체 역/노선 수, 결측치 개수, 중복 행 여부를 카드(Metric) 형태로 한눈에 확인할 수 있습니다.
3. **총승객수 통계 및 상위 3개 역(Top 3) 하이라이트**

   * 해당 일자의 최대·최소·평균 총승객수 통계를 제공합니다.
   * 역명 기준 총승객수 상위 3개 역(1위\~3위)을 순위 카드로 강조하여 표시합니다.
4. **상위 10개 역(호선명) 복합 차트 시각화 및 데이터 표 제공**

   * `역명(호선명)` 기준 총승객수 상위 10개 항목을 선정합니다.
   * \*\*막대 그래프(총승객수)\*\*와 \*\*이중 축 꺾은선 그래프(승차총승객수, 하차총승객수)\*\*를 결합하여 이용 추이를 직관적으로 비교할 수 있습니다.
   * 하단 확장 패널(Expander)을 통해 상위 10개 항목의 상세 집계 데이터 표를 확인할 수 있습니다.

\---

## 🛠 기술 스택

* **Language:** Python 3.8+
* **Web Framework:** Streamlit
* **Data Processing:** Pandas, NumPy
* **Visualization:** Matplotlib
* **API Communication:** Requests

\---

## 🚀 설치 및 실행 방법

### 1\. 저장소 클론 (Clone)

```bash
git clone https://github.com/your-username/your-repository-name.git
cd your-repository-name
```

### 2\. 필수 패키지 설치

프로젝트 실행에 필요한 라이브러리를 설치합니다.

```bash
pip install streamlit pandas numpy matplotlib requests
```

> \*\*💡 한글 폰트 안내 (Matplotlib)\*\*  
> 차트 내 한글이 깨지지 않도록 코드에 `NanumGothic` 폰트가 설정되어 있습니다. 실행 환경(Windows, macOS, Linux/Streamlit Cloud)에 나눔고딕 폰트가 설치되어 있어야 정상적으로 한글이 출력됩니다.

### 3\. 서울 열린데이터광장 API 인증키 설정

이 프로젝트는 보안을 위해 `st.secrets`를 사용하여 API 인증키를 관리합니다.

1. [서울 열린데이터광장](https://data.seoul.go.kr/)에 회원가입 후 **서울시 지하철호선별 역별 승하차 인원 정보** API 인증키를 발급받습니다.
2. 프로젝트 루트 경로에 `.streamlit` 폴더를 생성하고, 그 안에 `secrets.toml` 파일을 만듭니다.

```text
   your-repository-name/
   ├── .streamlit/
   │   └── secrets.toml
   ├── subwayapp.py
   └── README.md
   ```

3. `secrets.toml` 파일에 발급받은 인증키를 아래와 같이 입력합니다.

```toml
   seoulkey = "발급받은\_서울열린데이터광장\_인증키"
   ```

   *(※ GitHub에 업로드할 때는 보안상 `.streamlit/secrets.toml` 파일이 올라가지 않도록 `.gitignore`에 추가하는 것을 권장합니다.)*

### 4\. 애플리케이션 실행

```bash
streamlit run subwayapp.py
```

\---

## 📁 프로젝트 구조

```text
📦 seoul-subway-analysis
 ┣ 📂 .streamlit
 ┃ ┗ 📜 secrets.toml      # OpenAPI 인증키 보관 (Git 제외 권장)
 ┣ 📜 subwayapp.py        # 메인 Streamlit 애플리케이션 소스 코드
 ┗ 📜 README.md           # 프로젝트 설명 문서
```

\---

## 📌 참고 사항

* 서울 열린데이터광장 OpenAPI 특성상 **당일 및 최근 3\~4일 이내의 데이터는 아직 집계되지 않아 조회되지 않을 수 있습니다.** 데이터가 없다는 안내 메시지가 표시되면 며칠 이전의 날짜를 선택해 주세요.

