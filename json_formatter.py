#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import json
import sys
import argparse
import os
from typing import Optional, Dict, Any


class JSONFormatter:
    """JSON格式化工具类"""
    
    def __init__(self, indent: int = 2, ensure_ascii: bool = False):
        """
        初始化格式化器
        
        Args:
            indent: 缩进空格数
            ensure_ascii: 是否确保ASCII输出
        """
        self.indent = indent
        self.ensure_ascii = ensure_ascii
    
    def format_json(self, json_str: str) -> str:
        """
        格式化JSON字符串
        
        Args:
            json_str: 要格式化的JSON字符串
            
        Returns:
            格式化后的JSON字符串
            
        Raises:
            json.JSONDecodeError: 当JSON格式错误时
        """
        try:
            # 解析JSON
            parsed = json.loads(json_str)
            # 格式化输出
            formatted = json.dumps(
                parsed, 
                indent=self.indent, 
                ensure_ascii=self.ensure_ascii,
                sort_keys=False
            )
            return formatted
        except json.JSONDecodeError as e:
            raise e
    
    def format_json_file(self, file_path: str) -> str:
        """
        从文件读取并格式化JSON
        
        Args:
            file_path: JSON文件路径
            
        Returns:
            格式化后的JSON字符串
        """
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
            return self.format_json(content)
        except FileNotFoundError:
            raise FileNotFoundError(f"文件未找到: {file_path}")
        except Exception as e:
            raise e
    
    def is_valid_json(self, json_str: str) -> bool:
        """
        检查是否为有效的JSON
        
        Args:
            json_str: 要检查的字符串
            
        Returns:
            是否为有效JSON
        """
        try:
            json.loads(json_str)
            return True
        except json.JSONDecodeError:
            return False


def main():
    """主函数"""
    parser = argparse.ArgumentParser(
        description='JSON格式化工具 - 将JSON数据格式化为易读的结构',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
使用示例:
  python json_formatter.py '{"name":"John","age":30}'
  python json_formatter.py -f data.json
  python json_formatter.py -i
        """
    )
    
    parser.add_argument(
        'json_string', 
        nargs='?', 
        help='要格式化的JSON字符串'
    )
    
    parser.add_argument(
        '-f', '--file',
        help='从文件读取JSON数据'
    )
    
    parser.add_argument(
        '-i', '--interactive',
        action='store_true',
        help='交互式模式'
    )
    
    parser.add_argument(
        '--indent',
        type=int,
        default=2,
        help='缩进空格数 (默认: 2)'
    )
    
    parser.add_argument(
        '--ascii',
        action='store_true',
        help='确保ASCII输出'
    )
    
    args = parser.parse_args()
    
    formatter = JSONFormatter(
        indent=args.indent,
        ensure_ascii=args.ascii
    )
    
    try:
        if args.interactive:
            # 交互式模式
            print("JSON格式化工具 - 交互式模式")
            print("请输入JSON数据 (输入空行结束):")
            print("=" * 50)
            
            lines = []
            while True:
                try:
                    line = input()
                    if line.strip() == '':
                        break
                    lines.append(line)
                except EOFError:
                    break
            
            json_input = '\n'.join(lines)
            
            if not json_input.strip():
                print("未输入任何数据")
                return
            
            if formatter.is_valid_json(json_input):
                formatted = formatter.format_json(json_input)
                print("\n格式化结果:")
                print("=" * 50)
                print(formatted)
            else:
                print("错误: 输入的JSON格式无效")
        
        elif args.file:
            # 从文件读取
            if not os.path.exists(args.file):
                print(f"错误: 文件不存在: {args.file}")
                return
            
            formatted = formatter.format_json_file(args.file)
            print(formatted)
        
        elif args.json_string:
            # 从命令行参数读取
            if formatter.is_valid_json(args.json_string):
                formatted = formatter.format_json(args.json_string)
                print(formatted)
            else:
                print("错误: 输入的JSON格式无效")
                sys.exit(1)
        
        else:
            # 没有参数时显示帮助
            parser.print_help()
    
    except json.JSONDecodeError as e:
        print(f"JSON解析错误: {e}")
        sys.exit(1)
    except FileNotFoundError as e:
        print(f"文件错误: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"发生错误: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
