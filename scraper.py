import os
import requests
from bs4 import BeautifulSoup
import html2text

def scrape_moonbit_docs():
    # 基础 URL
    base_url = "https://docs.moonbitlang.cn/language/"

    # 目标页面文件名列表
    pages = [
        "introduction.html",
        "fundamentals.html",
        "methods.html",
        "error-handling.html",
        "packages.html",
        "tests.html",
        "benchmarks.html",
        "docs.html",
        "ffi.html",
        "derive.html",
        "async-experimental.html"
    ]

    # 创建用于存放文档的目录
    output_dir = "docs"
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    # 初始化 html2text 转换器
    h = html2text.HTML2Text()
    h.ignore_links = False

    print("开始爬取 MoonBit 文档...")

    for page in pages:
        try:
            # 拼接完整的 URL
            url = base_url + page
            print(f"正在爬取: {url}")

            # 发送 HTTP 请求
            response = requests.get(url)
            response.raise_for_status()  # 如果请求失败则抛出异常

            # 使用 BeautifulSoup 解析 HTML
            soup = BeautifulSoup(response.content, 'html.parser')

            # 提取核心内容区域
            article = soup.find('article', class_='bd-article')

            if article:
                # 将提取的 HTML 内容转换为 Markdown
                html_content = str(article)
                markdown_content = h.handle(html_content)

                # 生成输出文件名
                output_filename = os.path.join(output_dir, page.replace(".html", ".md"))

                # 保存到文件
                with open(output_filename, 'w', encoding='utf-8') as f:
                    f.write(markdown_content)
                print(f"成功保存到: {output_filename}")
            else:
                print(f"警告: 在 {url} 中未找到核心内容区域 (<article class='bd-article'>)")

        except requests.exceptions.RequestException as e:
            print(f"错误: 爬取 {url} 失败 - {e}")
        except Exception as e:
            print(f"处理 {page} 时发生未知错误: {e}")

    print("\n所有文档爬取完成！")

if __name__ == "__main__":
    scrape_moonbit_docs()
