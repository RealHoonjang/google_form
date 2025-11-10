import streamlit as st
import requests
import json
import os
from typing import List, Dict

# 페이지 설정
st.set_page_config(
    page_title="설문 조사 with 챗봇",
    page_icon="📝",
    layout="wide"
)

# Google Form URL
GOOGLE_FORM_URL = 'https://docs.google.com/forms/d/e/1FAIpQLSf-IidEZS1v2anXBztjZjEHBB7AOWkvCW4q6ApMd1SjuF9Frg/formResponse'

# 환경 변수에서 API 키 가져오기
# 주의: API 키는 환경 변수나 Streamlit Secrets를 통해 설정해야 합니다
# 절대 코드에 직접 하드코딩하지 마세요!

# Streamlit Secrets에서 API 키 가져오기 (Streamlit Cloud에서 사용)
secrets_api_key = ""
secrets_endpoint = ""
secrets_type = "openai"

try:
    # Streamlit Secrets 접근 (여러 방법 시도)
    if hasattr(st, 'secrets'):
        # 방법 1: dict처럼 접근
        try:
            secrets_api_key = st.secrets.get("OPENAI_API_KEY", "") or st.secrets.get("ANTHROPIC_API_KEY", "") or st.secrets.get("CUSTOM_API_KEY", "")
            secrets_endpoint = st.secrets.get("API_ENDPOINT", "")
            secrets_type = st.secrets.get("API_TYPE", "openai")
        except:
            # 방법 2: 직접 접근
            try:
                if "OPENAI_API_KEY" in st.secrets:
                    secrets_api_key = st.secrets["OPENAI_API_KEY"]
                elif "ANTHROPIC_API_KEY" in st.secrets:
                    secrets_api_key = st.secrets["ANTHROPIC_API_KEY"]
                elif "CUSTOM_API_KEY" in st.secrets:
                    secrets_api_key = st.secrets["CUSTOM_API_KEY"]
                
                if "API_ENDPOINT" in st.secrets:
                    secrets_endpoint = st.secrets["API_ENDPOINT"]
                if "API_TYPE" in st.secrets:
                    secrets_type = st.secrets["API_TYPE"]
            except:
                pass
except Exception as e:
    # Secrets가 없거나 접근할 수 없는 경우 (로컬 개발 환경)
    pass

# 환경 변수에서 API 키 가져오기 (로컬 개발 시 사용)
DEFAULT_API_KEY = (
    secrets_api_key
    or os.getenv("OPENAI_API_KEY", "") 
    or os.getenv("ANTHROPIC_API_KEY", "") 
    or os.getenv("CUSTOM_API_KEY", "")
)
DEFAULT_API_ENDPOINT = secrets_endpoint or os.getenv("API_ENDPOINT", "")
DEFAULT_API_TYPE = secrets_type or os.getenv("API_TYPE", "openai")

# 세션 상태 초기화
if "messages" not in st.session_state:
    st.session_state.messages = []

# API 키는 항상 DEFAULT_API_KEY로 설정 (Secrets/환경 변수가 있으면 자동 사용)
# 사용자가 수동으로 변경하지 않는 한 항상 최신 값 유지
if DEFAULT_API_KEY:
    # Secrets나 환경 변수에서 API 키가 있으면 항상 사용
    st.session_state.api_key = DEFAULT_API_KEY
    st.session_state.api_endpoint = DEFAULT_API_ENDPOINT
    st.session_state.api_type = DEFAULT_API_TYPE
else:
    # API 키가 없으면 세션 상태 초기화 (사용자가 수동 입력 가능)
    if "api_key" not in st.session_state:
        st.session_state.api_key = ""
    if "api_endpoint" not in st.session_state:
        st.session_state.api_endpoint = ""
    if "api_type" not in st.session_state:
        st.session_state.api_type = "openai"

