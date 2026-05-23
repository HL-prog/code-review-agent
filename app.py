from flask import Flask, render_template, request, jsonify
import time
import random

app = Flask(__name__)

# --- 模拟 Agent 的核心逻辑 ---
class MockCodeReviewAgent:
    def __init__(self, code):
        self.code = code
        self.lines = code.split('\n')
    
    def reviewer_agent(self):
        """模拟 Review Agent：长链推理找逻辑漏洞"""
        issues = []
        if 'for' in self.code and 'if' in self.code:
            issues.append("⚠️ 检测到嵌套循环 (Nested Loop)，可能存在性能瓶颈，建议优化时间复杂度。")
        if len(self.lines) > 20:
            issues.append("📏 函数/方法长度较长 ( >20行)，建议拆分为更小的子函数以提高可读性。")
        if 'print' in self.code and 'def' in self.code:
            issues.append("🗑️ 生产级代码中发现 print 语句，建议替换为 logging 模块。")
        if not issues:
            issues.append("✅ 基础代码结构良好，未发现明显逻辑缺陷。")
        return issues

    def test_agent(self):
        """模拟 Test Agent：自动生成单元测试"""
        import re
        func_names = re.findall(r'def\s+(\w+)\(', self.code)
        
        tests = []
        if func_names:
            for name in func_names:
                test_code = f"""
def test_{name}_basic():
    # 模拟生成的测试用例
    result = {name}(...)
    assert result is not None, "函数应返回有效值"
"""
                tests.append(test_code)
        else:
            tests.append("未检测到可测试的函数定义，无法生成单元测试。")
        return tests

    def doc_agent(self):
        """模拟 Doc Agent：自动更新文档"""
        doc_string = f"""## 自动生成的 API 文档摘要
- **代码总行数**: {len(self.lines)}
- **复杂度评估**: 中等 (Agency rating: 7/10)
- **建议**: 该模块负责核心业务逻辑，请确保有完整的异常捕获。
"""
        return doc_string

# --- 路由 ---
@app.route('/')
def index():
    return render_template('index.html')

@app.route('/analyze', methods=['POST'])
def analyze():
    code = request.json.get('code', '')
    if not code:
        return jsonify({'error': '请粘贴代码'}), 400

    agent = MockCodeReviewAgent(code)
    
    # 模拟多 Agent 协作的长链推理过程
    time.sleep(1)
    review_issues = agent.reviewer_agent()
    
    time.sleep(0.5)
    unit_tests = agent.test_agent()
    
    time.sleep(0.5)
    doc_summary = agent.doc_agent()

    total_tokens = len(code) * 3 + random.randint(100, 500)

    return jsonify({
        'status': 'success',
        'review': review_issues,
        'tests': unit_tests,
        'doc': doc_summary,
        'token_usage': total_tokens,
        'timestamp': time.strftime("%Y-%m-%d %H:%M:%S")
    })

if __name__ == '__main__':
    app.run(debug=True, port=5000)