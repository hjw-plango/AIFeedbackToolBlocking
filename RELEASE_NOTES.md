# 🚀 发布说明

## 版本 1.0.0

### 🎉 首次发布

这是一个功能完整的AI交互式反馈工具，专为AI助手和用户之间的有效沟通而设计。

### ✨ 核心特性

- **🚫 会话阻塞机制** - 真正阻塞AI会话，确保用户反馈被收集
- **🖥️ 双界面支持** - GUI图形界面 + 命令行界面
- **📸 多媒体反馈** - 支持文本和图片反馈
- **📚 历史记录管理** - 完整的对话历史保存和查看
- **⚙️ 智能配置** - 一键配置Windsurf全局规则
- **🔒 闭源版本** - 编译为EXE，保护源码

### 📦 文件说明

#### 核心文件
- `ai_feedback_tool_blocking.py` - 主要源码文件
- `dist/AIFeedbackToolBlocking.exe` - 编译后的可执行文件（推荐使用）

#### 文档文件
- `README.md` - 完整使用说明
- `CLOSED_SOURCE_GUIDE.md` - 闭源方案详细说明
- `LICENSE` - 使用许可证
- `RELEASE_NOTES.md` - 本发布说明

### 🎯 使用场景

1. **AI助手集成** - 配置到Windsurf等AI工具的全局规则中
2. **开发工作流** - AI完成任务后收集用户反馈
3. **质量保证** - 确保AI工作符合用户期望
4. **持续改进** - 通过反馈不断优化AI表现

### 🚀 快速开始

#### EXE版本（推荐）
```bash
# 下载并运行
AIFeedbackToolBlocking.exe --gui --project "你的项目路径" --summary "AI工作摘要" --timeout 9999
```

#### Python版本
```bash
# 安装依赖
pip install tk

# 运行工具
python ai_feedback_tool_blocking.py --gui --project "你的项目路径" --summary "AI工作摘要" --timeout 9999
```

### 🔧 Windsurf配置

使用内置的一键配置功能：
1. 运行GUI版本
2. 点击 "⚙️ 配置Windsurf" 按钮
3. 工具会自动配置全局规则

### 📋 系统要求

- **操作系统**: Windows 10/11（推荐）
- **Python版本**: 3.7+（仅Python版本需要）
- **依赖库**: tkinter（GUI支持）
- **磁盘空间**: 30MB（EXE版本）

### 🔄 更新日志

#### v1.0.0 (2026-01-09)
- ✅ 实现基础反馈收集功能
- ✅ 添加GUI和命令行双界面
- ✅ 集成图片上传支持
- ✅ 实现历史记录管理
- ✅ 添加会话阻塞机制
- ✅ 集成Windsurf一键配置
- ✅ 编译闭源EXE版本
- ✅ 完善文档和使用说明

### 🐛 已知问题

- 暂无已知问题

### 📞 支持与反馈

如有问题或建议，请通过以下方式联系：
- 📧 邮箱：support@example.com
- 🐛 问题反馈：GitHub Issues

### 📄 许可证

本软件采用自定义许可证，详见 [LICENSE](LICENSE) 文件。

---

**感谢使用AI交互式反馈工具！** 🎉