# API 호출 함수
def call_chat_api(user_message: str, conversation_history: List[Dict], api_key: str, api_endpoint: str, api_type: str) -> str:
    """
    챗봇 API를 호출하여 응답을 받는 함수
    
    Args:
        user_message: 사용자 메시지
        conversation_history: 대화 기록
        api_key: API 키
        api_endpoint: API 엔드포인트 URL
        api_type: API 타입 (openai, anthropic, custom)
    
    Returns:
        챗봇의 응답 텍스트
    """
    try:
        if api_type == "openai":
            # OpenAI API 형식
            headers = {
                "Authorization": f"Bearer {api_key}",
                "Content-Type": "application/json"
            }
            
            # 시스템 프롬프트 (운동 관련 전문가 역할)
            system_message = {
                "role": "system",
                "content": "당신은 운동과 건강에 대해 친절하게 조언해주는 전문가입니다. 사용자의 운동 관련 질문에 대해 도움이 되는 답변을 제공해주세요."
            }
            
            # 메시지 구성
            messages = [system_message] + conversation_history + [{"role": "user", "content": user_message}]
            
            payload = {
                "model": "gpt-3.5-turbo",
                "messages": messages,
                "temperature": 0.7,
                "max_tokens": 500
            }
            
            response = requests.post(
                api_endpoint or "https://api.openai.com/v1/chat/completions",
                headers=headers,
                json=payload,
                timeout=30
            )
            
            if response.status_code == 200:
                result = response.json()
                return result["choices"][0]["message"]["content"]
            else:
                return f"API 오류: {response.status_code} - {response.text}"
                
        elif api_type == "anthropic":
            # Anthropic Claude API 형식
            headers = {
                "x-api-key": api_key,
                "anthropic-version": "2023-06-01",
                "Content-Type": "application/json"
            }
            
            # 시스템 프롬프트
            system_prompt = "당신은 운동과 건강에 대해 친절하게 조언해주는 전문가입니다. 사용자의 운동 관련 질문에 대해 도움이 되는 답변을 제공해주세요."
            
            # 메시지 구성
            messages = conversation_history + [{"role": "user", "content": user_message}]
            
            payload = {
                "model": "claude-3-sonnet-20240229",
                "max_tokens": 500,
                "system": system_prompt,
                "messages": messages
            }
            
            response = requests.post(
                api_endpoint or "https://api.anthropic.com/v1/messages",
                headers=headers,
                json=payload,
                timeout=30
            )
            
            if response.status_code == 200:
                result = response.json()
                return result["content"][0]["text"]
            else:
                return f"API 오류: {response.status_code} - {response.text}"
                
        elif api_type == "custom":
            # 사용자 지정 API 형식
            headers = {
                "Authorization": f"Bearer {api_key}",
                "Content-Type": "application/json"
            }
            
            # 사용자 지정 API 형식 (일반적인 형식)
            payload = {
                "messages": conversation_history + [{"role": "user", "content": user_message}],
                "system_prompt": "당신은 운동과 건강에 대해 친절하게 조언해주는 전문가입니다."
            }
            
            response = requests.post(
                api_endpoint,
                headers=headers,
                json=payload,
                timeout=30
            )
            
            if response.status_code == 200:
                result = response.json()
                # 응답 형식은 API에 따라 다를 수 있으므로 일반적인 형식으로 처리
                if "message" in result:
                    return result["message"]
                elif "content" in result:
                    return result["content"]
                elif "response" in result:
                    return result["response"]
                elif "text" in result:
                    return result["text"]
                else:
                    return str(result)
            else:
                return f"API 오류: {response.status_code} - {response.text}"
        else:
            return "지원하지 않는 API 타입입니다."
            
    except requests.exceptions.RequestException as e:
        return f"API 호출 중 오류 발생: {str(e)}"
    except Exception as e:
        return f"오류 발생: {str(e)}"

# 대화 기록을 텍스트로 변환
def format_conversation_history(messages: List[Dict]) -> str:
    """대화 기록을 읽기 쉬운 텍스트 형식으로 변환"""
    if not messages:
        return "대화 기록이 없습니다."
    
    formatted = "=== 챗봇 대화 기록 ===\n\n"
    for i, msg in enumerate(messages, 1):
        role = "사용자" if msg["role"] == "user" else "챗봇"
        formatted += f"[{i}] {role}: {msg['content']}\n\n"
    
    return formatted

