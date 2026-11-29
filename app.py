import tfidf_matcher
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import json
from pathlib import Path
app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# path查询
terms_path = Path(__file__).with_name("terms.json")
terms = json.loads(terms_path.read_text(encoding="utf-8"))

# 初始化术语表
terms_lookup = {}
for item in terms:
    terms_lookup[item["term"].lower()] = item
    for alias in item["aliases"]:
        terms_lookup[alias.lower()] = item

def exact_match(keyword):
    """
    根据术语名或别名查找知识卡。
    Args:
        keyword: 用户输入的术语词。
    Returns:
        dict: 返回对应术语名的整张知识卡。包含
        查询结果 found (bool) ,术语名标签 term_id (str) ,术语名 term  (str) ,术语名对应解释 answer (str) ,准确度 score (float) ,使用匹配器 matcher (str)
    """
    normalized = keyword.strip().lower()
    if normalized not in terms_lookup:
        return None

    item = terms_lookup[normalized]
    return {
        "found": True,
        "term_id": item["id"],
        "term": item["term"],
        "answer": item["answer"],
        "example": item["example"],
        "score": 1.0,
        "matcher": "exact"
    }

@app.get("/api/health")
def health():
    return {'status': 'ok'}
@app.get("/api/terms")
def get_terms():
    return terms
@app.get("/api/search")
def search(keyword: str):
    """
    处理前端发来的搜索请求。
    Args:
        keyword (str): 用户输入的关键词（由 FastAPI 自动从 URL Query 参数提取）
    Returns:
        dict: 包含 found (bool) 和 answer (str) 的字典，FastAPI 会自动将其序列化为 JSON
    """
    result = exact_match(keyword)

    if result is None:
        result = tfidf_matcher.tfidf_match(keyword)
    if result is None:
        return {
            "found": False,
            "answer": "看不懂 :( "
        }
    return result