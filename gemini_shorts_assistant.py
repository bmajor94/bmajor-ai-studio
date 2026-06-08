import os
import google.generativeai as genai

# 1. API 키 설정 (Google AI Studio에서 발급받은 키 사용)
# 보안을 위해 API 키는 코드에 직접 적지 않고 환경변수에서 불러오도록 설계
GOOGLE_API_KEY = os.environ.get("GEMINI_API_KEY")
genai.configure(api_key=GOOGLE_API_KEY)

def generate_shorts_script(long_context):
    """
    영상 기획안이나 긴 텍스트를 입력받아
    유튜브 숏폼(60초 이내) 스크립트와 카메라 연출 가이드를 생성하는 함수
    """
    # 2. 크리에이터 보조에 최적화된 고성능 멀티모달 모델 Gemini 1.5 Pro 설정
    model = genai.GenerativeModel('gemini-1.5-pro')
    
    # 3. 영상 프로덕션 실무에 맞춘 정교한 프롬프트 엔지니어링 (페르소나 부여)
    prompt = f"""
    You are an expert YouTube Shorts Director and Script Writer.
    Analyze the following raw production notes or video context, and transform it into a highly engaging 60-second Shorts Script.
    
    [Requirements]
    1. Hook (0~5s): Must have a powerful, attention-grabbing opening sentence.
    2. Body (5~50s): Keep the core message concise, fast-paced, and easy to understand.
    3. Call to Action (50~60s): End with a strong retention element (e.g., Subscribe, Comment).
    4. Format: Separate [Visual / Scene Guide] and [Audio / Spoken Script] clearly so the editor can understand immediately.
    5. Language: Please write the script in Korean.

    [Raw Video Context]
    {long_context}
    """
    
    try:
        # 4. Gemini API 호출 및 스크립트 생성
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        return f"Error generating script: {str(e)}"

if __name__ == "__main__":
    # 테스트용 가상 영상 기획 원본 (실무에서 겪는 긴 텍스트 예시)
    sample_production_notes = """
    오늘 촬영할 내용은 생성형 AI 기술이 영상 편집자들의 일자리를 뺏는 게 아니라, 오히려 단순 반복 작업을 획기적으로 줄여줘서 크리에이터가 기획과 본질에만 집중할 수 있게 돕는 보조 도구라는 점을 강조하고 싶음. 
    예를 들어 컷 편집이나 자막 추출 같은 번거로운 일들을 AI가 해 주면, 피디들은 더 재미있는 연출이나 스토리에 시간을 쓸 수 있음. 상생의 관점으로 가야 함.
    """
    
    print("=== [bmajor-ai-studio] Gemini API Shorts Script Generator Test ===")
    print("Analyzing production notes and generating script...\n")
    
    shorts_script = generate_shorts_script(sample_production_notes)
    
    print("=== Generated Korean Shorts Script ===")
    print(shorts_script)
