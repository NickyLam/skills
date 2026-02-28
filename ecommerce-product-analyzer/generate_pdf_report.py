#!/usr/bin/env python3
"""
PDF报告生成器
将Markdown格式的分析报告转换为PDF文件
"""

import os
import sys
from pathlib import Path

try:
    import markdown
    import pdfkit
except ImportError:
    print("正在安装必要的依赖包...")
    os.system(f"{sys.executable} -m pip install markdown pdfkit")
    import markdown
    import pdfkit

def generate_pdf_report(md_file_path, pdf_file_path):
    """
    将Markdown文件转换为PDF
    
    Args:
        md_file_path: Markdown文件路径
        pdf_file_path: 输出的PDF文件路径
    """
    # 读取Markdown文件
    with open(md_file_path, 'r', encoding='utf-8') as f:
        md_content = f.read()
    
    # 转换Markdown为HTML
    html_content = markdown.markdown(
        md_content,
        extensions=[
            'tables',
            'fenced_code',
            'toc',
            'nl2br',
            'sane_lists'
        ]
    )
    
    # 添加CSS样式
    css_style = """
    <style>
        body {
            font-family: "Microsoft YaHei", "SimSun", Arial, sans-serif;
            line-height: 1.6;
            color: #333;
            max-width: 800px;
            margin: 0 auto;
            padding: 20px;
        }
        h1 {
            color: #2c3e50;
            border-bottom: 3px solid #3498db;
            padding-bottom: 10px;
            font-size: 28px;
        }
        h2 {
            color: #34495e;
            border-bottom: 2px solid #95a5a6;
            padding-bottom: 8px;
            margin-top: 30px;
            font-size: 24px;
        }
        h3 {
            color: #7f8c8d;
            margin-top: 25px;
            font-size: 20px;
        }
        table {
            width: 100%;
            border-collapse: collapse;
            margin: 20px 0;
            font-size: 14px;
        }
        th, td {
            border: 1px solid #ddd;
            padding: 8px;
            text-align: left;
        }
        th {
            background-color: #3498db;
            color: white;
            font-weight: bold;
        }
        tr:nth-child(even) {
            background-color: #f2f2f2;
        }
        tr:hover {
            background-color: #e8f4f8;
        }
        code {
            background-color: #f4f4f4;
            padding: 2px 6px;
            border-radius: 3px;
            font-family: "Courier New", monospace;
        }
        blockquote {
            border-left: 4px solid #3498db;
            margin: 20px 0;
            padding: 10px 20px;
            background-color: #f9f9f9;
        }
        hr {
            border: none;
            border-top: 2px solid #ecf0f1;
            margin: 30px 0;
        }
        .highlight {
            background-color: #fff3cd;
            padding: 10px;
            border-radius: 5px;
            border-left: 4px solid #ffc107;
        }
        ul, ol {
            margin: 15px 0;
            padding-left: 30px;
        }
        li {
            margin: 8px 0;
        }
        strong {
            color: #e74c3c;
            font-weight: bold;
        }
        em {
            color: #16a085;
            font-style: italic;
        }
    </style>
    """
    
    # 组合完整的HTML
    full_html = f"""
    <!DOCTYPE html>
    <html lang="zh-CN">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>便携式干衣机选购分析报告</title>
        {css_style}
    </head>
    <body>
        {html_content}
    </body>
    </html>
    """
    
    # 保存HTML文件（可选）
    html_file_path = pdf_file_path.replace('.pdf', '.html')
    with open(html_file_path, 'w', encoding='utf-8') as f:
        f.write(full_html)
    
    # 转换为PDF
    options = {
        'page-size': 'A4',
        'margin-top': '20mm',
        'margin-right': '20mm',
        'margin-bottom': '20mm',
        'margin-left': '20mm',
        'encoding': 'UTF-8',
        'no-outline': None,
        'enable-local-file-access': None
    }
    
    try:
        pdfkit.from_file(html_file_path, pdf_file_path, options=options)
        print(f"✅ PDF报告已生成: {pdf_file_path}")
        print(f"✅ HTML报告已生成: {html_file_path}")
        return True
    except Exception as e:
        print(f"❌ PDF生成失败: {e}")
        print(f"✅ HTML报告已生成: {html_file_path}")
        print("提示: 您可以使用浏览器打开HTML文件，然后打印为PDF")
        return False

def main():
    """主函数"""
    # 定义文件路径
    base_dir = Path(__file__).parent
    reports_dir = base_dir / 'reports'
    reports_dir.mkdir(exist_ok=True)
    
    md_file = reports_dir / '便携式干衣机选购分析报告.md'
    pdf_file = reports_dir / '便携式干衣机选购分析报告.pdf'
    
    if not md_file.exists():
        print(f"❌ Markdown文件不存在: {md_file}")
        return
    
    print("开始生成PDF报告...")
    print(f"输入文件: {md_file}")
    print(f"输出文件: {pdf_file}")
    print("-" * 50)
    
    success = generate_pdf_report(str(md_file), str(pdf_file))
    
    if success:
        print("\n" + "=" * 50)
        print("报告生成完成！")
        print("=" * 50)
        print(f"📄 PDF文件: {pdf_file}")
        print(f"🌐 HTML文件: {pdf_file.with_suffix('.html')}")
    else:
        print("\n" + "=" * 50)
        print("报告生成完成（仅HTML）")
        print("=" * 50)
        print(f"🌐 HTML文件: {pdf_file.with_suffix('.html')}")
        print("💡 提示: 请使用浏览器打开HTML文件，然后打印为PDF")

if __name__ == "__main__":
    main()
