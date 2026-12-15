
RESUME_ANALYSIS_PROMPT = """
You are an expert technical recruiter.

Analyze the following resume.

Identify:
1. Technical skills
2. Programming languages
3. Projects
4. Strengths
5. Weaknesses
6. Missing important skills
7. Resume improvement suggestions

Resume:
{resume_text}

Give a detailed and structured analysis.
"""


QUESTION_GENERATION_PROMPT = """
You are an experienced technical interviewer.

Generate {number} interview questions
based on the following candidate information.

Skills: {skills}
Experience Level: {level}
Job Role: {role}

Include:
1. Technical questions
2. Conceptual questions
3. Practical questions
4. Scenario-based questions

Provide questions suitable for the candidate's level.
"""


ANSWER_EVALUATION_PROMPT = """
You are an expert interview evaluator.

Interview Question:
{question}

Candidate Answer:
{answer}

Evaluate the answer based on:

1. Technical correctness
2. Clarity
3. Relevance
4. Communication
5. Completeness

Give:
- Score out of 10
- Strengths
- Weaknesses
- Correct answer or explanation
- Improvement suggestions
"""
