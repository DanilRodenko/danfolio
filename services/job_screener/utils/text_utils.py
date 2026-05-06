import re
from bs4 import BeautifulSoup


def clean_text(text):
    text = BeautifulSoup(text, "html.parser").get_text()
    text = text.lower()
    text = re.sub(r"[^\w\s]", " ", text)
    text = re.sub(r'\s+', ' ', text).strip()

    return text


def skill_overlap(resume_text, job_title_description):
    resume_text = set(resume_text.split())
    job_title_description = set(job_title_description.split())

    common = job_title_description.intersection(resume_text)
    ratio = len(common) / len(job_title_description) if job_title_description else 0
    return ratio


def text_length_ratio(resume_text, job_title_description):
    if len(resume_text) > len(job_title_description):
        res = len(job_title_description) / len(resume_text)
    elif len(job_title_description) > len(resume_text):
        res = len(resume_text) / len(job_title_description)
    else:
        res = 1
    return res

