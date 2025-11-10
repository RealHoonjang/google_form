# 빠른 시작 가이드

## 🚀 서버 실행 방법

### 방법 1: Vite 개발 서버 (HTML/JS 버전)

```bash
npm run dev
```

**접속 주소:**
- `http://localhost:5173`
- `http://127.0.0.1:5173`
- 터미널에 표시된 주소 확인

### 방법 2: Streamlit 서버 (Python 버전)

```bash
streamlit run streamlit_app.py
```

**접속 주소:**
- 자동으로 브라우저가 열림
- 또는 `http://localhost:8501`

## 🔧 연결이 안 될 때

### 1. 포트 확인
터미널에서 서버가 실행 중인지 확인:
- Vite: `http://localhost:5173` 표시 확인
- Streamlit: `You can now view your Streamlit app` 메시지 확인

### 2. 브라우저 주소 확인
다음 주소들을 모두 시도해보세요:
- `http://localhost:5173`
- `http://127.0.0.1:5173`
- `http://[::1]:5173` (IPv6)

### 3. 방화벽 확인
Windows 방화벽에서 Node.js/Python 허용

### 4. 다른 포트 사용
```bash
# Vite
npm run dev -- --port 3000

# Streamlit
streamlit run streamlit_app.py --server.port 8502
```

### 5. 서버 재시작
```bash
# Ctrl + C로 중지 후
# 다시 실행
npm run dev
# 또는
streamlit run streamlit_app.py
```

## ⚠️ 일반적인 오류

### "포트가 이미 사용 중"
```bash
# Windows에서 포트 사용 확인
netstat -ano | findstr :5173

# 프로세스 종료 (PID 번호 사용)
taskkill /PID [PID번호] /F
```

### "Cannot find module"
```bash
npm install
```

### "streamlit 명령을 찾을 수 없음"
```bash
pip install -r requirements.txt
```

## 📝 체크리스트

- [ ] `npm install` 실행했는가?
- [ ] 서버가 실행 중인가? (터미널 확인)
- [ ] 올바른 주소로 접속했는가?
- [ ] 방화벽이 차단하지 않는가?
- [ ] 다른 브라우저로 시도해봤는가?

