#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox, filedialog
import json
import os
import sys


class JSONFormatterGUI:
    """JSON Formatter GUI"""
    
    def __init__(self, root):
        self.root = root
        self.root.title("JSON Formatter Tool")
        self.root.geometry("800x600")
        self.root.minsize(700, 500)
        
        # 设置图标（如果有的话）
        try:
            self.root.iconbitmap("icon.ico")  # Windows图标
        except:
            pass
        
        self.setup_ui()
    
    def setup_ui(self):
        """设置用户界面"""
        # 创建主框架
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # 配置网格权重
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        main_frame.rowconfigure(1, weight=1)
        main_frame.rowconfigure(3, weight=1)
        
        # 标题
        title_label = ttk.Label(main_frame, text="JSON Formatter Tool", 
                               font=("Arial", 16, "bold"))
        title_label.grid(row=0, column=0, columnspan=3, pady=(0, 20))
        
        # 输入区域
        input_frame = ttk.LabelFrame(main_frame, text="Input JSON", padding="5")
        input_frame.grid(row=1, column=0, columnspan=3, sticky=(tk.W, tk.E, tk.N, tk.S))
        input_frame.columnconfigure(0, weight=1)
        input_frame.rowconfigure(0, weight=1)
        
        self.input_text = scrolledtext.ScrolledText(input_frame, height=8, wrap=tk.WORD, font=("Arial", 10))
        self.input_text.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # 按钮框架
        button_frame = ttk.Frame(main_frame)
        button_frame.grid(row=2, column=0, columnspan=3, pady=10)
        
        # 按钮
        ttk.Button(button_frame, text="Format JSON", 
                  command=self.format_json).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Clear", 
                  command=self.clear_all).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Load from File", 
                  command=self.load_from_file).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Save to File", 
                  command=self.save_to_file).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Copy Result", 
                  command=self.copy_result).pack(side=tk.LEFT, padx=5)
        
        # 设置选项框架
        options_frame = ttk.Frame(button_frame)
        options_frame.pack(side=tk.LEFT, padx=20)
        
        ttk.Label(options_frame, text="Indent:").pack(side=tk.LEFT)
        self.indent_var = tk.StringVar(value="2")
        indent_spinbox = ttk.Spinbox(options_frame, from_=1, to=8, width=3,
                                    textvariable=self.indent_var)
        indent_spinbox.pack(side=tk.LEFT, padx=5)
        
        self.ascii_var = tk.BooleanVar()
        ttk.Checkbutton(options_frame, text="ASCII Output", 
                       variable=self.ascii_var).pack(side=tk.LEFT, padx=5)
        
        # 输出区域
        output_frame = ttk.LabelFrame(main_frame, text="Formatted Result", padding="5")
        output_frame.grid(row=3, column=0, columnspan=3, sticky=(tk.W, tk.E, tk.N, tk.S))
        output_frame.columnconfigure(0, weight=1)
        output_frame.rowconfigure(0, weight=1)
        
        self.output_text = scrolledtext.ScrolledText(output_frame, height=12, wrap=tk.WORD, font=("Arial", 10))
        self.output_text.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # 状态栏
        self.status_var = tk.StringVar(value="Ready")
        status_bar = ttk.Label(main_frame, textvariable=self.status_var, 
                              relief=tk.SUNKEN, anchor=tk.W)
        status_bar.grid(row=4, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(5, 0))
        
        # 绑定事件
        self.input_text.bind('<Control-a>', self.select_all)
        self.output_text.bind('<Control-a>', self.select_all)
        
        # 添加示例文本
        self.add_example()
    
    def add_example(self):
        """Add example JSON to input field"""
        example_json = '''{
"name": "John Doe",
"age": 25,
"is_student": false,
"hobbies": ["basketball", "music", "reading"],
"address": {
"city": "New York",
"street": "Main Street",
"zipcode": "10001"
}
}'''
        self.input_text.insert('1.0', example_json)
    
    def format_json(self):
        """Format JSON"""
        input_text = self.input_text.get('1.0', tk.END).strip()
        
        if not input_text:
            messagebox.showwarning("Warning", "Please input JSON data")
            return
        
        try:
            # 获取设置
            indent = int(self.indent_var.get())
            ensure_ascii = self.ascii_var.get()
            
            # 格式化JSON
            parsed = json.loads(input_text)
            formatted = json.dumps(
                parsed, 
                indent=indent, 
                ensure_ascii=ensure_ascii,
                sort_keys=False
            )
            
            # 显示结果
            self.output_text.delete('1.0', tk.END)
            self.output_text.insert('1.0', formatted)
            
            self.status_var.set("Format successful")
            
        except json.JSONDecodeError as e:
            error_msg = f"JSON parsing error: {e}"
            self.output_text.delete('1.0', tk.END)
            self.output_text.insert('1.0', error_msg)
            self.status_var.set("Format failed - JSON format error")
            messagebox.showerror("Error", error_msg)
        except Exception as e:
            error_msg = f"Error occurred: {e}"
            self.output_text.delete('1.0', tk.END)
            self.output_text.insert('1.0', error_msg)
            self.status_var.set("Format failed")
            messagebox.showerror("Error", error_msg)
    
    def clear_all(self):
        """Clear all content"""
        self.input_text.delete('1.0', tk.END)
        self.output_text.delete('1.0', tk.END)
        self.status_var.set("Cleared")
    
    def load_from_file(self):
        """Load JSON from file"""
        file_path = filedialog.askopenfilename(
            title="Select JSON File",
            filetypes=[("JSON files", "*.json"), ("All files", "*.*")]
        )
        
        if file_path:
            try:
                with open(file_path, 'r', encoding='utf-8') as f:
                    content = f.read()
                
                self.input_text.delete('1.0', tk.END)
                self.input_text.insert('1.0', content)
                self.status_var.set(f"Loaded file: {os.path.basename(file_path)}")
                
            except Exception as e:
                messagebox.showerror("Error", f"Failed to read file: {e}")
    
    def save_to_file(self):
        """Save formatted result to file"""
        output_text = self.output_text.get('1.0', tk.END).strip()
        
        if not output_text:
            messagebox.showwarning("Warning", "No content to save")
            return
        
        file_path = filedialog.asksaveasfilename(
            title="Save Formatted Result",
            defaultextension=".json",
            filetypes=[("JSON files", "*.json"), ("All files", "*.*")]
        )
        
        if file_path:
            try:
                with open(file_path, 'w', encoding='utf-8') as f:
                    f.write(output_text)
                
                self.status_var.set(f"Saved to: {os.path.basename(file_path)}")
                messagebox.showinfo("Success", "File saved successfully")
                
            except Exception as e:
                messagebox.showerror("Error", f"Failed to save file: {e}")
    
    def copy_result(self):
        """Copy result to clipboard"""
        output_text = self.output_text.get('1.0', tk.END).strip()
        
        if output_text:
            self.root.clipboard_clear()
            self.root.clipboard_append(output_text)
            self.status_var.set("Result copied to clipboard")
        else:
            messagebox.showwarning("Warning", "No content to copy")
    
    def select_all(self, event):
        """Select all text"""
        event.widget.tag_add('sel', '1.0', 'end')
        return 'break'


def main():
    """主函数"""
    root = tk.Tk()
    app = JSONFormatterGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()
