# Web-Dev-Dictionary
新手的第一个全栈网站 - 搜索引擎。主要用于练习前端、后端与模型的接口连接。目前实现了 exact search 和 fuzzy search .

**运行准备**：项目依赖已整理在 `requirements.txt` 中，你可以运行以下命令一键配置环境：
```bash
pip install -r requirements.txt
```

## 01 项目简述
这是一个主要面向初学者的 Web 关键词查询助手。  
当用户输入术语或自然语言并提交（支持点击按钮和`Enter`键），前端请求`FastAPI`后端；后端会先做关键词精确搜索，当匹配失败时传到模糊搜索兜底，最后返回对应关键字的资料卡或查询失败。  
目前是只有 5 个数据的`MVP`，还没有实用性。

## 02 技术栈简述
- 前端：`HTML`、`CSS`、`JavaScript`
- 后端：`FastAPI`、`Uvicorn`
- 文本检索：`scikit-learn`、字符 `TF-IDF`、余弦相似度
- 数据格式：`JSON `

> [!WARNING]
> 为了方便开发和调试，`CORS`当前允许所有来源，请不要轻易连接公网。代码详情：[app.py（第 8 行）](app.py#L8)
  
> [!IMPORTANT]
> 当调用`uvicorn`以测试后端时，请参考下列命令行，既必须使用`8765`端口。代码详情：[index.html（第 53 行）](index.html#L53)
  ```pwsh
  python -m uvicorn app:app --reload --port 8765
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

## 04 后续工作
将会重新整理项目结构，优化前端`ui`，引入`MySQL`、`Embedding`语义搜索、以及更多的词条（目前打算参考`MDN`的数据库）  
目前还是散装文件，最终交付成品会打包好，下载解压后即可使用，以后再说
