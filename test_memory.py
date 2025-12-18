from modules.memory import save_memory, get_memory, get_all_memories_as_text
import os
import json

def test_memory():
    print("Testing Memory Module...")
    
    # Clean up previous test
    if os.path.exists("long_term_memory.json"):
        os.remove("long_term_memory.json")
        
    # Test Save
    print("Saving memory...")
    save_memory("note_1", "My favorite color is blue")
    save_memory("note_2", "I live in Mumbai")
    
    # Test Get
    print("Retrieving memory...")
    val1 = get_memory("note_1")
    print(f"note_1: {val1}")
    assert val1 == "My favorite color is blue"
    
    # Test All Memories Text
    print("Getting all memories as text...")
    text = get_all_memories_as_text()
    print(f"Full Text: {text}")
    assert "note_1 is My favorite color is blue" in text
    assert "note_2 is I live in Mumbai" in text
    
    print("Memory Module Test Passed!")

if __name__ == "__main__":
    test_memory()
