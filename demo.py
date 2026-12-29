"""从模拟记忆中检索当前有效、归属明确、可追溯的条目。"""
import re


def tokens(query):
    terms = re.findall(r'[a-z0-9_]+|[\u4e00-\u9fff]+', query.lower())
    result = []
    for term in terms:
        if re.fullmatch(r'[\u4e00-\u9fff]+', term):
            result += [term] + [term[i:i+2] for i in range(len(term)-1)]
        else:
            result.append(term)
    return list(dict.fromkeys(result))[:80]


def term_position(term, value):
    value=value.lower()
    if re.fullmatch(r'[a-z0-9_]+',term):
        match=re.search(r'(?<![a-z0-9_])'+re.escape(term)+r'(?![a-z0-9_])',value)
        return match.start() if match else -1
    return value.find(term)


def term_matches(term, value):
    return term_position(term,value)>=0



def search(query, records, subject="demo"):
    """Filter before ranking. Never use a different subject as fallback."""
    terms = tokens(query)
    hits = []
    for row in records:
        if row.get("subject") != subject or row.get("status") != "current":
            continue
        if not row.get("source"):
            continue
        matched = [term for term in terms if term_matches(term, row["text"])]
        if matched:
            score = sum(len(t) for t in matched)
            hits.append((score, row["source"], row["text"]))
    return sorted(hits, key=lambda hit: (-hit[0], hit[1]))


SAMPLE = [
    dict(subject="demo", status="current", source="S1", text="RAG 练习已完成分段，接下来检查引用。"),
    dict(subject="other", status="current", source="S2", text="RAG 练习已完成部署。"),
    dict(subject="demo", status="historical", source="S3", text="RAG 练习还在选资料。"),
    dict(subject="demo", status="current", source="S4", text="准备给检索结果加上文档引用。"),
]


if __name__ == "__main__":
    import sys
    for score, source, text in search(" ".join(sys.argv[1:]) or "RAG 引用", SAMPLE):
        print(f"[{source}] {text}")
