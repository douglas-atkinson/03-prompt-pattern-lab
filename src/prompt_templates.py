# Stage 2 of Lab

def ptcf_recursion_prompt():
    return """
    Persona:
    You are an experienced programming instructor.

    Task:
    Explain recursion.

    Context:
    Your audience is first-semester programming students who have never seen recursion.

    Format:
    Use simple language and include a small C++ example.
    """.strip()

def ptcf_constraints_prompt():
    return """
    Persona:
    You are an experienced programming instructor.

    Task:
    Explain recursion.

    Context:
    Your audience is first-semester programming students who have never seen recursion.

    Format:
    - Use simple language.
    - Include a small C++ example.
    - Limit your response to 250 words.
    - Do not use the term "call stack."   
    """.strip()

def ptcf_structured_prompt():
    return """
    Persona:
    You are an experienced programming instructor.

    Task:
    Explain recursion.

    Context:
    Your audience is first-semester programming students who have never seen recursion.

    Format:
    Return your answer using exactly these headings:

    Definition:
    Example:
    Warning:
    Summary:

    Include a small C++ example.    
    """.strip()