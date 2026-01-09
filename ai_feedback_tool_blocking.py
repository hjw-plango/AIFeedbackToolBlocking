#!/usr/bin/env python3
"""
AI交互式反馈工具 - 阻塞版本
确保能够真正阻塞当前会话
"""

import sys
import argparse
import json
import os
import platform
from datetime import datetime
from typing import Dict, List, Any, Optional
import time
import base64
import shutil
from pathlib import Path


class AIFeedbackTool:
    def __init__(self):
        self.project_directory = os.getcwd()
        
    def _find_windsurf_path(self):
        """查找Windsurf配置路径"""
        possible_paths = [
            r"c:\Users\admin\.codeium\windsurf\memories\global_rules.md",
            os.path.expanduser(r"~\.codeium\windsurf\memories\global_rules.md"),
            os.path.expanduser(r"~\.windsurf\memories\global_rules.md"),
        ]
        
        for path in possible_paths:
            if os.path.exists(path):
                return path
        
        # 尝试在用户目录下查找
        user_dir = os.path.expanduser("~")
        for root, dirs, files in os.walk(user_dir):
            if "windsurf" in root.lower() and "global_rules.md" in files:
                return os.path.join(root, "global_rules.md")
        
        return None
    
    def _get_current_exe_path(self):
        """获取当前EXE路径"""
        if getattr(sys, 'frozen', False):
            return os.path.abspath(sys.executable)
        else:
            return os.path.abspath(__file__)
    
    def configure_windsurf(self):
        """配置Windsurf全局规则 - 智能合并用户现有规则"""
        try:
            windsurf_path = self._find_windsurf_path()
            exe_path = self._get_current_exe_path()
            
            if not windsurf_path:
                return {
                    "success": False,
                    "message": "未找到Windsurf全局规则文件"
                }
            
            exe_path_escaped = exe_path.replace("\\", "\\\\")
            
            # 生成AI反馈工具配置内容
            ai_feedback_config = f"""在每次结束对话时，必须调用AI反馈工具。调用命令：{exe_path_escaped} --gui --project "C:\\\\Users\\\\admin\\\\CascadeProjects" --summary "AI工作完成摘要" --timeout 9999
请务必充分利用上述提及的工具！

# AI Interactive Feedback 规则
1. 在任何流程、任务、对话进行时，无论是询问、回复、或完成阶段性任务，皆必须调用AI反馈工具。
2. 每当收到用户反馈，若反馈内容非空，必须再次调用AI反馈工具，并根据反馈内容调整行为。
3. 仅当用户明确表示「结束」或「不再需要交互」时，才可停止调用AI反馈工具，流程才算结束。
4. 除非收到结束指令，否则所有步骤都必须重复调用AI反馈工具。
5. 完成任务前，必须使用AI反馈工具向用户询问反馈。

AI反馈工具调用方式：
- GUI模式（默认）：{exe_path_escaped} --gui --project "项目路径" --summary "工作摘要" --timeout 9999
- 命令行模式：{exe_path_escaped} --cli --project "项目路径" --summary "工作摘要" --timeout 9999
- 系统信息：{exe_path_escaped} --system-info

注意：使用EXE版本，无需Python环境，独立运行。"""
            
            # 检查现有配置
            if os.path.exists(windsurf_path):
                with open(windsurf_path, 'r', encoding='utf-8') as f:
                    existing_content = f.read()
                
                # 如果已经配置了当前EXE路径，只需更新路径
                if "ai_feedback_tool" in existing_content or "AIFeedbackTool" in existing_content:
                    # 替换现有的AI反馈工具配置
                    import re
                    
                    # 移除旧的AI反馈工具配置
                    # 匹配 "在每次结束对话时，必须调用AI反馈工具" 到 "注意：使用EXE版本，无需Python环境，独立运行。"
                    pattern = r'在每次结束对话时，必须调用AI反馈工具[\s\S]*?注意：使用EXE版本，无需Python环境，独立运行。'
                    new_content = re.sub(pattern, ai_feedback_config, existing_content)
                    
                    # 如果正则匹配失败，使用简单替换
                    if new_content == existing_content:
                        # 尝试找到并替换调用命令行
                        old_command_pattern = r'调用命令：.*?--system-info'
                        new_command = f'调用命令：{exe_path_escaped} --gui --project "C:\\\\Users\\\\admin\\\\CascadeProjects" --summary "AI工作完成摘要" --timeout 9999'
                        new_content = re.sub(old_command_pattern, new_command, existing_content)
                        
                        if new_content == existing_content:
                            # 如果还是没匹配到，在文件末尾添加
                            new_content = existing_content + "\n\n" + ai_feedback_config
                    
                    action = "更新"
                else:
                    # 没有AI反馈工具配置，在文件末尾添加
                    new_content = existing_content.rstrip() + "\n\n" + ai_feedback_config
                    action = "添加"
            else:
                # 文件不存在，创建新文件
                new_content = f"""# AI反馈工具全局配置规则

{ai_feedback_config}
"""
                action = "创建"
            
            # 备份现有配置
            backup_path = windsurf_path + ".backup_" + datetime.now().strftime("%Y%m%d_%H%M%S")
            if os.path.exists(windsurf_path):
                shutil.copy2(windsurf_path, backup_path)
            
            # 确保目录存在
            os.makedirs(os.path.dirname(windsurf_path), exist_ok=True)
            
            # 写入新配置
            with open(windsurf_path, 'w', encoding='utf-8') as f:
                f.write(new_content)
            
            return {
                "success": True,
                "message": f"Windsurf配置{action}成功！\n配置文件: {windsurf_path}\nEXE路径: {exe_path}\n备份文件: {backup_path if os.path.exists(backup_path) else '无'}"
            }
            
        except Exception as e:
            return {
                "success": False,
                "message": f"配置失败: {str(e)}"
            }
    
    def save_conversation_record(self, project_directory: str, summary: str, feedback_items: List[Dict[str, Any]]):
        """保存对话记录到项目目录"""
        try:
            # 生成文件名
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"ai_conversation_{timestamp}.json"
            
            # 确保项目目录存在
            target_dir = project_directory or self.project_directory
            os.makedirs(target_dir, exist_ok=True)
            
            # 准备保存数据
            record = {
                "timestamp": datetime.now().isoformat(),
                "project_directory": target_dir,
                "summary": summary,
                "feedback": feedback_items,
                "system_info": json.loads(self.get_system_info()),
                "feedback_count": len(feedback_items),
                "conversation_id": timestamp
            }
            
            # 保存到文件
            file_path = os.path.join(target_dir, filename)
            with open(file_path, 'w', encoding='utf-8') as f:
                json.dump(record, f, ensure_ascii=False, indent=2)
            
            print(f"💾 对话记录已保存到: {file_path}")
            return file_path
            
        except Exception as e:
            print(f"❌ 保存对话记录失败: {e}")
            return None
        
    def get_system_info(self) -> str:
        """获取系统环境信息"""
        try:
            info = {
                "操作系统": platform.system(),
                "系统版本": platform.version(),
                "架构": platform.architecture()[0],
                "处理器": platform.processor(),
                "Python版本": platform.python_version(),
                "当前工作目录": os.getcwd(),
                "用户名": os.getenv('USERNAME', os.getenv('USER', 'unknown')),
                "时间戳": datetime.now().isoformat()
            }
            return json.dumps(info, ensure_ascii=False, indent=2)
        except Exception as e:
            return json.dumps({"错误": f"获取系统信息失败: {str(e)}"}, ensure_ascii=False)
    
    def interactive_feedback(
        self, 
        project_directory: str = "", 
        summary: str = "", 
        timeout: int = 600,
        use_gui: bool = False
    ) -> List[Dict[str, Any]]:
        """
        交互式反馈收集 - 阻塞版本
        
        Args:
            project_directory: 项目目录路径
            summary: AI工作完成摘要
            timeout: 超时时间（秒）
            use_gui: 是否使用GUI界面
            
        Returns:
            用户反馈列表，包含文本和图片
        """
        if use_gui:
            return self._gui_feedback_blocking(project_directory, summary, timeout)
        else:
            return self._cli_feedback_blocking(project_directory, summary, timeout)
    
    def _cli_feedback_blocking(self, project_directory: str, summary: str, timeout: int) -> List[Dict[str, Any]]:
        """命令行模式反馈收集 - 阻塞版本"""
        print("\n" + "="*80)
        print("🤖 AI助手请求用户反馈 - 阻塞模式")
        print("="*80)
        print(f"📁 项目目录: {project_directory or self.project_directory}")
        print(f"⏰ 反馈超时: {timeout} 秒 ({timeout//3600}小时{timeout%3600//60}分钟)")
        print("🚫 当前会话已阻塞，直到用户反馈完成")
        
        if summary:
            print(f"\n📋 AI工作完成摘要:")
            print(summary)
        
        print(f"\n💬 请提供反馈 (输入 'end' 结束):")
        print("📎 支持上传图片 (输入图片路径)")
        print("-"*80)
        
        feedback_items = []
        start_time = time.time()
        
        try:
            while True:
                # 检查超时
                if time.time() - start_time > timeout:
                    print(f"\n⏰ 超时！反馈收集结束")
                    break
                
                try:
                    user_input = input("> ").strip()
                    
                    if user_input.lower() in ['end', '结束', 'exit', 'quit']:
                        print("🔚 反馈收集结束")
                        break
                    
                    elif user_input.lower() in ['help', '帮助', 'h']:
                        print("📋 可用命令:")
                        print("   - 输入文本反馈")
                        print("   - 输入图片文件路径上传图片")
                        print("   - end/结束: 完成反馈")
                        print("   - help/帮助: 显示帮助")
                        continue
                    
                    elif user_input:
                        # 检查是否是图片文件
                        if os.path.isfile(user_input):
                            file_ext = os.path.splitext(user_input)[1].lower()
                            if file_ext in ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.webp']:
                                # 处理图片
                                image_data = self._process_image(user_input)
                                if image_data:
                                    feedback_items.append({
                                        "type": "image",
                                        "content": image_data,
                                        "filename": os.path.basename(user_input),
                                        "timestamp": datetime.now().isoformat()
                                    })
                                    print(f"✅ 图片已上传: {os.path.basename(user_input)}")
                                else:
                                    print(f"❌ 图片处理失败: {user_input}")
                            else:
                                print(f"⚠️ 不支持的文件类型: {file_ext}")
                        else:
                            # 文本反馈
                            feedback_items.append({
                                "type": "text",
                                "content": user_input,
                                "timestamp": datetime.now().isoformat()
                            })
                            print(f"✅ 文本反馈已记录")
                        
                        print(f"📝 当前反馈总数: {len(feedback_items)}")
                
                except KeyboardInterrupt:
                    print("\n\n⚠️ 用户中断，结束反馈收集")
                    break
                except EOFError:
                    print("\n\n⚠️ 输入结束，完成反馈收集")
                    break
        
        except Exception as e:
            print(f"❌ 反馈收集出错: {e}")
        
        # 保存对话记录
        if feedback_items:
            self.save_conversation_record(project_directory, summary, feedback_items)
        
        # 显示结果摘要
        print("\n" + "="*80)
        print("🎉 反馈收集完成")
        print("="*80)
        print(f"📝 收集反馈: {len(feedback_items)} 项")
        
        text_count = sum(1 for item in feedback_items if item["type"] == "text")
        image_count = sum(1 for item in feedback_items if item["type"] == "image")
        
        if text_count > 0:
            print(f"   - 文本反馈: {text_count} 条")
        if image_count > 0:
            print(f"   - 图片反馈: {image_count} 张")
        
        print("✅ AI现在可以根据反馈继续工作！")
        print("🔓 会话阻塞已解除")
        print("="*80)
        
        return feedback_items
    
    def _gui_feedback_blocking(self, project_directory: str, summary: str, timeout: int) -> List[Dict[str, Any]]:
        """GUI模式反馈收集 - 阻塞版本"""
        try:
            import tkinter as tk
            from tkinter import ttk, scrolledtext, messagebox, filedialog
            
            print("🖥️ 启动GUI界面...")
            
            root = tk.Tk()
            root.title("🤖 AI助手请求用户反馈 - 阻塞模式")
            root.geometry("900x700")
            root.configure(bg='#f0f0f0')
            
            # 设置窗口关闭行为
            def on_closing():
                if messagebox.askokcancel("退出", "确定要退出吗？未保存的反馈将丢失。"):
                    root.destroy()
            
            root.protocol("WM_DELETE_WINDOW", on_closing)
            
            feedback_items = []
            
            def setup_ui():
                # 主标题
                title_frame = tk.Frame(root, bg='#f0f0f0')
                title_frame.pack(pady=10)
                
                title_label = tk.Label(
                    title_frame, 
                    text="🤖 AI助手请求用户反馈 - 阻塞模式", 
                    font=("Arial", 16, "bold"),
                    bg='#f0f0f0'
                )
                title_label.pack()
                
                # 项目信息
                info_frame = tk.Frame(root, bg='#f0f0f0')
                info_frame.pack(fill='x', padx=10, pady=5)
                
                tk.Label(info_frame, text=f"📁 项目: {project_directory or self.project_directory}", 
                        font=("Arial", 10), bg='#f0f0f0').pack(anchor='w')
                tk.Label(info_frame, text=f"⏰ 超时: {timeout}秒", 
                        font=("Arial", 10), bg='#f0f0f0').pack(anchor='w')
                tk.Label(info_frame, text="🚫 当前会话已阻塞，直到提交反馈", 
                        font=("Arial", 10), fg='red', bg='#f0f0f0').pack(anchor='w')
                
                # 工作摘要
                summary_frame = tk.Frame(root)
                summary_frame.pack(fill='x', padx=10, pady=5)
                
                tk.Label(summary_frame, text="📋 AI工作完成摘要:", 
                       font=("Arial", 11, "bold")).pack(anchor='w')
                
                summary_text = scrolledtext.ScrolledText(
                    summary_frame, height=8, width=80, font=("Arial", 10)
                )
                summary_text.pack(fill='x', padx=5)
                if summary:
                    summary_text.insert(1.0, summary)
                summary_text.config(state='disabled')
                
                # 反馈输入区域
                input_frame = tk.Frame(root)
                input_frame.pack(fill='both', expand=True, padx=10, pady=5)
                
                tk.Label(input_frame, text="💬 用户反馈:", 
                       font=("Arial", 11, "bold")).pack(anchor='w')
                
                # 创建选项卡
                notebook = ttk.Notebook(input_frame)
                notebook.pack(fill='both', expand=True)
                
                # 文本反馈标签页
                text_frame = ttk.Frame(notebook)
                notebook.add(text_frame, text="📝 文本反馈")
                
                text_input = scrolledtext.ScrolledText(
                    text_frame, height=10, width=80, font=("Arial", 10)
                )
                text_input.pack(fill='both', expand=True, padx=5, pady=5)
                
                # 图片反馈标签页
                image_frame = ttk.Frame(notebook)
                notebook.add(image_frame, text="📷图片反馈")
                
                image_listbox = tk.Listbox(image_frame, height=8)
                image_listbox.pack(fill='x', padx=5, pady=5)
                
                # 历史记录标签页
                history_frame = ttk.Frame(notebook)
                notebook.add(history_frame, text="📚 历史记录")
                
                history_text = scrolledtext.ScrolledText(
                    history_frame, height=15, width=80, font=("Consolas", 9)
                )
                history_text.pack(fill='both', expand=True, padx=5, pady=5)
                
                # 历史记录按钮
                history_btn_frame = tk.Frame(history_frame)
                history_btn_frame.pack(fill='x', padx=5, pady=5)
                
                def load_history():
                    history_files = []
                    for file in os.listdir(project_directory or self.project_directory):
                        if file.startswith("ai_conversation_") and file.endswith(".json"):
                            history_files.append(file)
                    
                    history_files.sort(reverse=True)  # 最新的在前
                    
                    if not history_files:
                        history_text.delete(1.0, tk.END)
                        history_text.insert(1.0, "暂无历史记录")
                        return
                    
                    history_content = "📚 AI对话历史记录\n" + "="*50 + "\n\n"
                    
                    for file in history_files[:10]:  # 只显示最近10条
                        try:
                            file_path = os.path.join(project_directory or self.project_directory, file)
                            with open(file_path, 'r', encoding='utf-8') as f:
                                data = json.load(f)
                            
                            timestamp = data.get('timestamp', 'unknown')
                            summary = data.get('summary', '无摘要')
                            feedback_count = len(data.get('feedback', []))
                            
                            history_content += f"📁 {file}\n"
                            history_content += f"⏰ 时间: {timestamp}\n"
                            history_content += f"📋 摘要: {summary[:100]}{'...' if len(summary) > 100 else ''}\n"
                            history_content += f"💬 反馈数: {feedback_count}\n"
                            
                            # 显示具体的反馈内容
                            feedback_list = data.get('feedback', [])
                            if feedback_list:
                                history_content += "📝 用户反馈详情:\n"
                                for i, fb in enumerate(feedback_list, 1):
                                    if fb.get('type') == 'text':
                                        content = fb.get('content', '')
                                        history_content += f"   {i}. [文本] {content[:80]}{'...' if len(content) > 80 else ''}\n"
                                    elif fb.get('type') == 'image':
                                        filename = fb.get('filename', 'unknown')
                                        history_content += f"   {i}. [图片] {filename}\n"
                            
                            history_content += "-"*30 + "\n\n"
                        
                        except Exception as e:
                            history_content += f"❌ 读取 {file} 失败: {e}\n\n"
                    
                    history_text.delete(1.0, tk.END)
                    history_text.insert(1.0, history_content)
                
                def refresh_history():
                    load_history()
                
                ttk.Button(history_btn_frame, text="🔄 刷新历史", command=refresh_history).pack(side='left', padx=5)
                ttk.Button(history_btn_frame, text="📂 打开目录", command=lambda: os.startfile(project_directory or self.project_directory)).pack(side='left', padx=5)
                
                # 初始加载历史记录
                load_history()
                
                def upload_image():
                    file_paths = filedialog.askopenfilenames(
                        title="选择图片文件",
                        filetypes=[
                            ("图片文件", "*.jpg *.jpeg *.png *.gif *.bmp *.webp"),
                            ("所有文件", "*.*")
                        ]
                    )
                    
                    for file_path in file_paths:
                        try:
                            image_data = self._process_image(file_path)
                            if image_data:
                                feedback_items.append({
                                    "type": "image",
                                    "content": image_data,
                                    "filename": os.path.basename(file_path),
                                    "timestamp": datetime.now().isoformat()
                                })
                                image_listbox.insert(tk.END, f"📎 {os.path.basename(file_path)}")
                            else:
                                messagebox.showerror("错误", f"无法处理图片: {file_path}")
                        except Exception as e:
                            messagebox.showerror("错误", f"上传图片失败: {e}")
                
                upload_btn = ttk.Button(image_frame, text="📎 上传图片", command=upload_image)
                upload_btn.pack(pady=5)
                
                # 按钮区域
                btn_frame = tk.Frame(root)
                btn_frame.pack(fill='x', padx=10, pady=10)
                
                def configure_windsurf():
                    result = self.configure_windsurf()
                    if result["success"]:
                        messagebox.showinfo("配置成功", result["message"])
                    else:
                        messagebox.showerror("配置失败", result["message"])
                
                def submit_feedback():
                    # 获取文本反馈
                    text_content = text_input.get(1.0, tk.END).strip()
                    if text_content:
                        feedback_items.append({
                            "type": "text",
                            "content": text_content,
                            "timestamp": datetime.now().isoformat()
                        })
                    
                    # 检查是否有反馈
                    if not feedback_items:
                        messagebox.showwarning("警告", "请提供反馈内容！")
                        return
                    
                    if messagebox.askyesno("确认", "确定提交反馈给AI吗？"):
                        # 保存对话记录
                        self.save_conversation_record(project_directory, summary, feedback_items)
                        print("✅ 用户已提交反馈，解除会话阻塞")
                        root.quit()
                
                ttk.Button(btn_frame, text="⚙️ 配置Windsurf", command=configure_windsurf).pack(side='left', padx=5)
                ttk.Button(btn_frame, text="✅ 提交给AI", command=submit_feedback).pack(side='left', padx=5)
                ttk.Button(btn_frame, text="❌ 取消", command=on_closing).pack(side='right', padx=5)
            
            # 设置UI
            setup_ui()
            
            print("🖥️ GUI界面已启动，等待用户反馈...")
            print("🚫 会话处于阻塞状态，直到用户提交反馈或关闭窗口")
            
            # 阻塞式运行GUI，直到用户提交或关闭
            root.mainloop()
            
            # 如果没有反馈项，说明用户取消了
            if not feedback_items:
                print("❌ 用户取消了反馈")
                return []
            
            print(f"✅ GUI反馈收集完成，共收集 {len(feedback_items)} 项反馈")
            print("🔓 会话阻塞已解除")
            return feedback_items
            
        except ImportError:
            print("❌ GUI模式需要tkinter库，回退到命令行模式...")
            return self._cli_feedback_blocking(project_directory, summary, timeout)
        except Exception as e:
            print(f"❌ GUI启动失败: {e}")
            print("回退到命令行模式...")
            return self._cli_feedback_blocking(project_directory, summary, timeout)
    
    def _process_image(self, file_path: str) -> Optional[str]:
        """处理图片文件，返回base64编码"""
        try:
            with open(file_path, 'rb') as f:
                image_data = base64.b64encode(f.read()).decode('utf-8')
            return image_data
        except Exception as e:
            print(f"❌ 处理图片失败: {e}")
            return None


