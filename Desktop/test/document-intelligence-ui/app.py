"""
Azure Document Intelligence Web UI
支持 PDF、Word、Excel 等文档的内容提取
"""

import os
from flask import Flask, render_template, request, jsonify, send_file
from werkzeug.utils import secure_filename
from azure.core.credentials import AzureKeyCredential
from azure.ai.documentintelligence import DocumentIntelligenceClient
from azure.ai.documentintelligence.models import AnalyzeDocumentRequest
from dotenv import load_dotenv
from io import BytesIO

# 加载 .env 文件（但不覆盖已存在的环境变量）
# 这样容器环境变量优先级更高
load_dotenv(override=False)

app = Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 限制文件大小为 16MB
app.config['UPLOAD_FOLDER'] = 'uploads'

# Azure Document Intelligence 配置
ENDPOINT = os.getenv('AZURE_DOCUMENT_INTELLIGENCE_ENDPOINT')
KEY = os.getenv('AZURE_DOCUMENT_INTELLIGENCE_KEY')

# 允许的文件类型
ALLOWED_EXTENSIONS = {'pdf', 'docx', 'doc', 'xlsx', 'xls', 'pptx', 'ppt', 'png', 'jpg', 'jpeg', 'tiff', 'bmp'}


def allowed_file(filename):
    """检查文件类型是否允许"""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS


def convert_to_markdown(data):
    """将提取的数据转换为 Markdown 格式"""
    markdown = []
    
    # 添加标题
    markdown.append("# 文档内容提取结果\n")
    markdown.append(f"**提取时间**: {__import__('datetime').datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
    markdown.append("---\n")
    
    # 添加文本内容
    if data.get('text'):
        markdown.append("## 📝 文本内容\n")
        markdown.append(data['text'])
        markdown.append("\n---\n")
    
    # 添加表格
    if data.get('tables') and len(data['tables']) > 0:
        markdown.append("## 📊 表格\n")
        
        for table in data['tables']:
            markdown.append(f"\n### 表格 {table['table_number']} ({table['row_count']} 行 × {table['column_count']} 列)\n")
            
            # 创建表格矩阵
            matrix = [['' for _ in range(table['column_count'])] for _ in range(table['row_count'])]
            
            for cell in table['cells']:
                matrix[cell['row_index']][cell['column_index']] = cell['content']
            
            # 生成 Markdown 表格
            if matrix:
                # 表头
                markdown.append('| ' + ' | '.join(matrix[0]) + ' |\n')
                markdown.append('| ' + ' | '.join(['---' for _ in range(table['column_count'])]) + ' |\n')
                
                # 表格内容
                for row in matrix[1:]:
                    markdown.append('| ' + ' | '.join(row) + ' |\n')
            
            markdown.append("\n")
        
        markdown.append("---\n")
    
    # 添加页面详情
    if data.get('pages') and len(data['pages']) > 0:
        markdown.append("## 📑 页面详情\n")
        
        for page in data['pages']:
            markdown.append(f"\n### 页面 {page['page_number']}\n")
            markdown.append(f"- **尺寸**: {page.get('width', 'N/A')} × {page.get('height', 'N/A')}\n")
            markdown.append(f"- **文本行数**: {len(page.get('lines', []))}\n")
            
            if page.get('lines') and len(page['lines']) > 0:
                markdown.append("\n**文本内容**:\n\n")
                for line in page['lines']:
                    markdown.append(f"> {line['content']}\n\n")
        
        markdown.append("---\n")
    
    # 添加样式信息
    if data.get('styles') and len(data['styles']) > 0:
        markdown.append("## ✍️ 样式信息\n")
        
        has_handwritten = any(s.get('is_handwritten', False) for s in data['styles'])
        if has_handwritten:
            markdown.append("- ✅ 文档包含手写内容\n")
        else:
            markdown.append("- ❌ 文档不包含手写内容\n")
        
        markdown.append("\n")
    
    # 添加页脚
    markdown.append("---\n")
    markdown.append("*此文档由 Azure Document Intelligence 自动提取生成*\n")
    
    return ''.join(markdown)


def analyze_document(file_path):
    """使用 Azure Document Intelligence 分析文档"""
    try:
        # 验证配置
        if not ENDPOINT or not KEY:
            return {
                'success': False,
                'error': '未配置 Azure Document Intelligence Endpoint 或 Key，请检查 .env 文件'
            }
        
        print(f"使用 Endpoint: {ENDPOINT}")
        print(f"使用 Key: {KEY[:10]}...")
        
        # 创建客户端
        document_intelligence_client = DocumentIntelligenceClient(
            endpoint=ENDPOINT, 
            credential=AzureKeyCredential(KEY)
        )
        
        # 读取文件
        with open(file_path, 'rb') as f:
            file_content = f.read()
        
        # 开始分析 - 修正参数
        poller = document_intelligence_client.begin_analyze_document(
            model_id="prebuilt-layout",
            body=file_content,
            content_type="application/octet-stream"
        )
        
        result = poller.result()
        
        # 提取信息
        extracted_data = {
            'text': '',
            'pages': [],
            'tables': [],
            'styles': []
        }
        
        # 提取样式信息
        if result.styles:
            for style in result.styles:
                extracted_data['styles'].append({
                    'is_handwritten': style.is_handwritten if hasattr(style, 'is_handwritten') else False
                })
        
        # 提取页面和文本
        if result.pages:
            for page_idx, page in enumerate(result.pages):
                page_data = {
                    'page_number': page_idx + 1,
                    'width': page.width,
                    'height': page.height,
                    'lines': [],
                    'selection_marks': []
                }
                
                # 提取文本行
                if page.lines:
                    for line in page.lines:
                        page_data['lines'].append({
                            'content': line.content,
                            'polygon': line.polygon if hasattr(line, 'polygon') else None
                        })
                        extracted_data['text'] += line.content + '\n'
                
                # 提取选择标记
                if page.selection_marks:
                    for mark in page.selection_marks:
                        page_data['selection_marks'].append({
                            'state': mark.state,
                            'confidence': mark.confidence
                        })
                
                extracted_data['pages'].append(page_data)
        
        # 提取表格
        if result.tables:
            for table_idx, table in enumerate(result.tables):
                table_data = {
                    'table_number': table_idx + 1,
                    'row_count': table.row_count,
                    'column_count': table.column_count,
                    'cells': []
                }
                
                if table.cells:
                    for cell in table.cells:
                        table_data['cells'].append({
                            'row_index': cell.row_index,
                            'column_index': cell.column_index,
                            'content': cell.content,
                            'row_span': cell.row_span if hasattr(cell, 'row_span') else 1,
                            'column_span': cell.column_span if hasattr(cell, 'column_span') else 1
                        })
                
                extracted_data['tables'].append(table_data)
        
        return {
            'success': True,
            'data': extracted_data
        }
        
    except Exception as e:
        error_message = str(e)
        print(f"错误详情: {error_message}")
        
        # 提供更详细的错误提示
        if "401" in error_message or "Access denied" in error_message:
            return {
                'success': False,
                'error': f'认证失败 (401)：请检查以下内容：\n1. Key 是否正确且未过期\n2. Endpoint 是否正确 (当前: {ENDPOINT})\n3. 资源是否在正确的区域\n4. 订阅是否处于活动状态\n\n详细错误: {error_message}'
            }
        
        return {
            'success': False,
            'error': str(e)
        }


@app.route('/')
def index():
    """首页"""
    return render_template('index.html')


@app.route('/upload', methods=['POST'])
def upload_file():
    """上传并分析文件"""
    # 检查是否有文件
    if 'file' not in request.files:
        return jsonify({'success': False, 'error': '没有上传文件'}), 400
    
    file = request.files['file']
    
    # 检查文件名
    if file.filename == '':
        return jsonify({'success': False, 'error': '文件名为空'}), 400
    
    # 检查文件类型
    if not allowed_file(file.filename):
        return jsonify({
            'success': False, 
            'error': f'不支持的文件类型。支持的类型: {", ".join(ALLOWED_EXTENSIONS)}'
        }), 400
    
    try:
        # 保存文件
        filename = secure_filename(file.filename)
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)
        
        # 分析文档
        result = analyze_document(filepath)
        
        # 删除上传的文件
        if os.path.exists(filepath):
            os.remove(filepath)
        
        return jsonify(result)
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': f'处理文件时出错: {str(e)}'
        }), 500


