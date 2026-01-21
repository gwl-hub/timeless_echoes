# -*- coding: utf-8 -*-
"""
脚本功能：修改维多利亚3中所有txt文件里的松散政权（country_type = decentralized）的颜色为指定RGB颜色。
使用方法：
1. 将本脚本保存为.py文件（如change_all_colors.py）。
2. 修改new_color变量为您想要的RGB值（格式为"r g b"，如"255 0 0"代表红色）。
3. 将脚本放在包含游戏文件的文件夹中。
4. 运行脚本，所有txt文件中的松散政权颜色将被修改。
"""

import os
import re
import codecs

# 设置新的RGB颜色值，请修改为您想要的颜色，例如"255 0 0"代表红色
new_color = "0.522 0.447 0.38"  # 请替换为您的RGB值，格式为"r g b"

def detect_encoding(file_path):
    """检测文件编码，支持UTF-8和UTF-8 with BOM"""
    try:
        # 尝试用UTF-8 with BOM读取
        with open(file_path, 'r', encoding='utf-8-sig') as f:
            f.read()
        return 'utf-8-sig'
    except UnicodeDecodeError:
        try:
            # 尝试用普通UTF-8读取
            with open(file_path, 'r', encoding='utf-8') as f:
                f.read()
            return 'utf-8'
        except UnicodeDecodeError:
            # 如果都不是，默认使用UTF-8
            return 'utf-8'

def process_file(file_path):
    """处理单个文件"""
    encoding = detect_encoding(file_path)
    
    # 读取文件内容
    with open(file_path, 'r', encoding=encoding) as file:
        content = file.read()
    
    # 使用正则表达式匹配每个政体块（格式为：CODE = { ... }）
    # 改进模式：匹配以三个大写字母开头，后接" = {"，然后任意内容直到匹配的"}"（处理嵌套括号）
    pattern = r'([A-Z]{3}\s*=\s*\{[^{}]*(?:\{[^{}]*\}[^{}]*)*\})'
    blocks = re.findall(pattern, content)
    
    if not blocks:
        print(f"在文件 {file_path} 中未找到任何政体块，跳过处理")
        return False
    
    modified_blocks = []
    modified_count = 0
    
    for block in blocks:
        # 检查当前块是否包含"country_type = decentralized"
        if 'country_type = decentralized' in block:
            # 使用正则表达式替换color行：匹配"color = { 数字 数字 数字 }"，并替换为新的RGB值
            # 改进模式：更灵活地匹配颜色格式
            color_pattern = r'color\s*=\s*\{\s*(\d+)\s+(\d+)\s+(\d+)\s*\}'
            if re.search(color_pattern, block):
                modified_block = re.sub(color_pattern, f'color = {{ {new_color} }}', block)
                modified_blocks.append(modified_block)
                modified_count += 1
            else:
                modified_blocks.append(block)
        else:
            modified_blocks.append(block)
    
    # 如果没有任何修改，跳过写入
    if modified_count == 0:
        print(f"文件 {file_path} 中没有松散政权，跳过处理")
        return False
    
    # 重新构建文件内容（保留原格式）
    # 使用更精确的替换方法，避免破坏文件结构
    new_content = content
    for i, block in enumerate(blocks):
        if i < len(modified_blocks):
            new_content = new_content.replace(block, modified_blocks[i], 1)
    
    # 使用相同的编码写回原文件
    with open(file_path, 'w', encoding=encoding) as file:
        file.write(new_content)
    
    print(f"成功处理文件 {file_path}，修改了 {modified_count} 个松散政权的颜色")
    return True

def main():
    """主函数：处理当前目录下所有txt文件"""
    current_dir = os.path.dirname(os.path.abspath(__file__))
    
    # 获取当前目录下所有txt文件
    txt_files = [f for f in os.listdir(current_dir) 
                if f.endswith('.txt') and os.path.isfile(os.path.join(current_dir, f))]
    
    if not txt_files:
        print("在当前目录下未找到任何txt文件")
        return
    
    print(f"找到 {len(txt_files)} 个txt文件，开始处理...")
    
    processed_count = 0
    for txt_file in txt_files:
        file_path = os.path.join(current_dir, txt_file)
        try:
            if process_file(file_path):
                processed_count += 1
        except Exception as e:
            print(f"处理文件 {txt_file} 时出错: {str(e)}")
    
    print(f"\n处理完成！共处理了 {processed_count} 个文件，松散政权的颜色已更改为RGB({new_color})。")

if __name__ == "__main__":
    # 确认操作
    confirm = input(f"这将修改当前目录下所有txt文件中松散政权（decentralized）的颜色为RGB({new_color})，并覆盖原文件。确定继续吗？(y/n): ")
    if confirm.lower() in ['y', 'yes', '是']:
        main()
    else:
        print("操作已取消")