# 사이드바 - API 설정
with st.sidebar:
    st.header("⚙️ API 설정")
    st.markdown("---")
    
    # Streamlit Secrets나 환경 변수에서 API 키가 자동으로 설정되어 있는지 확인
    # session_state.api_key도 확인 (사용자가 수동으로 변경했을 수 있음)
    has_auto_api_key = bool(DEFAULT_API_KEY)
    current_api_key = st.session_state.api_key or DEFAULT_API_KEY
    
    if has_auto_api_key:
        # 자동으로 API 키가 설정된 경우 (Streamlit Cloud Secrets 또는 환경 변수)
        st.success("✅ API 키가 자동으로 설정되었습니다!")
        st.caption("(Streamlit Secrets 또는 환경 변수에서 불러옴)")
        st.info("🔒 API 키는 안전하게 관리되고 있으며 코드에 노출되지 않습니다.")
        
        # API 타입만 선택 가능
        api_type = st.selectbox(
            "🔧 API 타입 선택",
            ["openai", "anthropic", "custom"],
            index=0 if st.session_state.api_type == "openai" else (1 if st.session_state.api_type == "anthropic" else 2),
            help="사용할 API 타입을 선택하세요"
        )
        st.session_state.api_type = api_type
        
        # API 키는 자동으로 설정된 값 사용 (항상 최신 값으로 업데이트)
        # 사용자가 수동으로 변경한 경우가 아니면 DEFAULT_API_KEY 사용
        if not st.session_state.api_key or st.session_state.api_key == "":
            st.session_state.api_key = DEFAULT_API_KEY
        # DEFAULT_API_KEY가 변경되었으면 업데이트 (Secrets가 나중에 설정된 경우)
        elif DEFAULT_API_KEY and st.session_state.api_key != DEFAULT_API_KEY:
            # 사용자가 수동으로 입력한 키가 아니면 업데이트
            st.session_state.api_key = DEFAULT_API_KEY
        
        if api_type == "custom":
            st.markdown("---")
            api_endpoint = st.text_input(
                "🌐 API 엔드포인트",
                value=st.session_state.api_endpoint or DEFAULT_API_ENDPOINT,
                help="사용자 지정 API 엔드포인트 URL을 입력하세요",
                placeholder="https://api.example.com/chat"
            )
            st.session_state.api_endpoint = api_endpoint
        else:
            st.session_state.api_endpoint = DEFAULT_API_ENDPOINT
        
        # 고급 설정 (선택사항)
        with st.expander("⚙️ 고급 설정 (선택사항)"):
            st.markdown("""
            **현재 설정:**
            - API 키: 자동 설정됨 (Secrets/환경 변수)
            - API 타입: {api_type}
            """.format(api_type=api_type))
            
            # 수동으로 API 키 변경하고 싶은 경우 (로컬 개발용)
            manual_key = st.text_input(
                "🔑 API 키 수동 변경 (선택사항)",
                type="password",
                help="로컬 개발 시에만 사용. 기본값을 덮어씁니다.",
                placeholder="비워두면 자동 설정값 사용"
            )
            if manual_key:
                st.session_state.api_key = manual_key
                st.warning("⚠️ 수동으로 입력한 키가 사용됩니다.")
    
    else:
        # API 키가 자동으로 설정되지 않은 경우 (로컬 개발 시)
        st.markdown("**📍 API 키 입력**")
        st.info("👈 여기 사이드바에서 API 키를 입력하세요!")
        st.markdown("---")
        
        api_type = st.selectbox(
            "🔧 API 타입 선택",
            ["openai", "anthropic", "custom"],
            index=0 if st.session_state.api_type == "openai" else (1 if st.session_state.api_type == "anthropic" else 2),
            help="사용할 API 타입을 선택하세요"
        )
        st.session_state.api_type = api_type
        
        st.markdown("---")
        
        api_key = st.text_input(
            "🔑 API 키 입력",
            value=st.session_state.api_key,
            type="password",
            help="API 키를 입력하세요.",
            placeholder="sk-... 또는 여기에 입력"
        )
        st.session_state.api_key = api_key
        
        if api_key:
            st.success("✅ API 키가 설정되었습니다!")
        else:
            st.warning("⚠️ API 키를 입력해주세요.")
        
        if api_type == "custom":
            st.markdown("---")
            api_endpoint = st.text_input(
                "🌐 API 엔드포인트",
                value=st.session_state.api_endpoint,
                help="사용자 지정 API 엔드포인트 URL을 입력하세요",
                placeholder="https://api.example.com/chat"
            )
            st.session_state.api_endpoint = api_endpoint
        else:
            st.session_state.api_endpoint = ""
        
        st.markdown("---")
        with st.expander("💡 API 키 설정 방법"):
            st.markdown("""
            **방법 1: 사이드바에서 입력**
            - 위의 "API 키 입력" 필드에 직접 입력하세요
            - 입력한 키는 이 세션 동안만 유지됩니다
            
            **방법 2: 환경 변수 사용 (로컬 개발)**
            ```bash
            # Windows (PowerShell)
            $env:OPENAI_API_KEY="sk-your-key-here"
            
            # Windows (CMD)
            set OPENAI_API_KEY=sk-your-key-here
            
            # Mac/Linux
            export OPENAI_API_KEY="sk-your-key-here"
            ```
            
            **방법 3: Streamlit Cloud Secrets (배포 시)**
            - Streamlit Cloud Settings → Secrets에서 설정
            - 자동으로 적용되며 코드에 노출되지 않습니다
            """)
    
    st.divider()
    
    # 대화 기록 초기화 버튼
    if st.button("🗑️ 대화 기록 초기화", use_container_width=True):
        st.session_state.messages = []
        st.rerun()
    
    st.divider()
    
    # 대화 기록 미리보기
    st.subheader("💬 대화 기록")
    if st.session_state.messages:
        st.info(f"총 {len(st.session_state.messages)}개의 메시지")
        with st.expander("대화 기록 보기"):
            st.text(format_conversation_history(st.session_state.messages))
    else:
        st.info("아직 대화가 없습니다.")

