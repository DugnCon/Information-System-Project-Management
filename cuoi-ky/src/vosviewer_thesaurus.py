"""Tạo tệp thesaurus cho bản đồ thuật ngữ VOSviewer: gộp từ đồng nghĩa, bỏ từ chung chung về phương pháp,
và đổi nhãn thuật ngữ sang tiếng Việt (yêu cầu hình trong báo cáo dùng tiếng Việt)."""
from pathlib import Path

RA = Path(__file__).resolve().parents[1] / "ket-qua" / "vosviewer"
VIET = {
    "acceptance": "chấp nhận", "accountability": "trách nhiệm giải trình", "barrier": "rào cản",
    "change": "thay đổi", "citizen": "người dân", "collaboration": "hợp tác",
    "communication technology": "công nghệ truyền thông", "complexity": "độ phức tạp", "cost": "chi phí",
    "digital transformation": "chuyển đổi số", "digitalization": "chuyển đổi số",
    "e government": "chính phủ điện tử", "egovernment": "chính phủ điện tử",
    "electronic government": "chính phủ điện tử", "digital government": "chính phủ điện tử",
    "e government adoption": "chấp nhận chính phủ điện tử", "e government service": "dịch vụ chính phủ điện tử",
    "employee": "nhân viên", "failure": "thất bại", "goal": "mục tiêu",
    "information system": "hệ thống thông tin", "information technology": "công nghệ thông tin",
    "infrastructure": "hạ tầng", "integration": "tích hợp", "leadership": "lãnh đạo",
    "local government": "chính quyền địa phương", "management": "quản lý", "methodology": "phương pháp luận",
    "opportunity": "cơ hội", "outcome": "kết quả", "perception": "nhận thức", "policymaker": "nhà hoạch định",
    "problem": "vấn đề", "project": "dự án", "project manager": "quản lý dự án (người)",
    "public administration": "hành chính công", "public service": "dịch vụ công", "risk": "rủi ro",
    "smart city": "thành phố thông minh", "stakeholder": "bên liên quan", "success": "thành công",
    "sustainability": "bền vững", "time": "thời gian", "transparency": "minh bạch", "trust": "niềm tin",
    "use": "sử dụng", "user": "người dùng", "society": "xã hội", "influence": "ảnh hưởng",
    "relationship": "quan hệ", "organization": "tổ chức", "evaluation": "đánh giá", "policy": "chính sách", "efficiency": "hiệu quả", "innovation": "đổi mới", "development": "phát triển", "implementation": "triển khai", "service": "dịch vụ", "public sector": "khu vực công", "technology": "công nghệ", "process": "quy trình", "performance": "hiệu suất", "adoption": "chấp nhận", "decision": "quyết định", "agile": "agile", "communication": "truyền thông", "governance": "quản trị", "practitioner": "người thực hành", "interaction": "tương tác", "ict": "CNTT", "country": "quốc gia", "individual": "cá nhân", "work": "công việc",
}
BO = ["year", "order", "variable", "person", "number", "part", "author", "chapter", "researcher", "scholar",
      "field", "theme", "type", "design methodology approach", "practical implication", "originality value",
      "literature review", "paper", "article", "study", "purpose", "finding", "result", "case", "case study",
      "control", "business", "industry", "nation", "indonesia", "covid", "data analysis", "experience", "knowledge",
      "conceptual framework", "access", "city", "manager", "attention", "china", "concept", "concern",
      "future research", "research question", "respondent", "semi", "survey", "area", "question", "relation", "world", "context", "role", "aspect", "level", "effect", "need", "way", "insight", "evidence", "issue", "lack", "example", "interview", "importance", "contribution", "factor", "framework", "model", "approach", "analysis", "method", "literature", "review", "term", "governments", "government"]

with open(RA / "thesaurus.txt", "w", encoding="utf-8") as f:
    f.write("label\treplace by\n")
    for a, b in VIET.items():
        f.write(f"{a}\t{b}\n")
    for a in BO:
        f.write(f"{a}\t\n")
print("ok")
