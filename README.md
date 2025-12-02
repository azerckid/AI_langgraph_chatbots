# LangGraph Chatbot (Mr. Poet)

이 프로젝트는 **LangGraph**를 사용하여 만든 "시(Poem) 작성 봇"입니다. 사용자의 요청에 따라 시를 작성하고, **Human-in-the-loop** 기능을 통해 사용자의 피드백을 받아 수정합니다.

## 주요 기능

*   **시 작성**: 주제를 주면 Gemini 모델을 사용하여 시를 작성합니다.
*   **피드백 반영**: `interrupt` 기능을 사용하여 중간에 멈추고 사용자의 피드백을 요청합니다. 사용자가 만족할 때까지 시를 수정합니다.
*   **LangGraph Studio 지원**: `langgraph.json` 설정이 포함되어 있어 LangGraph CLI 및 Studio에서 바로 실행 가능합니다.

## 실행 방법

### 1. 환경 설정

필요한 패키지를 설치하고 `.env` 파일에 `GOOGLE_API_KEY`가 설정되어 있어야 합니다.

```bash
# 패키지 설치 (uv 사용 시)
uv sync
```

### 2. 서버 실행 (LangGraph CLI)

터미널에서 다음 명령어를 실행하여 백엔드 서버를 시작합니다.

```bash
langgraph dev
```

이 명령어는 로컬 API 서버를 실행합니다 (기본 주소: `http://127.0.0.1:2024`).

### 3. UI 연결 및 테스트

서버가 실행 중인 상태에서 **Agent Chat UI**를 사용하여 봇과 대화할 수 있습니다.

1.  웹 브라우저에서 [https://agentchat.vercel.app/](https://agentchat.vercel.app/) 접속
2.  설정 입력:
    *   **Deployment URL**: `http://127.0.0.1:2024`
    *   **Assistant/Graph ID**: `mr_poet`
    *   **LangSmith API Key**: (로컬 실행 시 비워두어도 됨)
3.  **Continue** 버튼 클릭 후 대화 시작

## 프로젝트 구조

*   `main.py`: 봇의 핵심 로직 (그래프 정의, 툴 설정)
*   `langgraph.json`: LangGraph CLI 설정 파일
*   `main_checkpoint.ipynb`: (참고용) 이전 주피터 노트북 버전
