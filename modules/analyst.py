import pandas as pd
import matplotlib.pyplot as plt
import io
import os

class TwinkuAnalyst:
    
    def create_excel(self, data_string, filename="Twinku_Report"):
        """
        Expects data_string in CSV format:
        Product,Price,Rating
        iPhone 15,70000,4.5
        Samsung S24,80000,4.7
        """
        try:
            # Convert string data to a real DataFrame
            from io import StringIO
            csv_data = StringIO(data_string)
            df = pd.read_csv(csv_data)
            
            # Save as Excel
            full_path = f"{filename}.xlsx"
            df.to_excel(full_path, index=False)
            
            # Open the file automatically
            os.system(f"start {full_path}")
            return f"I've created the report: {full_path}"
        except Exception as e:
            return f"I failed to create the Excel sheet: {e}"

    def create_chart(self, data_string):
        """
        Creates a simple bar chart from CSV data
        """
        try:
            from io import StringIO
            df = pd.read_csv(StringIO(data_string))
            
            # Assume first column is names, second is values
            x = df.iloc[:, 0]
            y = df.iloc[:, 1]
            
            plt.figure(figsize=(10, 6))
            plt.bar(x, y, color='skyblue')
            plt.title("Twinku Analysis")
            plt.xlabel(df.columns[0])
            plt.ylabel(df.columns[1])
            
            img_path = "chart.png"
            plt.savefig(img_path)
            plt.close()
            
            os.system(f"start {img_path}")
            return "I've plotted the data for you."
        except Exception as e:
            return f"Could not create chart: {e}"

# Analyst Explanation Workflow
import time
from modules.avatar_window import avatar_app
from modules.voice_out import speak as speak_neural

def explain_analysis(analysis_text):
    """
    Complex behavior sequence:
    1. Avatar thinks (Think Animation)
    2. Avatar points to screen (Point Animation)
    3. Avatar speaks (Talk Animation + Voice)
    4. Avatar returns to rest (Idle Animation)
    """
    
    # Phase 1: Thinking
    print("[Behavior] Thinking...")
    avatar_app.perform_gesture("think")
    time.sleep(2) # Fake processing time
    
    # Phase 2: Presenting
    print("[Behavior] Explaining...")
    avatar_app.perform_gesture("point") 
    
    # Phase 3: Speaking
    # We split long text so gestures can change, but for now, simple speaking:
    speak_neural(analysis_text) # This handles lip-sync internally via our previous code
    
    # Phase 4: Relax
    avatar_app.perform_gesture("idle")
