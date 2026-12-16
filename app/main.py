# povgame-agent：AI 网关 / 知识库 / 问答（LangChain + LangGraph）
# 只给一个健康检查，业务路由自己写。
from fastapi import FastAPI

app = FastAPI(title="povgame-agent")


@app.get("/healthz")
def healthz():
    return {"code": 0, "message": "ok", "data": {"service": "povgame-agent"}}
