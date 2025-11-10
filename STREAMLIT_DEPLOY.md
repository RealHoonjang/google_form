# Streamlit Cloud 배포 가이드

## 🚀 Streamlit Cloud에 배포하기

### 1. GitHub에 코드 업로드

먼저 코드를 GitHub 저장소에 푸시하세요:

```bash
git add .
git commit -m "Add Streamlit app with chatbot"
git push origin main
```

### 2. Streamlit Cloud에서 Secrets 설정

Streamlit Cloud에서 API 키를 설정하는 방법:

1. **Streamlit Cloud 대시보드 접속**
   - https://share.streamlit.io 접속
   - 로그인 후 앱 선택

2. **Settings (설정) 메뉴 클릭**

3. **Secrets 섹션 찾기**
   - 왼쪽 메뉴에서 "Settings" → "Secrets" 클릭

4. **Secrets 입력**
   - "Edit secrets" 버튼 클릭
   - 다음 형식으로 입력:

```toml
OPENAI_API_KEY = "sk-proj-your-actual-api-key-here"
```

또는 여러 옵션:

```toml
OPENAI_API_KEY = "sk-proj-your-actual-api-key-here"
API_TYPE = "openai"
# API_ENDPOINT = "https://api.example.com"  # custom API 사용 시
```

5. **저장**
   - "Save" 버튼 클릭
   - 앱이 자동으로 재배포됩니다

### 3. 배포 확인

배포 후:
- 앱 URL로 접속
- **"💬 챗봇과 대화하기"** 탭 클릭
- 챗봇이 정상 작동하는지 확인

## 🔍 문제 해결

### 문제 1: 챗봇 탭이 보이지 않음

**원인:**
- 코드가 제대로 배포되지 않음
- 브라우저 캐시 문제

**해결:**
1. Streamlit Cloud에서 "Reboot app" 클릭
2. 브라우저 강력 새로고침 (Ctrl + Shift + R)
3. 코드가 최신 버전인지 확인

### 문제 2: API 키 오류

**원인:**
- Secrets가 제대로 설정되지 않음

**해결:**
1. Streamlit Cloud Settings → Secrets 확인
2. `OPENAI_API_KEY`가 올바르게 입력되었는지 확인
3. 따옴표 없이 입력했는지 확인 (TOML 형식)
4. "Reboot app" 클릭하여 재시작

### 문제 3: 챗봇이 응답하지 않음

**원인:**
- API 키가 잘못됨
- API 사용량 초과
- 네트워크 문제

**해결:**
1. API 키가 올바른지 확인
2. OpenAI 대시보드에서 사용량 확인
3. Streamlit Cloud 로그 확인 (Settings → Logs)

## 📝 Secrets 형식

### 올바른 형식

```toml
OPENAI_API_KEY = "sk-proj-xxxxxxxxxxxxx"
```

### 잘못된 형식

```toml
# 따옴표 없음 (잘못됨)
OPENAI_API_KEY = sk-proj-xxxxxxxxxxxxx

# 공백 있음 (잘못됨)
OPENAI_API_KEY = " sk-proj-xxxxxxxxxxxxx "
```

## 🔒 보안 주의사항

1. **Secrets는 절대 코드에 포함하지 마세요!**
2. **GitHub에 secrets.toml을 커밋하지 마세요!**
3. **Streamlit Cloud Secrets만 사용하세요!**

## 📋 배포 체크리스트

- [ ] GitHub에 코드 푸시 완료
- [ ] Streamlit Cloud에 앱 연결
- [ ] Secrets에 API 키 설정
- [ ] 앱 재시작 (Reboot)
- [ ] 챗봇 탭 확인
- [ ] 챗봇 작동 테스트

## 🎯 빠른 참조

**Streamlit Cloud Secrets 위치:**
- Settings → Secrets → Edit secrets

**필수 Secrets:**
```toml
OPENAI_API_KEY = "your-api-key-here"
```

**선택적 Secrets:**
```toml
API_TYPE = "openai"  # openai, anthropic, custom
API_ENDPOINT = "https://api.example.com"  # custom만
```

