from fastapi import APIRouter, Depends
from pydantic import BaseModel
from backend.utils.auth_utils import get_current_doctor

router = APIRouter(prefix="/agent", tags=["agent"])

class AgentRequest(BaseModel):
    text: str

@router.post("/followup")
def followup_agent(payload: AgentRequest, current_doctor = Depends(get_current_doctor)):
    text = payload.text.lower()

    if "cardiac" in text or "chest pain" in text or "shortness of breath" in text:
        result = (
            "Recommended Follow-Up Plan:\n"
            "1. Monitor chest pain severity, breathing difficulty, and dizziness closely.\n"
            "2. Arrange cardiology follow-up within 24 to 48 hours.\n"
            "3. Repeat ECG and cardiac enzyme evaluation if symptoms persist.\n"
            "4. Advise immediate emergency care if pain worsens, fainting occurs, or breathing becomes difficult."
        )
    elif "migraine" in text or "headache" in text or "light sensitivity" in text:
        result = (
            "Recommended Follow-Up Plan:\n"
            "1. Encourage rest, hydration, and symptom tracking.\n"
            "2. Review trigger factors such as stress, sleep deprivation, and diet.\n"
            "3. Follow up in 1 week if symptoms continue.\n"
            "4. Seek urgent evaluation if headache becomes severe, sudden, or neurologic symptoms appear."
        )
    elif "pneumonia" in text or "cough" in text or "fever" in text:
        result = (
            "Recommended Follow-Up Plan:\n"
            "1. Monitor fever, cough, breathing pattern, and oxygen-related symptoms.\n"
            "2. Reassess clinically within 48 to 72 hours.\n"
            "3. Encourage hydration, medication adherence, and rest.\n"
            "4. Seek urgent care if breathing worsens, confusion develops, or fever persists."
        )
    else:
        result = (
            "Recommended Follow-Up Plan:\n"
            "1. Monitor symptoms and overall clinical progression.\n"
            "2. Reassess within a few days depending on severity.\n"
            "3. Review labs/imaging if symptoms persist.\n"
            "4. Escalate care if condition worsens or new symptoms develop."
        )

    return {"result": result}

@router.post("/icd10")
def icd10_agent(payload: AgentRequest, current_doctor = Depends(get_current_doctor)):
    text = payload.text.lower()

    codes = []

    if "migraine" in text or "headache" in text:
        codes.append("G43.909 - Migraine, unspecified, not intractable, without status migrainosus")
    if "pneumonia" in text:
        codes.append("J18.9 - Pneumonia, unspecified organism")
    if "cardiac" in text or "chest pain" in text:
        codes.append("R07.9 - Chest pain, unspecified")
    if "shortness of breath" in text or "breathing difficulty" in text:
        codes.append("R06.02 - Shortness of breath")
    if "flu" in text:
        codes.append("J11.1 - Influenza with other respiratory manifestations, virus not identified")
    if "asthma" in text or "wheezing" in text:
        codes.append("J45.909 - Unspecified asthma, uncomplicated")
    if "diabetes" in text:
        codes.append("E11.9 - Type 2 diabetes mellitus without complications")
    if "gastroenteritis" in text or "diarrhea" in text or "vomiting" in text:
        codes.append("A09 - Infectious gastroenteritis and colitis, unspecified")

    if not codes:
        codes.append("R69 - Illness, unspecified")

    return {"result": "\n".join(codes)}