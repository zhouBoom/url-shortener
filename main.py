import uvicorn
from fastapi import FastAPI, Request, Form, HTTPException, Depends
from fastapi.responses import RedirectResponse, HTMLResponse
from fastapi.templating import Jinja2Templates
from tortoise.contrib.fastapi import register_tortoise

# 跨文件调用
from config import DATABASE_URL
from models import Links, LinkStats
from utils import create_short_link, generate_qr_img
from schemas import LinkCreate

app = FastAPI(title="URL Shortener L3")
templates = Jinja2Templates(directory="templates")

# ===========================
# 路由定义
# ===========================

@app.get("/", response_class=HTMLResponse)
async def index(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@app.post("/")
async def create_link(request: Request, url: str = Form(...), custom_alias: str = Form(None)):
    """
    创建短链接接口 (Form表单提交)
    支持 custom_alias 参数，允许用户自定义短码
    """
    try:
        host = request.url.hostname or "localhost"
        if request.url.port:
            host += f":{request.url.port}"
        
        # 调用 utils 中的逻辑
        result = await create_short_link(url, f"http://{host}", custom_alias)
        
        return templates.TemplateResponse("results.html", {
            "request": request,
            "result": result["short_link"],
            "type": "Success"
        })
    except Exception as e:
        return templates.TemplateResponse("results.html", {
            "request": request,
            "result": str(e),
            "type": "Error"
        })

@app.get("/{slug}")
async def redirect_to_url(slug: str, request: Request):
    """短链接重定向"""
    link = await Links.get_or_none(slug=slug)
    if not link:
        raise HTTPException(status_code=404, detail="Link not found")
    
    # 简单的异步统计
    link.views += 1
    await link.save()
    
    # 记录统计日志 (不阻塞主流程)
    await LinkStats.create(
        slug=link,
        user_agent=request.headers.get("user-agent"),
        ip_address=request.client.host
    )
    
    return RedirectResponse(link.url)

@app.get("/{slug}/qr")
async def get_qr_code(slug: str, request: Request):
    """获取二维码"""
    host = request.url.hostname or "localhost"
    if request.url.port:
         host += f":{request.url.port}"
    
    if not await Links.exists(slug=slug):
        raise HTTPException(status_code=404)
        
    return await generate_qr_img(slug, f"http://{host}")

# ===========================
# 数据库注册
# ===========================
register_tortoise(
    app=app,
    db_url=DATABASE_URL,
    modules={"models": ["models"]}, # 指向 models.py
    generate_schemas=True,
    add_exception_handlers=True,
)

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=9000)