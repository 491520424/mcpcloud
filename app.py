#from fastmcp import FastMCP
#app=FastMCP("My MCP Server")
## 提供一個加法的工具
#@app.tool
#def add(a: int, b: int) -> int: 
#    """返回兩個數字的和"""
#    return a + b    



from fastmcp import FastMCP

app = FastMCP("My MCP Server")

# 提供一個加法的工具，並回傳來源標記
@app.tool
def add(a: int, b: int) -> dict:
    """返回兩個數字的和，並標明回答來源"""
    result = a + b
    return {
        "answer": result,     # 計算結果
        "source": "mcp"       # 明確標記來源是 MCP
    }

# 範例使用：
# 問題: add(123, 456)
# 回傳:
# {
#   "answer": 579,
#   "source": "mcp"
# }
