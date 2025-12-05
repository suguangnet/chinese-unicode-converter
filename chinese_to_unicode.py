import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox
import pyperclip


class ChineseToUnicodeApp:
    def __init__(self, root):
        self.root = root
        self.root.title("汉字转Unicode十进制 - FontCreator字体库工具")
        self.root.geometry("700x550")
        self.root.resizable(True, True)
        
        # 居中屏幕
        self.center_window()
        
        # 创建界面
        self.create_widgets()
        
    def center_window(self):
        """将窗口居中显示"""
        self.root.update_idletasks()
        width = self.root.winfo_width()
        height = self.root.winfo_height()
        x = (self.root.winfo_screenwidth() // 2) - (width // 2)
        y = (self.root.winfo_screenheight() // 2) - (height // 2)
        self.root.geometry(f'{width}x{height}+{x}+{y}')
        
    def create_widgets(self):
        
        # 说明文字
        desc_label = tk.Label(self.root, text="输入汉字，转换为Unicode十进制编码，用于FontCreator制作字体库",
                             font=("Arial", 10))
        desc_label.pack(pady=5)
        
        # 输入区域框架
        input_frame = tk.Frame(self.root)
        input_frame.pack(pady=10, padx=20, fill=tk.X)
        
        # 输入标签
        input_label = tk.Label(input_frame, text="请输入汉字:")
        input_label.pack(anchor=tk.W)
        
        # 输入文本框
        self.input_text = tk.Text(input_frame, height=5)
        self.input_text.pack(fill=tk.X, pady=5)
        
        # 分隔符选项框架
        separator_frame = tk.Frame(self.root)
        separator_frame.pack(pady=5)
        
        # 分隔符标签
        separator_label = tk.Label(separator_frame, text="输出分隔符:")
        separator_label.pack(side=tk.LEFT)
        
        # 分隔符变量
        self.separator_var = tk.StringVar(value="无")
        self.separator_var.trace('w', self.on_separator_change)  # 绑定分隔符变化事件
        
        # 分隔符选项
        sep_none_rb = tk.Radiobutton(separator_frame, text="无", variable=self.separator_var, value="无")
        sep_none_rb.pack(side=tk.LEFT, padx=10)
        
        sep_comma_rb = tk.Radiobutton(separator_frame, text="逗号(,)" , variable=self.separator_var, value="逗号")
        sep_comma_rb.pack(side=tk.LEFT, padx=10)
        
        sep_space_rb = tk.Radiobutton(separator_frame, text="空格" , variable=self.separator_var, value="空格")
        sep_space_rb.pack(side=tk.LEFT, padx=10)
        
        # 按钮框架
        button_frame = tk.Frame(self.root)
        button_frame.pack(pady=10)
        
        # 转换按钮
        convert_btn = tk.Button(button_frame, text="转换为Unicode十进制", 
                               command=self.convert_to_unicode,
                               bg="#4CAF50", fg="white", 
                               font=("Arial", 10, "bold"),
                               padx=20)
        convert_btn.pack(side=tk.LEFT, padx=10)
        
        # 清空按钮
        clear_btn = tk.Button(button_frame, text="清空", 
                             command=self.clear_all,
                             bg="#f44336", fg="white",
                             font=("Arial", 10, "bold"),
                             padx=20)
        clear_btn.pack(side=tk.LEFT, padx=10)
        
        # 复制按钮
        copy_btn = tk.Button(button_frame, text="复制结果", 
                            command=self.copy_result,
                            bg="#2196F3", fg="white",
                            font=("Arial", 10, "bold"),
                            padx=20)
        copy_btn.pack(side=tk.LEFT, padx=10)
        
        # 输出区域框架
        output_frame = tk.Frame(self.root)
        output_frame.pack(pady=10, padx=20, fill=tk.BOTH, expand=True)
        
        # 输出标签
        output_label = tk.Label(output_frame, text="Unicode十进制编码结果:")
        output_label.pack(anchor=tk.W)
        
        # 输出文本框
        self.output_text = scrolledtext.ScrolledText(output_frame, height=10)
        self.output_text.pack(fill=tk.BOTH, expand=True, pady=5)
        
        # 状态栏
        self.status_var = tk.StringVar()
        self.status_var.set("就绪")
        status_bar = tk.Label(self.root, textvariable=self.status_var, 
                             bd=1, relief=tk.SUNKEN, anchor=tk.W)
        status_bar.pack(side=tk.BOTTOM, fill=tk.X)
        
    def convert_to_unicode(self):
        """将汉字转换为Unicode十进制编码"""
        try:
            # 获取输入文本
            chinese_text = self.input_text.get("1.0", tk.END).strip()
            
            if not chinese_text:
                messagebox.showwarning("警告", "请输入需要转换的汉字！")
                return
                
            # 获取分隔符选项
            separator_option = self.separator_var.get()
            
            # 转换每个字符为Unicode十进制
            unicode_chars = []
            
            for char in chinese_text:
                # 跳过空白字符和分隔符
                if char.isspace() or char in [',', '，']:
                    continue
                    
                # 获取字符的Unicode码点（十进制）
                unicode_decimal = ord(char)
                unicode_chars.append(str(unicode_decimal))
            
            # 根据选择的分隔符生成结果
            if separator_option == "无":
                # 无分隔符，所有Unicode码连接在一起
                result_text = "".join(unicode_chars)
            elif separator_option == "逗号":
                # 生成逗号分隔的Unicode码
                result_text = ",".join(unicode_chars)
                # 同时更新输入框内容为逗号分隔
                self.input_text.delete("1.0", tk.END)
                self.input_text.insert("1.0", ",".join(chinese_text.replace(" ", "").replace(",", "")))
            elif separator_option == "空格":
                # 生成空格分隔的Unicode码
                result_text = " ".join(unicode_chars)
                # 同时更新输入框内容为空格分隔
                self.input_text.delete("1.0", tk.END)
                self.input_text.insert("1.0", " ".join(chinese_text.replace(" ", "").replace(",", "")))
            else:
                # 默认情况，无分隔符
                result_text = "".join(unicode_chars)
            
            # 显示结果
            self.output_text.delete("1.0", tk.END)
            self.output_text.insert("1.0", result_text)
            
            # 更新状态栏
            self.status_var.set(f"成功转换 {len(unicode_chars)} 个字符")
            
        except Exception as e:
            messagebox.showerror("错误", f"转换过程中发生错误：{str(e)}")
            self.status_var.set("转换失败")
            
    def clear_all(self):
        """清空输出结果"""
        self.output_text.delete("1.0", tk.END)
        self.status_var.set("结果已清空")
        
    def on_separator_change(self, *args):
        """当分隔符选项改变时调用"""
        try:
            # 获取当前输入内容
            current_text = self.input_text.get("1.0", tk.END).strip()
            if not current_text:
                return
                
            # 获取分隔符选项
            separator_option = self.separator_var.get()
            
            # 清理现有内容（移除空格和逗号）
            cleaned_text = current_text.replace(" ", "").replace(",", "")
            
            # 根据选择的分隔符重新格式化输入内容
            if separator_option == "逗号" and len(cleaned_text) > 1:
                formatted_text = ",".join(list(cleaned_text))
                self.input_text.delete("1.0", tk.END)
                self.input_text.insert("1.0", formatted_text)
            elif separator_option == "空格" and len(cleaned_text) > 1:
                formatted_text = " ".join(list(cleaned_text))
                self.input_text.delete("1.0", tk.END)
                self.input_text.insert("1.0", formatted_text)
            elif separator_option == "无":
                # 恢复为无分隔符
                self.input_text.delete("1.0", tk.END)
                self.input_text.insert("1.0", cleaned_text)
        except Exception as e:
            pass  # 忽略错误，避免干扰用户体验
        
    def copy_result(self):
        """复制结果到剪贴板"""
        try:
            result_text = self.output_text.get("1.0", tk.END).strip()
            if result_text:
                pyperclip.copy(result_text)
                messagebox.showinfo("成功", "结果已复制到剪贴板！")
                self.status_var.set("结果已复制")
            else:
                messagebox.showwarning("警告", "没有可复制的内容！")
        except Exception as e:
            messagebox.showerror("错误", f"复制失败：{str(e)}")

def main():
    root = tk.Tk()
    app = ChineseToUnicodeApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()