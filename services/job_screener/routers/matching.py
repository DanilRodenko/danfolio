from fastapi import APIRouter, Depends
import numpy as np
import xgboost as xgb
from sklearn.metrics.pairwise import cosine_similarity

from models import get_sbert, get_xgb
from utils.text_utils import skill_overlap, text_length_ratio
router = APIRouter()

@router.post("/match")
def match(resume_text: str, job_text: str,
          sbert=Depends(get_sbert),
          xgb_model=Depends(get_xgb)):

    resume_emb = sbert.encode(resume_text)
    job_emb = sbert.encode(job_text)

    cos = cosine_similarity(resume_emb.reshape(1, -1), job_emb.reshape(1, -1)).flatten()
    s_overlap = skill_overlap(resume_text, job_text)
    t_ratio = text_length_ratio(resume_text, job_text)
    diff = np.abs(resume_emb - job_emb)
    features = np.hstack([[cos[0], s_overlap, t_ratio], diff]).reshape(1, -1)

    score = float(xgb_model.predict_proba(features)[0][1])
    score_pct = round(min(max(score * 100, 0), 100), 1)

    return {
        "match_score": score_pct,
        "label": "Strong match" if score_pct >= 70 else "Partial match" if score_pct >= 40 else "Weak match"
    }