from modules.avatar_window import avatar_app
import threading
import time

def test_logic():
    print("Window launched. Waiting 5 seconds...")
    time.sleep(5)
    
    print("Testing Gestures...")
    avatar_app.perform_gesture("think")
    time.sleep(2)
    avatar_app.perform_gesture("talk")
    time.sleep(2)
    
    print("Testing Lip Sync...")
    avatar_app.set_talking(True)
    time.sleep(3)
    avatar_app.set_talking(False)
    
    print("Test Complete. Close the window manually if it doesn't close.")

def test_avatar():
    print("Testing Avatar Window...")
    
    # Launch logic in thread
    t = threading.Thread(target=test_logic)
    t.daemon = True
    t.start()
    
    # Launch window in main thread
    avatar_app.start_window()

if __name__ == "__main__":
    test_avatar()
