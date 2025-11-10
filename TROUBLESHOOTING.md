# 로컬 서버 연결 문제 해결 가이드

## 🔍 문제 진단

### 1. Vite 개발 서버 (HTML/JS 버전)

#### 실행 방법
```bash
npm run dev
```

#### 일반적인 문제들

**문제 1: 포트가 이미 사용 중**
```
Error: Port 5173 is already in use
```

**해결 방법:**
```bash
# 다른 포트로 실행
npm run dev -- --port 3000

# 또는 사용 중인 프로세스 종료
# Windows
netstat -ano | findstr :5173
taskkill /PID [PID번호] /F
```

**문제 2: node_modules가 없음**
```
Error: Cannot find module
```

**해결 방법:**
```bash
npm install
```

**문제 3: 연결이 안 됨**
- 브라우저에서 `http://localhost:5173` 접속
- 터미널에 표시된 주소 확인 (예: `http://127.0.0.1:5173`)
- 방화벽 설정 확인

### 2. Streamlit 서버 (Python 버전)

#### 실행 방법
```bash
streamlit run streamlit_app.py
```

#### 일반적인 문제들

**문제 1: Streamlit이 설치되지 않음**
```
'streamlit'은(는) 내부 또는 외부 명령, 실행할 수 있는 프로그램, 또는 배치 파일이 아닙니다.
```

**해결 방법:**
```bash
# 패키지 설치
pip install -r requirements.txt

# 또는 직접 설치
pip install streamlit requests
```

**문제 2: 포트가 이미 사용 중**
```
Port 8501 is already in use
```

**해결 방법:**
```bash
# 다른 포트로 실행
streamlit run streamlit_app.py --server.port 8502
```

**문제 3: Python 경로 문제**
```
'python'은(는) 내부 또는 외부 명령...
```

**해결 방법:**
```bash
# python3 시도
python3 -m streamlit run streamlit_app.py

# 또는 py 시도
py -m streamlit run streamlit_app.py
```

## 🛠️ 단계별 해결 방법

### Vite 서버 문제 해결

1. **의존성 설치 확인**
   ```bash
   npm install
   ```

2. **포트 확인**
   ```bash
   # 기본 포트 5173 확인
   netstat -ano | findstr :5173
   ```

3. **서버 재시작**
   ```bash
   # Ctrl + C로 중지 후
   npm run dev
   ```

4. **브라우저 확인**
   - `http://localhost:5173`
   - `http://127.0.0.1:5173`
   - 터미널에 표시된 정확한 주소 확인

### Streamlit 서버 문제 해결

1. **Python 설치 확인**
   ```bash
   python --version
   ```

2. **패키지 설치**
   ```bash
   pip install -r requirements.txt
   ```

3. **Streamlit 설치 확인**
   ```bash
   pip list | findstr streamlit
   ```

4. **서버 실행**
   ```bash
   streamlit run streamlit_app.py
   ```

5. **브라우저 확인**
   - 자동으로 브라우저가 열림
   - 또는 `http://localhost:8501` 접속

## 🔧 고급 문제 해결

### 방화벽 문제
- Windows 방화벽에서 Node.js/Python 허용
- 방화벽 설정 → 앱 허용 → Node.js/Python 추가

### 포트 충돌
```bash
# Windows에서 포트 사용 확인
netstat -ano | findstr :5173
netstat -ano | findstr :8501

# 프로세스 종료
taskkill /PID [PID번호] /F
```

### 캐시 문제
```bash
# Vite 캐시 삭제
rm -rf node_modules/.vite

# npm 재설치
rm -rf node_modules
npm install
```

## 📞 추가 도움

문제가 계속되면 다음 정보를 확인하세요:
1. 운영체제 버전
2. Node.js 버전 (`node --version`)
3. Python 버전 (`python --version`)
4. 정확한 오류 메시지
5. 터미널 전체 출력

