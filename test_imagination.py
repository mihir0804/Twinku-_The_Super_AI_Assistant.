from modules.imagination import generate_selfie

def test_imagination():
    print("Testing Visual Imagination...")
    
    # Test generation
    prompt = "reading a book in a library"
    print(f"Generating image for: {prompt}")
    
    result = generate_selfie(prompt)
    
    print(f"Result: {result}")
    print("Check your browser to see if the image opened.")

if __name__ == "__main__":
    test_imagination()
