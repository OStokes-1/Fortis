import json
import time
import os
import requests
import sys
import csv

# Configuration
BASE_URL = "http://127.0.0.1:8757"
TIMEOUT = 600  # 10 minutes timeout
RESULTS_DIR = "evaluation/results"

def load_questions():
    with open("evaluation/questions.json", "r") as f:
        return json.load(f)

def create_engagement(client_name, engagement_name):
    response = requests.post(f"{BASE_URL}/engagements", json={
        "client_name": client_name,
        "engagement_name": engagement_name
    }, timeout=TIMEOUT)
    return response.json()["id"]

def send_chat_message(engagement_id, message):
    response = requests.post(f"{BASE_URL}/chat", json={
        "engagement_id": engagement_id,
        "message": message
    }, timeout=TIMEOUT)
    
    # Check if response contains an error
    if "error" in response.json():
        return f"ERROR: Status {response.status_code} - {response.json()['error']}"
    
    return response.json()["reply"]

def main():
    if len(sys.argv) < 2:
        print("Usage: python evaluation/run_eval.py <run_name>")
        return
    
    run_name = sys.argv[1]
    
    questions = load_questions()
    
    print(f"Starting evaluation run: {run_name}")
    
    # Create results directory if it doesn't exist
    os.makedirs(RESULTS_DIR, exist_ok=True)
    
    # Prepare CSV file
    csv_file = os.path.join(RESULTS_DIR, f"{run_name}.csv")
    
    with open(csv_file, "w", newline="", encoding="utf-8") as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow(["id", "category", "question", "expected_answer", "reply", "seconds"])
    
    for i, q in enumerate(questions):
        question_id = q["id"]
        category = q["category"]
        question_text = q["question"]
        expected_answer = q["expected_answer"]
        
        print(f"Processing question {question_id}: {question_text[:50]}...")
        
        start_time = time.time()
        try:
            # Create engagement
            engagement_id = create_engagement("Evaluation", f"{run_name}_{question_id}")
            
            # Send chat message
            reply = send_chat_message(engagement_id, question_text)
            
        except Exception as e:
            reply = f"ERROR: {str(e)}"
        
        end_time = time.time()
        seconds = round(end_time - start_time, 2)
        
        # Save to CSV
        with open(csv_file, "a", newline="", encoding="utf-8") as csvfile:
            writer = csv.writer(csvfile)
            writer.writerow([question_id, category, question_text, expected_answer, reply, seconds])
        
        print(f"Question {question_id} completed in {seconds} seconds")

if __name__ == "__main__":
    main()