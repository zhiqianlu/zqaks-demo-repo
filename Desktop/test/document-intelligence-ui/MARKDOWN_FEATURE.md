# Markdown 下载功能说明

## ✨ 新功能

现在你可以将 Azure Document Intelligence 提取的内容下载为 **Markdown 格式**文件！

## 🎯 功能亮点

### 1. **完整内容转换**
将提取的所有内容转换为结构化的 Markdown 格式：
- 📝 文本内容
- 📊 表格（Markdown 表格格式）
- 📑 页面详情
- ✍️ 样式信息

### 2. **一键下载**
点击"📥 下载 Markdown"按钮即可保存文件到本地

### 3. **标准格式**
生成的 Markdown 文件符合标准规范，可以在以下环境中使用：
- GitHub/GitLab
- VS Code
- Typora
- Obsidian
- Notion
- 任何 Markdown 编辑器

## 📝 Markdown 文件结构

生成的 Markdown 文件包含以下部分：

```markdown
# 文档内容提取结果
**提取时间**: 2025-11-05 14:00:00
---

## 📝 文本内容
[完整的文档文本]
---

## 📊 表格
### 表格 1 (3 行 × 4 列)
| 列1 | 列2 | 列3 | 列4 |
| --- | --- | --- | --- |
| 数据 | 数据 | 数据 | 数据 |
---

## 📑 页面详情
### 页面 1
- **尺寸**: 8.5 × 11
- **文本行数**: 50

**文本内容**:
> 第一行文本
> 第二行文本
---

## ✍️ 样式信息
- ✅ 文档包含手写内容
---

*此文档由 Azure Document Intelligence 自动提取生成*
```

## 🚀 使用步骤

1. **上传或分析文档**
   - 上传本地文件，或
   - 输入文档 URL

2. **查看提取结果**
   - 等待分析完成
   - 在页面上查看提取的内容

3. **下载 Markdown**
   - 点击页面顶部的"📥 下载 Markdown"按钮
   - 文件自动保存到下载文件夹
   - 文件名格式：`document_[时间戳].md`

## 💡 使用场景

### 场景 1: 文档归档
将 PDF、Word 等文档转换为 Markdown 格式，便于版本控制和长期保存。

### 场景 2: 内容迁移
从旧系统的文档中提取内容，转换为 Markdown 后导入到新系统（如 Wiki、CMS）。

### 场景 3: 数据提取
从扫描的文档或图片中提取表格数据，保存为结构化的 Markdown 表格。

### 场景 4: 笔记整理
将手写笔记、PDF 讲义等转换为 Markdown，便于编辑和搜索。

### 场景 5: 报告生成
从多个文档中提取内容，整理成统一格式的 Markdown 报告。

## 🔧 技术实现

### 后端 (Python/Flask)
```python
def convert_to_markdown(data):
    """将提取的数据转换为 Markdown 格式"""
    # 处理文本、表格、页面等内容
    # 生成符合 Markdown 规范的字符串
    return markdown_content

@app.route('/download-markdown', methods=['POST'])
def download_markdown():
    """下载 Markdown 格式文件"""
    # 接收提取的数据
    # 调用 convert_to_markdown 转换
    # 返回文件供下载
```

### 前端 (JavaScript)
```javascript
async function downloadMarkdown() {
    // 发送 POST 请求到 /download-markdown
    // 接收 Markdown 文件
    // 触发浏览器下载
}
```

## 📊 表格转换示例

**原始表格数据**：
```json
{
  "cells": [
    {"row": 0, "col": 0, "content": "姓名"},
    {"row": 0, "col": 1, "content": "年龄"},
    {"row": 1, "col": 0, "content": "张三"},
    {"row": 1, "col": 1, "content": "25"}
  ]
}
```

**转换为 Markdown**：
```markdown
| 姓名 | 年龄 |
| --- | --- |
| 张三 | 25 |
```

## 🎨 界面改进

- ✅ 新增"下载 Markdown"按钮（绿色）
- ✅ 按钮位于页面顶部，方便访问
- ✅ 下载时显示确认提示
- ✅ 支持自定义文件名

## 🔄 后续优化方向

1. **支持更多格式**
   - JSON 格式导出
   - CSV 格式导出（仅表格）
   - HTML 格式导出

2. **自定义选项**
   - 选择要包含的内容（文本、表格、页面等）
   - 自定义文件名
   - 选择 Markdown 风格（GitHub、CommonMark 等）

3. **批量处理**
   - 同时处理多个文档
   - 合并为单个 Markdown 文件

4. **云端保存**
   - 保存到 OneDrive
   - 保存到 Google Drive
   - 保存到 Azure Storage

## 📚 相关资源

- [Markdown 语法指南](https://www.markdownguide.org/)
- [GitHub Flavored Markdown](https://github.github.com/gfm/)
- [Azure Document Intelligence 文档](https://learn.microsoft.com/azure/ai-services/document-intelligence/)

## ❓ 常见问题

### Q: Markdown 文件可以在哪里打开？
A: 任何文本编辑器、Markdown 编辑器、GitHub/GitLab、VS Code 等。

### Q: 表格格式是否标准？
A: 是的，使用标准的 Markdown 表格语法，兼容所有主流平台。

### Q: 文件名可以自定义吗？
A: 当前使用时间戳生成文件名，后续版本将支持自定义。

### Q: 是否支持中文内容？
A: 完全支持，使用 UTF-8 编码保存。

### Q: 生成的 Markdown 包含原始格式吗？
A: 包含文本内容和表格结构，但不包含字体、颜色等格式信息。

## 🎉 总结

现在你可以：
1. ✅ 上传任何支持的文档格式
2. ✅ 自动提取文本、表格、页面内容
3. ✅ 一键下载为 Markdown 格式
4. ✅ 在任何 Markdown 编辑器中使用

快来试试吧！访问 http://localhost:5000 开始使用。