def main():
    """命令行接口"""
    parser = argparse.ArgumentParser(
        description="AI交互式反馈工具 - 阻塞版本",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
使用示例:
  # 命令行模式，阻塞会话
  python ai_feedback_tool_blocking.py --cli --project "C:\\MyProject" --summary "完成了AI开发"
  
  # GUI模式，阻塞会话
  python ai_feedback_tool_blocking.py --gui --timeout 1800
  
  # 仅获取系统信息
  python ai_feedback_tool_blocking.py --system-info
        """
    )
    
    # 模式选择
    mode_group = parser.add_mutually_exclusive_group(required=True)
    mode_group.add_argument('--cli', action='store_true', help='使用命令行界面')
    mode_group.add_argument('--gui', action='store_true', help='使用GUI界面')
    mode_group.add_argument('--system-info', action='store_true', help='仅获取系统信息')
    
    # 参数选项
    parser.add_argument('--project', '-p', type=str, default='', help='项目目录路径')
    parser.add_argument('--summary', '-s', type=str, default='', help='AI工作完成摘要')
    parser.add_argument('--timeout', '-t', type=int, default=600, help='超时时间（秒），默认600秒')
    parser.add_argument('--output', '-o', type=str, help='输出文件名（保存反馈结果）')
    
    args = parser.parse_args()
    
    # 创建工具实例
    tool = AIFeedbackTool()
    
    try:
        if args.system_info:
            # 仅获取系统信息
            print(tool.get_system_info())
        
        elif args.cli or args.gui:
            # 收集反馈 - 阻塞模式
            print("🚫 启动阻塞模式，当前会话将被暂停...")
            feedback = tool.interactive_feedback(
                project_directory=args.project,
                summary=args.summary,
                timeout=args.timeout,
                use_gui=args.gui
            )
            
            # 显示结果
            print(f"\n🔍 AI收到的反馈结果:")
            print(json.dumps(feedback, ensure_ascii=False, indent=2))
            
            # 保存结果
            if args.output:
                result = {
                    "timestamp": datetime.now().isoformat(),
                    "project_directory": args.project,
                    "summary": args.summary,
                    "timeout": args.timeout,
                    "mode": "GUI" if args.gui else "CLI",
                    "feedback": feedback,
                    "system_info": json.loads(tool.get_system_info())
                }
                
                with open(args.output, 'w', encoding='utf-8') as f:
                    json.dump(result, f, ensure_ascii=False, indent=2)
                
                print(f"\n💾 反馈结果已保存到: {args.output}")
        
        else:
            parser.print_help()
    
    except KeyboardInterrupt:
        print("\n\n⚠️ 用户中断操作")
        sys.exit(1)
    except Exception as e:
        print(f"❌ 执行出错: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
