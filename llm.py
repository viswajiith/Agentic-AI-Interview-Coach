# llm.py
import requests

# ----------------------------
# Function: Get LLM feedback
# ----------------------------
def ollama_feedback(question, answer, model="llama3"):
    """
    Send question and answer to Ollama local API and return feedback.
    
    Parameters:
        question (str): Interview question asked
        answer (str): User's answer to evaluate
        model (str): Ollama model to use (default: "llama3")
    
    Returns:
        str: Feedback from the model
    """
    try:
        payload = {
            "model": model,
            "messages": [
                {"role": "system", "content": "You are an interview evaluator. Provide constructive feedback on the user's answer."},
                {"role": "user", "content": f"Question: {question}\nAnswer: {answer}"}
            ],
            "stream": False
        }

        response = requests.post("http://localhost:11434/api/chat", json=payload)
        data = response.json()

        # Safe extraction of LLM feedback
        feedback = data.get("message", {}).get("content", None)

        if feedback:
            return feedback.strip()
        else:
            return "No feedback generated from LLM."

    except requests.exceptions.RequestException as e:
        return f"Error connecting to Ollama API: {e}"
    except ValueError as e:
        return f"Error decoding JSON response: {e}"
    except Exception as e:
        return f"Unexpected error: {e}"

# ----------------------------
# Optional: Score calculation
# ----------------------------
def simple_score(answer, keywords=None):
    """
    A simple scoring function based on keyword matches.
    
    Parameters:
        answer (str): User's answer
        keywords (list of str): List of important words expected in answer
    
    Returns:
        int: Score out of 100
    """
    if not keywords:
        return 50  # Default average score

    answer_lower = answer.lower()
    matches = sum(1 for word in keywords if word.lower() in answer_lower)
    score = int((matches / len(keywords)) * 100)
    return min(score, 100)
