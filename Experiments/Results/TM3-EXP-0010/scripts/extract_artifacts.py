import json
from pathlib import Path

# Load Batch Results
batch_file = Path("Experiments/Results/TM3-EXP-0010/batch_results_20260110_152526.json")
with open(batch_file, 'r', encoding='utf-8') as f:
    data = json.load(f)

# Extract MATH-010
math_10 = next(c for c in data['cases'] if c['id'] == 'MATH-010')

# Save to artifacts
artifact_path = Path("Experiments/Results/TM3-EXP-0010/artifacts/math_010_exemplar.json")
with open(artifact_path, 'w', encoding='utf-8') as f:
    json.dump(math_10, f, indent=2)

print(f"Extracted MATH-010 to {artifact_path}")

# Extract MATH-001 (Tool Usage)
math_01 = next(c for c in data['cases'] if c['id'] == 'MATH-001')
artifact_path2 = Path("Experiments/Results/TM3-EXP-0010/artifacts/math_001_tool_usage.json")
with open(artifact_path2, 'w', encoding='utf-8') as f:
    json.dump(math_01, f, indent=2)

print(f"Extracted MATH-001 to {artifact_path2}")