@app.route('/analyze-url', methods=['POST'])
def analyze_url():
    """分析URL中的文档"""
    data = request.get_json()
    url = data.get('url', '')
    
    if not url:
        return jsonify({'success': False, 'error': 'URL不能为空'}), 400
    
    try:
        # 创建客户端
        document_intelligence_client = DocumentIntelligenceClient(
            endpoint=ENDPOINT, 
            credential=AzureKeyCredential(KEY)
        )
        
        # 分析URL中的文档 - 修正参数
        poller = document_intelligence_client.begin_analyze_document(
            model_id="prebuilt-layout", 
            body=AnalyzeDocumentRequest(url_source=url)
        )
        
        result = poller.result()
        
        # 提取信息（与上面类似的逻辑）
        extracted_data = {
            'text': '',
            'pages': [],
            'tables': [],
            'styles': []
        }
        
        # 提取样式
        if result.styles:
            for style in result.styles:
                extracted_data['styles'].append({
                    'is_handwritten': style.is_handwritten if hasattr(style, 'is_handwritten') else False
                })
        
        # 提取页面和文本
        if result.pages:
            for page_idx, page in enumerate(result.pages):
                page_data = {
                    'page_number': page_idx + 1,
                    'width': page.width,
                    'height': page.height,
                    'lines': [],
                }
                
                if page.lines:
                    for line in page.lines:
                        page_data['lines'].append({
                            'content': line.content
                        })
                        extracted_data['text'] += line.content + '\n'
                
                extracted_data['pages'].append(page_data)
        
        # 提取表格
        if result.tables:
            for table_idx, table in enumerate(result.tables):
                table_data = {
                    'table_number': table_idx + 1,
                    'row_count': table.row_count,
                    'column_count': table.column_count,
                    'cells': []
                }
                
                if table.cells:
                    for cell in table.cells:
                        table_data['cells'].append({
                            'row_index': cell.row_index,
                            'column_index': cell.column_index,
                            'content': cell.content
                        })
                
                extracted_data['tables'].append(table_data)
        
        return jsonify({
            'success': True,
            'data': extracted_data
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': f'分析URL时出错: {str(e)}'
        }), 500


@app.route('/download-markdown', methods=['POST'])
def download_markdown():
    """下载 Markdown 格式的文档"""
    data = request.get_json()
    extracted_data = data.get('data', {})
    filename = data.get('filename', 'document.md')
    
    try:
        # 生成 Markdown
        markdown_content = convert_to_markdown(extracted_data)
        
        # 创建字节流，添加 UTF-8 BOM 以确保 Windows 正确识别编码
        markdown_bytes = BytesIO()
        markdown_bytes.write('\ufeff'.encode('utf-8'))  # UTF-8 BOM
        markdown_bytes.write(markdown_content.encode('utf-8'))
        markdown_bytes.seek(0)
        
        # 返回文件
        return send_file(
            markdown_bytes,
            mimetype='text/markdown; charset=utf-8',
            as_attachment=True,
            download_name=filename
        )
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': f'生成 Markdown 失败: {str(e)}'
        }), 500


if __name__ == '__main__':
    # 确保上传文件夹存在
    os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
    
    # 启动服务器
    app.run(debug=True, host='0.0.0.0', port=5000)
