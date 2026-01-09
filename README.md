# 🤖 AI交互式反馈工具

一个强大的AI助手反馈收集工具，支持GUI和命令行模式，能够阻塞会话直到用户反馈完成。

## ✨ 主要特性

- 🚫 **会话阻塞** - 真正阻塞当前会话，直到用户提交反馈
- 🖥️ **图形界面** - 直观的GUI操作界面
- 💬 **命令行模式** - 纯文本交互支持
- 📸 **图片上传** - 支持多种图片格式反馈
- 📚 **历史记录** - 查看和管理所有对话记录
- 💾 **自动保存** - 对话记录自动保存到项目目录
- ⚙️ **一键配置** - 智能配置Windsurf全局规则

## 📦 文件说明

### 核心文件
- `ai_feedback_tool.py` - 基础版本
- `ai_feedback_tool_blocking.py` - 阻塞增强版本（推荐）

### 文档
- `README.md` - 项目说明文档
- `RELEASE_NOTES.md` - 版本发布说明
- `LICENSE` - 使用许可证

## 🚀 快速开始

### 环境要求
- Python 3.7+
- tkinter（GUI支持）
- Windows系统（推荐）

### 安装依赖
```bash
pip install tk
```

### 运行工具

#### GUI模式（推荐）
```bash
python ai_feedback_tool_blocking.py --gui --project "项目路径" --summary "工作摘要" --timeout 9999
```

#### 命令行模式
```bash
python ai_feedback_tool_blocking.py --cli --project "项目路径" --summary "工作摘要" --timeout 9999
```

#### 获取系统信息
```bash
python ai_feedback_tool_blocking.py --system-info
```

## 🎯 使用场景

### AI助手集成
在AI助手的全局规则中配置：
```
在每次结束对话时，必须调用AI反馈工具。调用命令：python ai_feedback_tool_blocking.py --gui --project "项目路径" --summary "AI工作完成摘要" --timeout 9999
```

### 开发工作流
1. AI完成任务后自动调用反馈工具
2. 用户查看工作摘要并提供反馈
3. AI根据反馈调整行为继续工作
4. 循环直到用户满意

## 🖥️ GUI功能

### 主要界面
- **工作摘要显示** - 查看AI完成的工作内容
- **文本反馈** - 输入文字反馈
- **图片反馈** - 上传图片文件
- **历史记录** - 查看所有对话记录

### 核心按钮
- **⚙️ 配置Windsurf** - 一键配置Windsurf全局规则
- **✅ 提交给AI** - 提交反馈并解除会话阻塞
- **❌ 取消** - 取消操作

## 📋 命令行参数

| 参数 | 说明 | 必需 | 示例 |
|------|------|------|------|
| `--gui` | 使用GUI界面 | 是 | `--gui` |
| `--cli` | 使用命令行界面 | 是 | `--cli` |
| `--system-info` | 仅获取系统信息 | 是 | `--system-info` |
| `--project` | 项目目录路径 | 否 | `--project "C:\MyProject"` |
| `--summary` | AI工作完成摘要 | 否 | `--summary "完成了AI开发"` |
| `--timeout` | 超时时间（秒） | 否 | `--timeout 1800` |
| `--output` | 输出文件名 | 否 | `--output "result.json"` |

## 🔧 Windsurf配置

### 自动配置
1. 运行GUI版本
2. 点击 **"⚙️ 配置Windsurf"** 按钮
3. 工具会自动：
   - 查找Windsurf配置文件
   - 备份现有配置
   - 智能添加AI反馈工具规则
   - 更新工具路径

### 手动配置
在Windsurf的全局规则文件中添加：
```markdown
在每次结束对话时，必须调用AI反馈工具。调用命令：python ai_feedback_tool_blocking.py --gui --project "项目路径" --summary "AI工作完成摘要" --timeout 9999

# AI Interactive Feedback 规则
1. 在任何流程、任务、对话进行时，无论是询问、回复、或完成阶段性任务，皆必须调用AI反馈工具。
2. 每当收到用户反馈，若反馈内容非空，必须再次调用AI反馈工具，并根据反馈内容调整行为。
3. 仅当用户明确表示「结束」或「不再需要交互」时，才可停止调用AI反馈工具，流程才算结束。
4. 除非收到结束指令，否则所有步骤都必须重复调用AI反馈工具。
5. 完成任务前，必须使用AI反馈工具向用户询问反馈。
```

## 📚 历史记录

### 记录格式
对话记录保存在项目目录中，文件名格式：`ai_conversation_YYYYMMDD_HHMMSS.json`

### 记录内容
```json
{
  "timestamp": "2026-01-09T20:30:00",
  "project_directory": "C:\\MyProject",
  "summary": "AI工作完成摘要",
  "feedback": [
    {
      "type": "text",
      "content": "用户反馈内容",
      "timestamp": "2026-01-09T20:30:30"
    }
  ],
  "system_info": {...},
  "feedback_count": 1
}
```

## �️ 开发说明

### 项目结构
```
AI反馈工具/
├── ai_feedback_tool.py              # 基础版本源码
├── ai_feedback_tool_blocking.py     # 阻塞增强版本源码（推荐）
├── README.md                        # 项目说明
├── RELEASE_NOTES.md                 # 版本发布说明
├── LICENSE                          # 使用许可证
└── .gitignore                       # Git忽略文件
```

### 编译为EXE（可选）
如果需要编译为独立可执行文件：
```bash
# 安装PyInstaller
pip install pyinstaller

# 编译为EXE
pyinstaller --onefile --console --name "AIFeedbackToolBlocking" ai_feedback_tool_blocking.py
```

## 📄 许可证

本项目采用MIT许可证：

```
MIT License

Copyright (c) 2026 AI Interactive Feedback Tool

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

## 🤝 贡献

欢迎提交Issue和Pull Request来改进这个工具！

### 贡献指南
1. Fork 本仓库
2. 创建你的特性分支 (`git checkout -b feature/AmazingFeature`)
3. 提交你的更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 打开一个Pull Request

## 📞 支持

如有问题或建议，请通过以下方式联系：
- 📧 邮箱：869027069@qq.com
- 🐛 问题反馈：GitHub Issues
- 💬 讨论：GitHub Discussions

---

**感谢使用AI交互式反馈工具！** 🎉