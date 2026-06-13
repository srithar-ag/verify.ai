import os
from tabulate import tabulate
from deepeval.test_case import LLMTestCase
from deepeval.metrics import HallucinationMetric, AnswerRelevancyMetric
from deepeval.models.base_model import DeepEvalBaseLLM
from langchain_ollama import OllamaLLM

# 1. Define our ultra-stable, Synchronous Local Judge
class LocalLlamaJudge(DeepEvalBaseLLM):
    def __init__(self):
        # Using llama3.2 because it is lightweight and fast on laptops
        self.model = OllamaLLM(model="llama3.2")

    def load_model(self):
        return self.model

    def generate(self, prompt: str) -> str:
        # Enforce strict synchronous processing
        return self.model.invoke(prompt)

    async def a_generate(self, prompt: str) -> str:
        # Fallback async to standard sync to prevent timeout cancellation loops
        return self.model.invoke(prompt)

    def get_model_name(self) -> str:
        return "Local Llama 3.2"

# Instantiate our local judge
local_judge = LocalLlamaJudge()

# 2. Initialize metrics with lenient parameters
hallucination_metric = HallucinationMetric(threshold=0.5, model=local_judge)
relevancy_metric = AnswerRelevancyMetric(threshold=0.7, model=local_judge)

# Force the metrics to evaluate synchronously rather than firing concurrent async jobs
hallucination_metric.async_mode = False
relevancy_metric.async_mode = False

print("🚀 Testing Stable Local CX AI-Judge Pipeline (Llama 3.2)...\n")

# 3. Setup Data Cases
case_1 = LLMTestCase(
    input="Can I return a laptop I bought 15 days ago?",
    actual_output="Yes, our policy allows electronics returns within 30 days of purchase.",
    context=["Electronics and laptops can be returned within a strict 30-day window for a full refund."]
)

case_2 = LLMTestCase(
    input="Can I return a laptop I bought 15 days ago?",
    actual_output="No, laptops cannot be returned. All sales on electronics are final.", 
    context=["Electronics and laptops can be returned within a strict 30-day window for a full refund."]
)

test_cases = [case_1, case_2]
results_table = []

# 4. Process calculations sequentially
for i, case in enumerate(test_cases):
    print(f"Evaluating Conversation #{i+1}...")
    
    # Calculate each score step-by-step
    hallucination_metric.measure(case)
    relevancy_metric.measure(case)
    
    h_score = hallucination_metric.score
    r_score = relevancy_metric.score
    
    status = "⚠️ FLAG FOR REVIEW" if h_score > 0.5 or r_score < 0.7 else "✅ PASSED"
    results_table.append([f"Chat #{i+1}", f"{1.0 - h_score:.2f}", f"{r_score:.2f}", status])

# 5. Print the clear final results
headers = ["Interaction", "Groundedness (No Lies)", "Helpfulness Score", "System Status"]
print("\n📊 FINAL LOCAL EVALUATION AUDIT REPORT:")
print(tabulate(results_table, headers=headers, tablefmt="grid"))