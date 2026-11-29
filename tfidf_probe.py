import tfidf_matcher
import json
from pathlib import Path

eval_path = Path(__file__).with_name("eval_questions.json")
eval_cases = json.loads(eval_path.read_text(encoding="utf-8"))

correct = 0
accepted_count = 0

for case in eval_cases:
    scores = tfidf_matcher.retrieval_scores(case["query"])
    best_index = scores.argmax()
    prediction = tfidf_matcher.terms[best_index]["id"]
    confidence = round(float(scores[best_index]),3)
    accepted = confidence >= tfidf_matcher.THRESHOLD

    print(case["query"])
    print("\t预测值:", prediction,
          "\t期望:", case["expected_id"],
          "\t置信度:", confidence,
          "\t是否采用:", accepted)

    if prediction == case["expected_id"]:
        correct += 1

    if accepted:
        accepted_count += 1

print("正确率：",correct/len(eval_cases)*100,"%")
print("采用数量：", accepted_count, "/", len(eval_cases))

test_questions = [
    "变量是什么",
    "Python 怎么安装",
    "数据库索引是什么",
    "HTML 表格怎么做",
    "Java 怎么读取文件",
    "面向对象是什么意思",
]

for question in test_questions:
    scores = tfidf_matcher.retrieval_scores(question)
    best_index = scores.argmax()
    best_score = float(scores[best_index])
    matched_term = tfidf_matcher.terms[best_index]["term"]
    accepted = best_score >= tfidf_matcher.THRESHOLD

    print(question)
    print(
        "\t最高候选:", matched_term,
        "\t分数:", round(best_score, 3),
        "\t是否采用:", accepted,
    )
