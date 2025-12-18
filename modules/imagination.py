import requests
import webbrowser
import time

def generate_selfie(prompt):
    # Base prompt to keep her looking like Twinku (Anime style, cute, short black hair)
    base_appearance = "anime style, cute girl with short black hair and brown eyes, digital art, masterpiece, 8k resolution"
    
    # Combine user request with her look
    final_prompt = f"{base_appearance}, {prompt}"
    
    # Encode prompt for URL
    encoded_prompt = requests.utils.quote(final_prompt)
    
    # Pollinations API URL (Free, no key needed)
    url = f"https://image.pollinations.ai/prompt/{encoded_prompt}"
    
    print(f"Generating image: {final_prompt}...")
    
    # Open the image directly in the browser
    webbrowser.open(url)
    
    return "I've generated that image for you! Check your browser."
