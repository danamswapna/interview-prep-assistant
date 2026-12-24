from pathlib import Path

from src.analyzer import AnalysisError, analyze_resume, unsupported_skills

text = Path("sample_resume.txt").read_text(encoding="utf-8")

try:
    resume = analyze_resume(text)
except AnalysisError as error:
    print(error)
    print("Reason:", repr(error.__cause__))
else:
    print(resume.model_dump_json(indent=2))
    print("Check these:", unsupported_skills(resume, text))