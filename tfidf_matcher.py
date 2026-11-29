THRESHOLD = 0.25 #置信度阈值

import json
from pathlib import Path
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

terms_path = Path(__file__).with_name("terms.json")
terms = json.loads(terms_path.read_text(encoding="utf-8"))

def build_term_profile(item):
    """
    将单条术语数据（字典）拍平，拼接成一段包含完整上下文的纯文本。
    :param item:包含术语信息的字典（dict）
    :return:拼接后的单条长字符串（str）
    """
    return " ".join([
        item["term"],
        " ".join(item["aliases"]),
        item["answer"],
        item["example"],
        " ".join(item["search_phrases"]),
    ])

term_documents = []
for item in terms:
    term_documents.append(build_term_profile(item))

vectorizer = TfidfVectorizer(analyzer="char", ngram_range=(2, 3))
term_matrix = vectorizer.fit_transform(term_documents)

def retrieval_scores(question):
    """
    采用余弦相似度算法，计算用户问题与术语库中所有术语的相似度得分。
    :param question:用户输入的查询文本（str）
    :return:包含了 术语库中每条术语的得分 的数组（array）
    """
    question_vector = vectorizer.transform([question])
    scores = cosine_similarity(question_vector, term_matrix)[0]
    return scores

def tfidf_match(question):
    """
    tfidf 匹配器本体。基于 TF-IDF 余弦相似度，为用户问题检索最匹配的术语。
    取余弦相似度最高分作为最终答案，如果分数比阈值低，则视为匹配失败。
    :param question:用户输入的查询文本（str）
    :return:匹配成功则返回术语对应的一串信息（dict）；反之则返回 None
    """
    scores = retrieval_scores(question)
    best_index = scores.argmax()
    best_score = float(scores[best_index])

    if best_score < THRESHOLD:
        return None

    item = terms[best_index]
    return {
        "found": True,
        "term_id": item["id"],
        "term": item["term"],
        "answer": item["answer"],
        "example": item["example"],
        "score": round(best_score, 3),
        "matcher": "tfidf"
    }