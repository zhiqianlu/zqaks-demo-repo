# Azure Document Intelligence Web UI

一个基于 Flask 的 Web 应用，使用 Azure Document Intelligence API 提取 PDF、Word、Excel 等文档的内容。

## 功能特性

- 📁 **文件上传分析**：支持本地文件上传和分析
- 🔗 **URL 链接分析**：支持通过 URL 分析在线文档
- 📝 **文本提取**：提取文档中的所有文本内容
- 📊 **表格识别**：识别并提取表格数据
- 📑 **页面分析**：逐页分析文档结构
- 📥 **Markdown 下载**：将提取的内容转换为 Markdown 格式并下载
- 📋 **一键复制**：快速复制提取的文本内容
- 🎨 **美观界面**：现代化、响应式的用户界面

## 支持的文件格式

- **PDF**: .pdf
- **Word**: .docx, .doc
- **Excel**: .xlsx, .xls
- **PowerPoint**: .pptx, .ppt
- **图片**: .png, .jpg, .jpeg, .tiff, .bmp

## 安装步骤

### 1. 克隆或下载项目

```bash
cd document-intelligence-ui
```

### 2. 安装依赖

```bash
pip install -r requirements.txt
```

### 3. 配置 Azure Document Intelligence

1. 在 [Azure Portal](https://portal.azure.com/) 中创建 Document Intelligence 资源
2. 获取 Endpoint 和 Key
3. 编辑 `.env` 文件，填入你的配置：

```env
AZURE_DOCUMENT_INTELLIGENCE_ENDPOINT=https://your-resource.cognitiveservices.azure.com/
AZURE_DOCUMENT_INTELLIGENCE_KEY=your-key-here
```

### 4. 运行应用

```bash
python app.py
```

应用将在 `http://localhost:5000` 启动。

## 使用方法

### 方式一：上传文件

1. 打开浏览器访问 `http://localhost:5000`
2. 点击"上传文件"标签
3. 选择或拖拽文件到上传区域
4. 等待分析完成，查看提取的内容
5. 点击"下载 Markdown"按钮保存结果

### 方式二：URL 分析

1. 点击"URL 链接"标签
2. 输入文档的公开 URL
3. 点击"分析"按钮
4. 等待分析完成，查看提取的内容
5. 点击"下载 Markdown"按钮保存结果

### Markdown 下载功能

提取完成后，系统会自动生成包含以下内容的 Markdown 文件：

- 📝 **文本内容**：完整的文档文本
- 📊 **表格数据**：Markdown 表格格式
- 📑 **页面详情**：按页面组织的内容
- ✍️ **样式信息**：是否包含手写内容等

生成的 Markdown 文件可以：
- 在任何 Markdown 编辑器中打开
- 直接在 GitHub/GitLab 中查看
- 转换为 HTML、PDF 等其他格式
- 作为文档存档

## 项目结构

```
document-intelligence-ui/
├── app.py                 # Flask 应用主文件
├── templates/
│   └── index.html        # 前端页面
├── static/               # 静态资源（CSS、JS）
├── uploads/              # 临时上传文件夹
├── .env                  # 环境变量配置
├── requirements.txt      # Python 依赖
└── README.md            # 项目说明
```

## API 端点

- `GET /` - 主页
- `POST /upload` - 上传并分析文件
- `POST /analyze-url` - 分析 URL 中的文档
- `POST /download-markdown` - 下载 Markdown 格式文件

## 示例响应

```json
{
  "success": true,
  "data": {
    "text": "提取的完整文本内容...",
    "pages": [
      {
        "page_number": 1,
        "width": 8.5,
        "height": 11,
        "lines": [
          {
            "content": "文本行内容"
          }
        ]
      }
    ],
    "tables": [
      {
        "table_number": 1,
        "row_count": 3,
        "column_count": 4,
        "cells": [
          {
            "row_index": 0,
            "column_index": 0,
            "content": "单元格内容"
          }
        ]
      }
    ]
  }
}
```

## 技术栈

- **后端**: Python, Flask
- **前端**: HTML5, CSS3, JavaScript
- **Azure**: Document Intelligence API
- **依赖管理**: pip

## 注意事项

- 文件大小限制为 16MB
- 需要有效的 Azure Document Intelligence 订阅
- 上传的文件会在分析后自动删除
- 建议使用 HTTPS 部署到生产环境

## 故障排除

### 问题：无法连接到 Azure 服务

- 检查 `.env` 文件中的 Endpoint 和 Key 是否正确
- 确认网络连接正常
- 验证 Azure 订阅是否激活

### 问题：文件上传失败

- 检查文件格式是否支持
- 确认文件大小不超过 16MB
- 检查 `uploads` 文件夹权限

### 问题：分析结果为空

- 确认文档中确实包含文本内容
- 尝试使用不同的文档格式
- 检查文档是否损坏

## 许可证

MIT License

## 相关链接

- [Azure Document Intelligence 文档](https://learn.microsoft.com/azure/ai-services/document-intelligence/)
- [Python SDK 文档](https://learn.microsoft.com/python/api/overview/azure/ai-documentintelligence-readme)
- [Azure Portal](https://portal.azure.com/)

## 贡献

欢迎提交 Issue 和 Pull Request！

## 联系方式

如有问题或建议，请联系项目维护者。
