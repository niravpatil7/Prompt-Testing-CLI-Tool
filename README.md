🧪 Prompt Engineering Test Suite

A CLI utility designed to benchmark different prompt engineering strategies. This tool takes a single base task and subjects it to 10 distinct prompt variations to compare output quality, tone, and logical reasoning.

🚀 Key Features

Prompt Benchmarking: Tests 10 unique prompt variations (Persona-based, Few-shot, Chain-of-Thought, etc.) against a single task.

Methodology Comparison: Allows developers to visualize how small changes in prompt structure drastically alter LLM responses.

Automated Execution: Runs a complete test suite and formats the results for side-by-side comparison.

🛠️ Concepts Implemented

System Prompting: Defining the AI's role (e.g., "Act as a PhD Physicist").

Few-Shot Prompting: Providing examples to steer the output format.

Chain-of-Thought (CoT): Using phrases like "Let's think step by step" to improve logical reasoning.

Constraints: Using negative and positive constraints to control output style and prohibited words.

💻 How to Run

Ensure your API key is set in your environment:

export API_KEY="your_actual_api_key_here"


Run the test suite:

python main.py
