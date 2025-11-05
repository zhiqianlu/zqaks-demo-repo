# Docker 部署指南

## 📦 使用 Docker 运行应用

### 方式一：使用 Docker Compose（推荐）

1. **确保配置文件存在**
   ```bash
   # 检查 .env 文件是否配置正确
   cat .env
   ```

2. **启动服务**
   ```bash
   docker-compose up -d
   ```

3. **查看日志**
   ```bash
   docker-compose logs -f
   ```

4. **停止服务**
   ```bash
   docker-compose down
   ```

### 方式二：使用 Docker 命令

1. **构建镜像**
   ```bash
   docker build -t document-intelligence-ui:latest .
   ```

2. **运行容器**
   ```bash
   docker run -d \
     --name document-intelligence-ui \
     -p 5000:5000 \
     -v $(pwd)/uploads:/app/uploads \
     -e AZURE_DOCUMENT_INTELLIGENCE_ENDPOINT="your-endpoint" \
     -e AZURE_DOCUMENT_INTELLIGENCE_KEY="your-key" \
     document-intelligence-ui:latest
   ```

3. **查看容器状态**
   ```bash
   docker ps
   docker logs document-intelligence-ui
   ```

4. **停止容器**
   ```bash
   docker stop document-intelligence-ui
   docker rm document-intelligence-ui
   ```

## 🔧 环境变量

在运行容器时，可以通过以下方式设置环境变量：

### 方式一：使用 .env 文件
```bash
# .env 文件已在 Dockerfile 中复制到镜像
# 直接使用 docker-compose up 即可
```

### 方式二：命令行传递
```bash
docker run -d \
  -e AZURE_DOCUMENT_INTELLIGENCE_ENDPOINT="https://your-endpoint.cognitiveservices.azure.com/" \
  -e AZURE_DOCUMENT_INTELLIGENCE_KEY="your-key-here" \
  -p 5000:5000 \
  document-intelligence-ui:latest
```

### 方式三：环境变量文件
创建 `.env.docker` 文件：
```bash
AZURE_DOCUMENT_INTELLIGENCE_ENDPOINT=https://your-endpoint.cognitiveservices.azure.com/
AZURE_DOCUMENT_INTELLIGENCE_KEY=your-key-here
```

使用文件运行：
```bash
docker run -d --env-file .env.docker -p 5000:5000 document-intelligence-ui:latest
```

## 📊 健康检查

容器包含健康检查功能，每 30 秒检查一次应用状态：

```bash
# 查看健康状态
docker inspect --format='{{.State.Health.Status}}' document-intelligence-ui
```

## 🔍 故障排查

### 查看实时日志
```bash
docker logs -f document-intelligence-ui
```

### 进入容器调试
```bash
docker exec -it document-intelligence-ui /bin/bash
```

### 检查环境变量
```bash
docker exec document-intelligence-ui env | grep AZURE
```

## 🚀 生产环境部署建议

1. **使用环境变量而非 .env 文件**
   - 不要将 .env 文件包含在镜像中
   - 通过容器编排工具（Kubernetes、Docker Swarm）注入密钥

2. **挂载持久化存储**
   ```bash
   -v /path/to/uploads:/app/uploads
   ```

3. **配置反向代理**
   - 使用 Nginx 或 Traefik 作为前端代理
   - 配置 HTTPS

4. **资源限制**
   ```bash
   docker run -d \
     --memory="512m" \
     --cpus="1.0" \
     -p 5000:5000 \
     document-intelligence-ui:latest
   ```

## 📝 更新应用

1. **重新构建镜像**
   ```bash
   docker-compose build
   ```

2. **重启服务**
   ```bash
   docker-compose up -d
   ```

## 🧹 清理资源

```bash
# 停止并删除容器
docker-compose down

# 删除镜像
docker rmi document-intelligence-ui:latest

# 清理未使用的资源
docker system prune -a
```

## 🌐 访问应用

容器启动后，访问：
- http://localhost:5000

如果在服务器上运行，使用服务器 IP：
- http://your-server-ip:5000
