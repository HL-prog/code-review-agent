import streamlit as st
import time
import random
import re

# --- 模拟 Agent 的核心逻辑 ---
class MockCodeReviewAgent:
    def __init__(self, code):
        self.code = code
        self.lines = code.split('\n')
    
    def reviewer_agent(self):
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
        doc_string = f"""## 自动生成的 API 文档摘要
- **代码总行数**: {len(self.lines)}
- **复杂度评估**: 中等 (Agency rating: 7/10)
- **建议**: 该模块负责核心业务逻辑，请确保有完整的异常捕获。
"""
        return doc_string

# --- Streamlit 界面 ---
st.set_page_config(page_title="AI 代码审查 Agent", layout="wide")

st.title("🤖 AI 代码审查 Agent")
st.markdown("多 Agent 协作 · 长链推理")

col1, col2 = st.columns(2)

with col1:
    st.subheader("📝 粘贴你的代码")
    code_input = st.text_area("代码", height=400, value="""def process_user_data(user_list):
    # 这是一个示例代码，用于演示 Agent 的审查能力
    total = 0
    for user in user_list:
        if user['age'] > 18:
            total += user['score']
            print(f"User {user['id']} processed.")
    return total / len(user_list)
""")
    
    if st.button("🚀 开始审查", type="primary"):
        if not code_input.strip():
            st.error("请粘贴代码！")
        else:
            with st.spinner("🔄 多 Agent 协作中..."):
                agent = MockCodeReviewAgent(code_input)
                
                # 模拟推理
                time.sleep(0.5)
                review_issues = agent.reviewer_agent()
                time.sleep(0.3)
                unit_tests = agent.test_agent()
                time.sleep(0.3)
                doc_summary = agent.doc_agent()
                total_tokens = len(code_input) * 3 + random.randint(100, 500)
                
                # 显示结果
                with col2:
                    st.subheader("📊 审查结果")
                    
                    with st.expander("🔍 Reviewer Agent (代码审查)", expanded=True):
                        for issue in review_issues:
                            st.write(issue)
                    
                    with st.expander("🧪 Test Agent (生成单元测试)", expanded=True):
                        st.code(unit_tests[0] if unit_tests else "无法生成测试", language="python")
                    
                    with st.expander("📚 Doc Agent (文档摘要)", expanded=True):
                        st.markdown(doc_summary)
                    
                    st.success(f"✅ Token 消耗: {total_tokens} | 完成时间: {time.strftime('%Y-%m-%d %H:%M:%S')}")