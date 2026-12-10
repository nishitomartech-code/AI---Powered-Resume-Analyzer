from typing import TypedDict
from langgraph.graph import StateGraph, END
from langchain_openai import   ChatOpenAI
from langchain_community.document_loader import PyPDFLoader
from MY_Key import api_key

# load resume
def load_resume(file_path):
    loader=PyPDFLoader(file_path)
    docs=loader.load()
    return"\n".join([docs.page_conten for doc in docs])

# state(shared data)
class ResumeState(TypedDcit):
    texr: str
    skills: str
    experiencce: str
    education: str
    quality: str
    final_score : str

llm=ChatOpenAI(model='gpt-4o-mini',api_key=api_key,temperature=0.3)

# node 1:skils

def analyze_skills(state:ResumeState):
    prompt=f"""Extract and evaluate key skills from this resume.
      Give:
       -Technical skills
       -Soft skills
       -Skill relevance(High/Medium/Low)
       
       Resume:
       {state['text']}"""
    
    result = llm.invoke(prompt)
    return {"skills":result.content}

# Node 2: Experience Analysis
def analyze_experience(state:ResumeState):
    prompt=f"""Analyze work experience from this resume.
      Give:
       -years of experience
       -Domain relevance
       -Project quality
       -Industry exposure
       
       Resume:
       {state['text']}"""
    
    result = llm.invoke(prompt)
    return {"experience":result.content}

# Node 3: Education Analysis
def analyze_education(state:ResumeState):
    prompt=f"""Analyze education from this resume.
      Give:
       -Degree
       -College tier
       -Certification
       
       Resume:
       {state['text']}"""
    
    result = llm.invoke(prompt)
    return {"education":result.content}

# Node 4:Resume Qaulity 
def analyze_quality(state:ResumeState):
    prompt=f"""Evaluate resume quality
      Give:
       -Formating
       -Clarity
       -ATS friendliness
       -Weaknesses
       
       Resume:
       {state['text']}"""
    
    result = llm.invoke(prompt)
    return {"quality":result.content}

# Node 5: Final HR Decision
def final_decision(state:ResumeState):
    prompt=f"""you are an HR manager.
        
        Based on:
        Skills:{state['skills']}
        Experience:{state['experience']}
        Education:{state['education']}
        Quality:{state['quality']}
        
        Provide:
        1. Final Score(out of 10)
        2. Hire/Reject decision
        3. Best suited job roles
        5.Improvement suggestions
       
      """
    
    result = llm.invoke(prompt)
    return {"final_score":result.content}

# build langraph
builder=StateGraph(ResumeState)

builder.add_node("skills",analyze_skills)
builder.add_node("experience",analyze_experience)
builder.add_node("education",analyze_education)
builder.add_node("quality",analyze_quality)

# flow
builder.set_entry_point("skills")
builder.add_edge("skills","experience")
builder.add_edge("experience","education")
builder.add_edge("education","quality")
builder.add_edge("quality","final")
builder.add_edge("final",END)

graph=builder.compile()


# Run

resume_text = load_resume("resume.pdf")

result = graph.invoke({
        "text":resume_text
    })
print("\n ==== HR AI Resume Evaluation ====\n")
print(result["final_score"])
















# resume_text=load_resume("resume.pdf")
# result=graph.invoke({
#     "text":resume_text
# })

# print("\n===== HR AI Resume Evaluation =====\n")
# print(result["final_score"])







    
