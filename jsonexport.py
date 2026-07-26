import json
import mysql.connector

conn = mysql.connector.connect(host="localhost", user="root", password="password", database="gamdb")
cursor = conn.cursor()

cursor.execute("SELECT category_id, name, fandom_id FROM categories WHERE fandom_id = 1")
categories = [{"category_id": r[0], "name": r[1], "fandom_id": r[2]} for r in cursor.fetchall()]

cursor.execute("SELECT question_id, question_text, answer_text, incorrect_answer_1, incorrect_answer_2, score_value, category_id FROM questions")
questions = [{"question_id": r[0], "question_text": r[1], "answer_text": r[2], "incorrect_answer_1": r[3], "incorrect_answer_2": r[4], "score_value": r[5], "category_id": r[6]} for r in cursor.fetchall()]

with open("local_data.json", "w") as f:
    json.dump({"categories": categories, "questions": questions}, f, indent=2)