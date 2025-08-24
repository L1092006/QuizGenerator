from flask import Flask, request, jsonify, render_template, redirect, Response, session
import flask_session
import requests
import json
import openai
import time
import re
from openai import OpenAI

app = Flask(__name__)

client = OpenAI(
  base_url="https://openrouter.ai/api/v1",
  api_key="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",
)

# Configure session to use filesystem (instead of signed cookies)
app.config["SESSION_PERMANENT"] = False
app.config["SESSION_TYPE"] = "filesystem"
flask_session.Session(app)





@app.route('/')
def home_page():
    return render_template("index.html")





@app.route('/answer')
def query_answer():
    global texts
    global language
    topic = request.args.get('topic')
    num = request.args.get('number')
    session["language"] = request.args.get('language')
    if not topic or not num:
        return "Please provide enough infomation."
    try:
        num = int(num)
        if num < 1 or num > 15:
            return "Number of questions must be from 1 to 15."
    except ValueError:
        return "Number of questions must be a positive integer."
    start = time.time()
    while True:
        session["text"] = generate_list_of_dicts(num, topic)
        runtime = time.time() - start
        if isinstance(session["text"], str):
            return session["text"]
        elif session["text"]:
            break
        if runtime > 20 + num:
            return "Please try again."
    return render_template("answer.html", texts=session["text"])




@app.route('/quizzes', methods=['POST'])
def quizzes():
    return render_template("quizzes.html", texts=session["text"])




@app.route('/download', methods=['POST'])
def download():
    # Parse JSON from the form textarea
    texts = json.loads(request.form.get('texts', '[]'))
    if not texts:
        return "No content available for download.", 400

    # Generate downloadable content
    content = "\n\n".join([
        f"{item['question']}\n" +
        "\n".join([f"{value}" for key, value in item.items() if key != 'question'])
        for item in texts
    ])

    response = Response(content, mimetype='text/plain')
    response.headers["Content-Disposition"] = "attachment; filename=quiz_questions.txt"
    return response







# Functions

def generate_text(num, topic):
    """
    Generates quiz questions using the OpenAI API.

    Args:
        num (int): The number of quizzes to generate.

    Returns:
        str: The generated quiz content as a formatted string.

    Raises:
        RuntimeError: If the function fails to generate valid text after retries.
    """
    retry_count = 0
    max_retries = 5
    retry_delay = 2  # Initial delay in seconds
    num += 15
    while retry_count < max_retries:
        try:
            # Make the API request
            prompt = "Generate exactly " + str(num) + " quizzes about " + str(topic) + ". If it's the topic you can't discuss, start your response with (I can't fulfill this request.). Else, all the questions have to be formatted in an ordered list with normal numeric characters like 1, 2,... Enclose each question, its answer and its order number in <>. Provide 4 possible answers for each question in the format  A. B. C. D. Make sure to add * at the end of the right answer. For example: < 1. What is the result of 1 + 1 ? A. 2* B. 3 C. 4 D. 5 > < 2. What is the result of 2 times 2 ? A. 4* B. 3 C. 8 D. 10 >.  Your response has to contain only questions and their answers. No extra words."
            if session["language"] == "vie":
                prompt = prompt + "Reply in Vietnamese."
                num += 10
            elif session["language"] =="eng":
                prompt = prompt + "Reply in English."
            else:
                prompt = prompt + "Reply in " + str(session["language"]) + "."
                print(session["language"])
            response = client.chat.completions.create(
                model="meta-llama/llama-3.1-70b-instruct:free",
                messages=[
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                timeout=30  # Timeout in seconds
            )

            # Validate response
            if response.choices and len(response.choices) > 0:
                return response.choices[0].message.content.strip()

        except requests.exceptions.RequestException as e:
            print(f"Network error occurred: {e}")
        except Exception as e:
            print(f"Unexpected error occurred: {e}")

        # Exponential backoff before retrying
        retry_count += 1
        print(f"Retrying... ({retry_count}/{max_retries})")
        time.sleep(retry_delay)
        retry_delay *= 2  # Double the delay for each retry

    # If retries are exhausted
    raise RuntimeError("Failed to generate text after multiple attempts.")



def process_substring(substring):
    # Extract the question and answers
    match = re.match(
        r'^\s*(\d+)\.\s*(.*?)\?\s*A\.\s*(.*?)\s*B\.\s*(.*?)\s*C\.\s*(.*?)\s*D\.\s*(.*?)(?:\s*\*)?$',
        substring
    )
    if match:
        question = match.group(2).strip() + '?'
        answers = {
            'A': 'A. ' + match.group(3).strip(),
            'B': 'B. ' + match.group(4).strip(),
            'C': 'C. ' + match.group(5).strip(),
            'D': 'D. ' + match.group(6).strip()
        }

        # Identify and mark the correct answer
        check = False
        for key in answers:
            if '*' in answers[key]:
                answers[key] = answers[key].replace('*', '').strip() + ' (correct)'
                check = True
                break
        if check:
            session["order_number"] += 1
            return {'question': str(session["order_number"]) + '. ' +  question, **answers}
        else:
            return None
    else:
        return None

def generate_list_of_dicts(num, topic):
    session["order_number"] = 0
    long_string = generate_text(num, topic)
    print(long_string)
    if long_string.startswith("(I can't fulfill this request.)"):
        return long_string
    substrings = re.findall(r'<(?=.*\*)(.*?)>', long_string)
    sublist = []
    subdict = {}
    for substring in substrings:
        subdict = process_substring(substring)
        if subdict and session["order_number"] <= num:
            sublist.append(subdict)
    return sublist


if __name__ == '__main__':
    app.run(debug=True)


