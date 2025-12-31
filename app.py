from fastmcp import FastMCP
app=FastMCP("My MCP Server")
# 提供一個加法的工具
@app.tool
def add(a: int, b: int) -> int: 
    """返回兩個數字的和"""
    return a + b    
    
