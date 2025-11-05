# Azure Document Intelligence 配置指南

## 问题诊断

当前错误：`401 Access denied` 表示认证失败。

## 解决步骤

### 1. 登录 Azure Portal

访问：https://portal.azure.com

### 2. 找到你的 Document Intelligence 资源

- 在搜索框中输入 "Document Intelligence" 或 "AI Document Intelligence"
- 点击你的资源名称（例如：`ai-doc-intelli`）

### 3. 获取正确的 Endpoint 和 Key

在资源页面：

1. 点击左侧菜单的 **"Keys and Endpoint"**（密钥和终结点）
2. 你会看到：
   - **KEY 1** 和 **KEY 2**（两个都可以使用）
   - **Endpoint**（终结点）

### 4. 重要提示

**Endpoint 格式应该是以下其中一种：**

```
https://<your-resource-name>.cognitiveservices.azure.com/
```

或

```
https://<region>.api.cognitive.microsoft.com/
```

**示例：**
- ✅ `https://ai-doc-intelli.cognitiveservices.azure.com/`
- ✅ `https://eastus.api.cognitive.microsoft.com/`
- ❌ `https://ai-doc-intelli.cognitiveservices.azure.com` (缺少结尾的 `/`)

### 5. 更新 .env 文件

将获取的值填入 `.env` 文件：

```env
AZURE_DOCUMENT_INTELLIGENCE_ENDPOINT=<从 Azure Portal 复制的 Endpoint>
AZURE_DOCUMENT_INTELLIGENCE_KEY=<从 Azure Portal 复制的 KEY 1 或 KEY 2>
```

### 6. 确保配置匹配

**重要：Endpoint 和 Key 必须来自同一个资源！**

- 如果从资源 A 复制 Endpoint，就必须从资源 A 复制 Key
- 不能混用不同资源的 Endpoint 和 Key

### 7. 验证资源状态

在 Azure Portal 中确认：

1. 资源状态为 **"Succeeded"**（成功）
2. 订阅状态为 **"Active"**（活动）
3. 没有任何错误或警告

### 8. 检查资源类型

确保创建的是 **"Document Intelligence"** 或 **"AI Document Intelligence"** 资源，而不是：
- ❌ Form Recognizer（旧名称，可能需要迁移）
- ❌ Computer Vision
- ❌ Custom Vision

### 9. 重新测试

更新 `.env` 文件后，运行测试脚本：

```bash
python test_connection.py
```

## 常见问题

### Q: 我有多个 Document Intelligence 资源，如何确定使用哪一个？

A: 
1. 在 Azure Portal 中查看每个资源的名称
2. 对比 `.env` 中的 Endpoint，看资源名称是否匹配
3. 使用匹配资源的 Key

### Q: Key 有多长？

A: Document Intelligence 的 Key 通常是 32 个字符的字母数字组合

### Q: 我可以重新生成 Key 吗？

A: 可以，在 "Keys and Endpoint" 页面点击 "Regenerate Key 1" 或 "Regenerate Key 2"
   - ⚠️ 重新生成后，旧的 Key 会立即失效

### Q: 免费层有什么限制？

A: 
- 免费层 (F0): 每月 500 页
- 标准层 (S0): 按使用量计费

## 下一步

配置正确后：

1. 运行 `python test_connection.py` 确保连接成功
2. 启动应用 `python app.py`
3. 访问 `http://localhost:5000` 开始使用

## 需要帮助？

如果问题仍未解决，请提供：
1. 资源名称
2. 资源区域（例如：East US, West Europe）
3. 完整的错误消息
