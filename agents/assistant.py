from autogen import AssistantAgent
from tools.image_analysis import analyze_medical_image
from agno.tools.duckduckgo import DuckDuckGoSearchTool
from agno.tools.gemini import GoogleGeminiTool

# إعداد الأدوات
ddg_tool = DuckDuckGoSearchTool()
gemini_tool = GoogleGeminiTool(api_key="YOUR_GOOGLE_API_KEY")

# إعداد الوكيل المساعد
assistant = AssistantAgent(
    name="medical_assistant",
    llm_config={
        "config_list": [
            {
                "model": "gpt-4",  # أو gpt-4o أو gemini-pro
                "api_key": "YOUR_OPENAI_API_KEY",  # سيتم استبداله لاحقًا من config.py
            }
        ],
        "tools": [
            analyze_medical_image,
            ddg_tool,
            gemini_tool
        ],
    }
)

