from fastapi import APIRouter
from pydantic import BaseModel
from backend.services.baseline import keyword_match
from backend.services.semantic_retrieval import semantic_match

router = APIRouter()

class SymptomInput(BaseModel):
    symptoms: str

@router.post("/compare")
def compare_diagnosis(data: SymptomInput):
    baseline_result = keyword_match(data.symptoms)
    semantic_result = semantic_match(data.symptoms)

    return {
        "input_symptoms": data.symptoms,
        "baseline_result": baseline_result,
        "semantic_result": semantic_result,
    }