# 메인 영역
st.title("📝 설문 조사 with 챗봇")

# API 키 설정 안내
if st.session_state.api_key:
    # API 키가 자동으로 설정된 경우 (Secrets/환경 변수)
    if DEFAULT_API_KEY and st.session_state.api_key == DEFAULT_API_KEY:
        st.success("✅ API 키가 자동으로 설정되었습니다. 챗봇을 사용할 수 있습니다!")
        st.caption("🔒 API 키는 Streamlit Secrets 또는 환경 변수에서 안전하게 관리되고 있습니다.")
    else:
        st.success("✅ API 키가 설정되어 있습니다. 챗봇을 사용할 수 있습니다!")
else:
    st.warning("""
    ⚠️ **API 키가 설정되지 않았습니다!**
    
    👉 **왼쪽 사이드바(⚙️ API 설정)**에서 API 키를 입력해주세요.
    
    또는 환경 변수로 설정할 수도 있습니다:
    - `OPENAI_API_KEY` (OpenAI 사용 시)
    - `ANTHROPIC_API_KEY` (Anthropic 사용 시)
    - `CUSTOM_API_KEY` (사용자 지정 API 사용 시)
    
    **Streamlit Cloud 배포 시:**
    - Settings → Secrets에서 `OPENAI_API_KEY` 설정
    - 자동으로 적용되며 코드에 노출되지 않습니다
    """)
    st.markdown("---")

# 탭으로 구분
tab1, tab2 = st.tabs(["💬 챗봇과 대화하기", "📋 설문 제출"])

