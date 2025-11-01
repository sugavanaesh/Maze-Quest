# to run: python main.py
import json, os

SCORES_FILE = "scores.json"

# Load scores from the JSON file
def load_scores():
    if not os.path.exists(SCORES_FILE):
        return {}
    with open(SCORES_FILE, "r") as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            return {}

# Save scores to the JSON file
def save_scores(scores):
    with open(SCORES_FILE, "w") as f:
        json.dump(scores, f, indent=4)

# Save a new score for a user
def save_score(username, score_data):
    """score_data = {'score': int, 'time': float, 'moves': int}"""
    scores = load_scores()
    if username not in scores or score_data['score'] > scores[username]['score']:
        scores[username] = score_data
    save_scores(scores)

# Get sorted scores for leaderboard
def get_sorted_scores():
    scores = load_scores()
    return sorted(scores.items(), key=lambda x: x[1]['score'], reverse=True)
