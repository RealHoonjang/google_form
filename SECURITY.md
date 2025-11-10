# 보안 가이드

## 🔒 GitHub 업로드 전 보안 체크리스트

### ✅ 확인 사항

- [x] `.env` 파일이 `.gitignore`에 포함되어 있는지 확인
- [x] 코드에 하드코딩된 API 키가 없는지 확인
- [x] README나 문서에 실제 API 키가 없는지 확인
- [x] 커밋 이전에 `git status`로 확인

### 🚫 절대 업로드하면 안 되는 것들

1. **`.env` 파일** - 환경 변수 파일
2. **실제 API 키** - 코드나 문서에 포함된 실제 키
3. **비밀번호나 토큰** - 모든 종류의 인증 정보

### 📝 안전한 업로드 방법

#### 1. 커밋 전 확인

```bash
# 변경된 파일 확인
git status

# .env 파일이 포함되어 있는지 확인
git status | grep .env
```

`.env` 파일이 목록에 나타나면 **절대 커밋하지 마세요!**

#### 2. 이미 커밋한 경우

만약 실수로 API 키를 커밋했다면:

1. **즉시 API 키를 무효화하세요** (OpenAI 대시보드에서)
2. Git 히스토리에서 제거:
   ```bash
   git filter-branch --force --index-filter \
   "git rm --cached --ignore-unmatch .env" \
   --prune-empty --tag-name-filter cat -- --all
   ```
3. 강제 푸시 (주의: 팀원과 협의 필요):
   ```bash
   git push origin --force --all
   ```

### 🔐 환경 변수 관리

#### Vite 프로젝트 (HTML/JS)
- `.env` 파일 사용
- `VITE_` 접두사 필수
- `.gitignore`에 `.env` 포함 확인

#### Streamlit 프로젝트
- 환경 변수 사용: `OPENAI_API_KEY`
- 또는 `.streamlit/secrets.toml` 사용
- `.gitignore`에 `secrets.toml` 포함 확인

### 📋 업로드 전 최종 체크

```bash
# 1. .env 파일이 추적되고 있는지 확인
git ls-files | grep .env

# 2. 커밋할 파일 목록 확인
git status

# 3. 실제 API 키가 포함된 파일 검색 (선택사항)
grep -r "sk-proj-" . --exclude-dir=node_modules --exclude-dir=.git
```

### ✅ 현재 상태

- ✅ `.gitignore`에 `.env` 포함됨
- ✅ 코드에서 하드코딩된 API 키 제거됨
- ✅ README에서 실제 API 키 제거됨
- ✅ 환경 변수 사용으로 전환됨

### 🆘 문제 발생 시

1. **API 키가 노출되었다면:**
   - 즉시 OpenAI 대시보드에서 키 무효화
   - 새 API 키 발급
   - `.env` 파일 업데이트

2. **GitHub에 이미 업로드했다면:**
   - 저장소를 Private으로 변경
   - 위의 Git 히스토리 정리 방법 사용
   - 또는 저장소 삭제 후 재생성

## 📚 추가 리소스

- [GitHub 보안 모범 사례](https://docs.github.com/en/code-security)
- [OpenAI API 키 관리](https://platform.openai.com/api-keys)