# 탭 1: 챗봇
with tab1:
    st.markdown("### 운동 관련 질문을 챗봇에게 물어보세요!")
    
    # API 키 확인
    if not st.session_state.api_key:
        st.warning("⚠️ 사이드바에서 API 키를 설정해주세요.")
    
    # 챗봇 메시지 표시
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])
    
    # 사용자 입력
    if prompt := st.chat_input("운동에 대해 궁금한 것을 물어보세요..."):
        # API 키가 없으면 경고
        if not st.session_state.api_key:
            st.error("❌ API 키를 먼저 설정해주세요!")
        else:
            # 사용자 메시지 추가
            st.session_state.messages.append({"role": "user", "content": prompt})
            with st.chat_message("user"):
                st.markdown(prompt)
            
            # 챗봇 응답 생성
            with st.chat_message("assistant"):
                with st.spinner("답변을 생성하는 중..."):
                    # 대화 기록 준비 (마지막 사용자 메시지 제외)
                    conversation_history = st.session_state.messages[:-1]
                    
                    # API 호출
                    response = call_chat_api(
                        prompt,
                        conversation_history,
                        st.session_state.api_key,
                        st.session_state.api_endpoint,
                        st.session_state.api_type
                    )
                    
                    st.markdown(response)
            
            # 챗봇 응답 추가
            st.session_state.messages.append({"role": "assistant", "content": response})

# 탭 2: 설문 제출
with tab2:
    st.markdown("### 설문 정보를 입력하고 제출하세요")
    
    # 폼 생성
    with st.form("survey_form", clear_on_submit=False):
        col1, col2 = st.columns(2)
        
        with col1:
            # 이름, 학번 입력
            name = st.text_input(
                "이름, 학번",
                placeholder="예: 홍길동, 20240001",
                help="이름과 학번을 입력해주세요"
            )
        
        with col2:
            # 좋아하는 운동 입력
            exercise = st.text_input(
                "좋아하는 운동",
                placeholder="예: 축구, 농구, 수영 등",
                help="좋아하는 운동을 입력해주세요"
            )
        
        # 이유 입력
        reason = st.text_area(
            "이유",
            placeholder="이유를 입력해주세요",
            help="해당 운동을 좋아하는 이유를 입력해주세요",
            height=100
        )
        
        # 대화 기록 포함 옵션
        include_chat = st.checkbox(
            "챗봇 대화 기록 포함",
            value=True,
            help="체크하면 챗봇과의 대화 기록도 함께 제출됩니다"
        )
        
        # 대화 기록 미리보기
        if include_chat and st.session_state.messages:
            with st.expander("📝 포함될 대화 기록 미리보기"):
                st.text(format_conversation_history(st.session_state.messages))
        
        st.divider()
        
        # 제출 버튼
        submitted = st.form_submit_button("📤 제출하기", use_container_width=True)
        
        if submitted:
            # 입력값 검증
            if not name or not exercise or not reason:
                st.error("❌ 모든 필드를 입력해주세요.")
            else:
                # Google Form에 데이터 제출
                try:
                    with st.spinner("제출 중..."):
                        # 이유 필드에 대화 기록 포함 여부 결정
                        final_reason = reason
                        if include_chat and st.session_state.messages:
                            chat_history = format_conversation_history(st.session_state.messages)
                            final_reason = f"{reason}\n\n{chat_history}"
                        
                        # Google Form entry points
                        form_data = {
                            'entry.1896850690': name,
                            'entry.2098074001': exercise,
                            'entry.75691538': final_reason
                        }
                        
                        # POST 요청 전송
                        response = requests.post(
                            GOOGLE_FORM_URL,
                            data=form_data,
                            timeout=10
                        )
                        
                        # 응답 확인 (Google Form은 200 상태 코드를 반환)
                        if response.status_code == 200:
                            st.success("✅ 제출이 완료되었습니다!")
                            if include_chat and st.session_state.messages:
                                st.info(f"💬 챗봇 대화 기록 {len(st.session_state.messages)}개도 함께 제출되었습니다.")
                        else:
                            st.warning("⚠️ 제출은 완료되었지만 응답을 확인할 수 없습니다.")
                            
                except requests.exceptions.RequestException as e:
                    st.error(f"❌ 제출 중 오류가 발생했습니다: {str(e)}")
                    st.info("인터넷 연결을 확인하고 다시 시도해주세요.")
