import os
import google.generativeai as genai

# Setup API Key
api_key = os.getenv("API_KEY")
genai.configure(api_key=api_key)
model = genai.GenerativeModel('gemini-1.5-flash')

# The core task we want to test
BASE_TASK = "Explain the concept of Quantum Entanglement."

# 10 Different Prompts using various Prompt Engineering techniques
prompts = {
    "1_Simple": f"{BASE_TASK}",
    "2_Persona": f"You are a PhD physicist. {BASE_TASK}",
    "3_Constraint": f"{BASE_TASK}. Do not use any mathematical equations, keep it purely conceptual.",
    "4_ELI5": f"{BASE_TASK}. Explain it like I am 5 years old.",
    "5_CoT_ChainOfThought": f"{BASE_TASK}. Let's think step by step to ensure the logic is clear.",
    "6_FewShot": f"Example: Gravity is a force. Query: {BASE_TASK}. Explain it using a similar analogy.",
    "7_Structured": f"{BASE_TASK}. Output the explanation in 3 distinct bullet points.",
    "8_Technical": f"{BASE_TASK}. Include standard notations and mention the EPR paradox.",
    "9_NegativeConstraint": f"{BASE_TASK}. Avoid using the word 'spooky'.",
    "10_Creative": f"{BASE_TASK}. Write a short, engaging analogy involving two coins."
}

def run_tests():
    print(f"🚀 Starting Prompt Engineering Test Suite")
    print(f"Task: {BASE_TASK}\n")
    print("=" * 60)

    results = {}

    for name, prompt in prompts.items():
        print(f"Testing: {name}...")
        try:
            response = model.generate_content(prompt)
            results[name] = response.text
            print(f"✅ Success")
        except Exception as e:
            results[name] = f"Error: {e}"
            print(f"❌ Failed")
            
    return results

def display_results(results):
    print("\n" + "="*60)
    print("📋 TEST RESULTS")
    print("="*60 + "\n")
    
    for name, response in results.items():
        print(f"--- PROMPT: {name} ---")
        print(response)
        print("-" * 30 + "\n")

if __name__ == "__main__":
    if not api_key:
        print("Error: API_KEY environment variable not set.")
    else:
        results = run_tests()
        display_results(results)