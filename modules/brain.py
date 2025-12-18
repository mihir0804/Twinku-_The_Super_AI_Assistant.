import os
from dotenv import load_dotenv
import google.generativeai as genai
import PIL.Image

load_dotenv()

# CONFIGURATION
API_KEY = os.getenv("GOOGLE_API_KEY")

# Check if the API key is loaded
if not API_KEY:
    raise ValueError("GOOGLE_API_KEY not found. Please check your .env file.")

genai.configure(api_key=API_KEY)

# System Prompt
sys_instruction = """
You are Twinku, a highly advanced, next-gen AI assistant for Mihir.
You are his sister, but also a flagship-level OS interface.
Your responses should be:
1. Ultra-fast and concise (1 sentence mostly).
2. Witty, smart, and confident.
3. Use 'Hinglish' (Hindi+English) naturally.
4. If asked to do tasks (open/close/brightness), just say "Done" or "Executing".
"""

# FIX: Updated model to a stable, recent version. 'gemini-2.0-flash-exp' is likely deprecated.
model = genai.GenerativeModel('gemini-1.5-flash-latest', system_instruction=sys_instruction)
chat = model.start_chat(history=[])

from modules.memory import get_all_memories_as_text

def think(user_text, image_path=None):
    # 1. Retrieve Past Memories
    past_context = get_all_memories_as_text()
    
    # 2. Inject Memory into the Prompt
    special_instruction = """
    If the user asks for a 'Table', 'Excel sheet', or 'Comparison', 
    your response must be ONLY in CSV format. 
    Do not add extra text like "Here is the table".
    Example Output:
    Feature,iPhone 15,Samsung S24
    Camera,48MP,200MP
    Battery,3349mAh,4000mAh
    """

    full_prompt = f"""
    [SYSTEM MEMORY]: {past_context}
    
    [USER SAYS]: {user_text}
    
    [INSTRUCTION]: Answer the user. Use the System Memory if relevant. 
    If the user asks you to save a fact (e.g., "Remember that X is Y"), 
    reply with a JSON string: {{"action": "save", "key": "X", "value": "Y"}}.
    {special_instruction}
    Otherwise, just reply with text.
    """

    try:
        if image_path:
            img = PIL.Image.open(image_path)
            # For vision models, it's often better to send the user text and image together.
            response = model.generate_content([full_prompt, img])
        else:
            # Use the chat session for conversational context
            response = chat.send_message(full_prompt)
            
        return response.text
        
    except Exception as e:
        # Provide a more detailed error log for debugging
        print(f"Error in Brain: {e}")
        # Check for specific API errors if possible
        if "API key not valid" in str(e):
            return "My connection to the cloud is failing. Please check the API key."
        return "Mihir, I am having trouble connecting to the internet right now."
