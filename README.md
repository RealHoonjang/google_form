# Google Form 설문 조사 with 챗봇

Google Form과 연동하여 데이터를 받아올 수 있는 페이지입니다. 운동 관련 질문에 답변하는 챗봇 기능이 포함되어 있습니다.

## 🚀 시작하기

### 1. 패키지 설치

```bash
npm install
```

### 2. 환경 변수 설정 (중요!)

API 키를 코드에 포함하지 않고 환경 변수로 관리합니다.

#### 방법 1: .env 파일 생성 (권장)

프로젝트 루트 디렉토리에 `.env` 파일을 생성하고 다음 내용을 추가하세요:

```env
VITE_OPENAI_API_KEY=your-api-key-here
```

**실제 API 키 예시:**
```env
VITE_OPENAI_API_KEY=sk-proj-your-actual-api-key-here
```

> ⚠️ **주의**: 위의 예시는 실제 API 키가 아닙니다. 본인의 실제 API 키를 입력하세요.

#### 방법 2: 터미널에서 환경 변수 설정

**Windows (PowerShell):**
```powershell
$env:VITE_OPENAI_API_KEY="your-api-key-here"
npm run dev
```

**Windows (CMD):**
```cmd
set VITE_OPENAI_API_KEY=your-api-key-here
npm run dev
```

**Mac/Linux:**
```bash
export VITE_OPENAI_API_KEY="your-api-key-here"
npm run dev
```

### 3. 개발 서버 실행

```bash
npm run dev
```

브라우저에서 `http://localhost:5173` (또는 표시된 주소)로 접속하세요.

## 📁 파일 구조

```
google_form/
├── .env                 # 환경 변수 파일 (Git에 업로드되지 않음)
├── .env.example         # 환경 변수 템플릿 (선택사항)
├── .gitignore          # Git 무시 파일 목록
├── index.html          # HTML 메인 파일
├── package.json        # 프로젝트 설정
├── src/
│   ├── main.js        # 메인 JavaScript 파일
│   └── style.css      # 스타일 파일
└── README.md          # 이 파일
```

## 🔑 API 키 설정 방법 (상세)

### .env 파일 생성 방법

1. **프로젝트 루트 디렉토리**에서 `.env` 파일을 생성합니다.

2. 다음 내용을 입력합니다:
   ```
   VITE_OPENAI_API_KEY=실제_API_키_여기에_입력
   ```

3. **주의사항:**
   - `VITE_` 접두사가 반드시 필요합니다 (Vite의 요구사항)
   - 등호(=) 앞뒤에 공백이 없어야 합니다
   - 따옴표는 필요 없습니다

4. 파일을 저장합니다.

5. 개발 서버를 재시작합니다:
   ```bash
   npm run dev
   ```

### .env 파일 예시

```env
# OpenAI API 키
VITE_OPENAI_API_KEY=sk-proj-your-actual-api-key-here
```

> ⚠️ **주의**: 위의 예시는 실제 API 키가 아닙니다. 본인의 실제 API 키를 입력하세요.

## 🔒 보안 주의사항

1. **`.env` 파일은 절대 Git에 커밋하지 마세요!**
   - `.gitignore`에 이미 포함되어 있습니다
   - API 키가 공개 저장소에 노출되면 보안 위험이 있습니다

2. **환경 변수 사용의 장점:**
   - 코드에 API 키가 포함되지 않음
   - 다른 개발자와 협업 시 각자의 API 키 사용 가능
   - 프로덕션 환경에서 다른 키 사용 가능

3. **프로덕션 배포 시:**
   - 배포 플랫폼(Netlify, Vercel 등)의 환경 변수 설정 기능 사용
   - 서버 환경 변수로 설정

## 💬 기능

### 챗봇 기능
- 운동 관련 질문에 대한 실시간 답변
- 대화 기록 자동 저장
- OpenAI GPT-3.5-turbo 사용

### 설문 제출 기능
- 이름, 학번 입력
- 좋아하는 운동 입력
- 이유 입력
- 챗봇 대화 기록 포함 옵션
- Google Form으로 자동 제출

## 🛠️ 개발

### 빌드

```bash
npm run build
```

### 미리보기

```bash
npm run preview
```

## 📝 Google Form 설정

현재 설정된 Google Form:
- URL: `https://docs.google.com/forms/d/e/1FAIpQLSf-IidEZS1v2anXBztjZjEHBB7AOWkvCW4q6ApMd1SjuF9Frg/formResponse`
- Entry Points:
  - 이름, 학번: `entry.1896850690`
  - 좋아하는 운동: `entry.2098074001`
  - 이유: `entry.75691538`

## ❓ 문제 해결

### API 키가 작동하지 않을 때

1. `.env` 파일이 프로젝트 루트에 있는지 확인
2. `VITE_` 접두사가 있는지 확인
3. 개발 서버를 재시작했는지 확인
4. 브라우저 콘솔에서 오류 메시지 확인

### 챗봇이 응답하지 않을 때

1. API 키가 올바른지 확인
2. 인터넷 연결 확인
3. OpenAI API 사용량/크레딧 확인
4. 브라우저 콘솔에서 오류 확인

## 📄 라이선스

이 프로젝트는 개인 사용 목적으로 제작되었습니다.

