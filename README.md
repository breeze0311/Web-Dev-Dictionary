# Web-Dev-Dictionary

## 01 项目简述
- 这是一个主要面向初学者的 Web 关键词查询助手。当用户输入问题并提交，系统会自动返回在数据库中查询到的结果。  
- 目前是只维护了 5 个数据的`MVP`，还没有实用性。请等待后续更新

**运行准备**：项目依赖已整理在 `requirements.txt` 中，你可以运行以下命令一键配置环境：
```bash
pip install -r requirements.txt
```

## 02 技术栈
- 前端：`HTML`、`CSS`、`JavaScript`
- 后端：`FastAPI`、`Uvicorn`
- 文本检索：`scikit-learn`、字符 `TF-IDF`、余弦相似度
- 数据格式：`JSON `

> [!WARNING]
> 为了方便开发和调试，`CORS`当前允许所有来源，请不要轻易连接公网。代码详情：[app.py（第 8 行）](app.py#L8)
  
> [!IMPORTANT]
> 当调用`uvicorn`以测试后端时，请参考下列命令行，既必须使用`8765`端口。代码详情：[index.html（第 53 行）](index.html#L53)
  ```pwsh
  python -m uvicorn app:app --reload --host 127.0.0.1 --port 8765
  ```

## 03 工作流程
```text
用户输入
→ JavaScript 读取并处理输入
→ fetch 请求 FastAPI
→ 精确匹配
→ TF-IDF 模糊检索
→ FastAPI 返回 JSON
→ 前端更新结果卡
```
<img width="687" height="631" alt="界面概览" src="https://github.com/user-attachments/assets/99b63c9a-1169-4b1c-bec7-7422200ab3e2" />

## 04 后续工作
将会重新整理项目结构，优化前端`ui`，引入`MySQL`、`Embedding`语义搜索、以及更多的词条（目前打算参考`MDN`的数据库）  
目前还是散装文件，最终交付成品会打包好
