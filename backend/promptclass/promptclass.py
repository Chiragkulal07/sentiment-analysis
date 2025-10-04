# Objective: We will create a CLI to interact with different choice of inputs and based on the choice, we can expect the output
# We are going to basically create a prompt_template.py

# Here we will have the python script for the entire CLI that we will build 
# Hint: So, you can build an entire frontend interface like a menu interface which can have buttons or....

# We will create a Menu : 1. Sentiment Analysis 2. Data Extraction and 3. Customer support classification

# Sentiment analysis - product review
# Data Extraction - Resume Data extraction
# Customer Support Classification - Classify the customer email and determine its priority - "My subscription is not working properly - High" "Awesome product will recommend to other - Low"

import json 
import requests
from backend.prompttemplate.promptTemplate import PromptTemplates

import time

class PromptEngineeringMenu:
    """Simplified menu showcase for comparing Zero-Shot vs Few-Shot prompting."""
    
    def __init__(self,api_key):
        self.api_key = api_key
        self.api_url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash-preview-05-20:generateContent?key={api_key}"
        self.templates = PromptTemplates()
        self.scenarios = {
            "customer_support": "Customer Support Email Classification",
            "sentiment_analysis": "Product Review Sentiment Analysis",
            "data_extraction": "Resume Information Extraction"
        }
        
    def call_gemini_api(self, prompt: str, system_instruction:str = "") -> str:
        """Make API call to Gemini with error handling"""
        payload = {
            "contents": [{"parts": [{"text": prompt}]}],
            "systemInstruction":  {"parts": [{"text": system_instruction}]} if system_instruction else None,
        }
        
        try:
        # Use synchronous requests.post for simplicity in a script demo
            response = requests.post(self.api_url, headers={'Content-Type': 'application/json'}, data=json.dumps(payload))
            response.raise_for_status() # Raises HTTPError for bad responses (4xx or 5xx)
        
            result = response.json()
        
            # Safely extract the generated text
            return result['candidates'][0]['content']['parts'][0]['text'].strip()
            
        except requests.exceptions.RequestException as e:
            return f"Error during API call: {e}"
        
    def run_comparison(self, scenario: str,data_item: str): # To compare zero-shot vs few-shot 
        print("------------------------------")
        print(f"Testing with: {data_item[:80]}")
        print("------------------------------")
        
        # Get prompt templates 
        zero_shot_templates = self.templates.get_zero_shot_promopts()
        few_shot_templates = self.templates.get_few_shot_prompts()
        
        # Zero-shot prompting
        print("ZERO SHOT PROMPTING:")
        print("-" * 30)
        zero_prompt = zero_shot_templates[scenario]["prompt"].format(data=data_item)
        zero_system = zero_shot_templates[scenario]["system"]
        zero_result = self.call_gemini_api(zero_prompt,zero_system)

        print(f"Result: {zero_result}")

        time.sleep(6) # API Rate Limiting
        
        # Few-shot prompting
        print("FEW SHOT PROMPTING:")
        print("-" * 30)
        few_prompt = few_shot_templates[scenario]["prompt"].format(data=data_item)
        few_system = few_shot_templates[scenario]["system"]
        few_result = self.call_gemini_api(few_prompt,few_system)
        
        print(f"Result: {few_result}")
        
        return {"zero_shot": zero_result, "few_shot": few_result}
    
    
    
        
    
        
                 
        
