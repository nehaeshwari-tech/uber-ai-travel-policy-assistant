import uuid
from groq import RateLimitError
from flask import Flask, jsonify, render_template, request, session

from src.agent import TravelPolicyAgent
import markdown

app = Flask(__name__)
app.secret_key = "travel-policy-assistant-demo"

agent = TravelPolicyAgent()


@app.route("/", methods=["GET"])
def home():
    return render_template("index.html")


@app.route("/ask", methods=["POST"])
def ask():
    try:
        data = request.get_json(silent=True) or {}

        employee_id = data.get("employee_id", "").strip()
        question = data.get("question", "").strip()

        if not question:
            return jsonify({
                "error": "Please enter a question."
            }), 400

        if "session_id" not in session:
            session["session_id"] = str(uuid.uuid4())

        session_id = session["session_id"]

        if employee_id:
            agent_question = (
                f"Employee ID: {employee_id}. "
                f"Question: {question}"
            )
        else:
            agent_question = question

        answer = agent.run(
            agent_question,
            session_id=session_id
        )

        formatted_answer = markdown.markdown(
            answer,
            extensions=["tables", "fenced_code", "nl2br"]
        )

        return jsonify({
            "answer": answer,
            "formatted_answer": formatted_answer,
            "history": agent.memory.get_history(session_id)
        })
    except RateLimitError as error:
        app.logger.warning("Groq API rate limit reached: %s", error)
        
        return jsonify({
            "error": "The AI assistant has temporarily reached its usage limit. Please try again after some time."
        }), 429
    
    except Exception:
        app.logger.exception("Error processing assistant request")
        return jsonify({
            "error": "Unable to process your request. Please try again."
        }), 500


@app.route("/clear", methods=["POST"])
def clear():
    session_id = session.get("session_id")

    if session_id:
        agent.memory.clear_history(session_id)

    session.clear()

    return jsonify({
        "message": "Conversation cleared."
    })


@app.route("/health", methods=["GET"])
def health():
    return jsonify({
        "status": "healthy"
    })


if __name__ == "__main__":
    app.run(debug=True)