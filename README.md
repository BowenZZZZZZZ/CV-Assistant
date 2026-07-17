# CV助手 / CV Assistant

一个面向 Codex 的可复用 Skill：把散落的旧简历、项目材料和本人批注整理成带日期戳的事实资料库，再定义真正需要的岗位版本、选择合适模板、批量生成简历并完成 PDF 质检。

它解决的不是“帮我润色一份简历”，而是建立一套可以持续更新的 CV 系统。

## 工作流

1. 盘点已有 CV、项目材料、论文、作品集和个人主页
2. 建立唯一事实源 CV Knowledge Base
3. 将冲突、缺失和不确定信息集中给本人批注
4. 根据目标岗位的证据需求定义版本矩阵
5. 对比模板的可读性、容量、ATS、语言支持和许可证
6. 用户确认模板后生成不同岗位版本
7. 编译、渲染并逐页检查最终 PDF
8. 资料更新时只从知识库向受影响版本传播

## 目录

- cv-assistant/SKILL.md：核心工作流
- cv-assistant/references：资料库 schema、版本设计、模板选择和质检规则
- cv-assistant/assets：资料库、版本矩阵和中性 LaTeX 模板
- cv-assistant/scripts：创建/定位/校验资料库和检查 PDF 的脚本

## 安装

可以让 Codex 使用 skill-installer 从本仓库安装 cv-assistant 子目录。

也可以手动安装：

    git clone https://github.com/BowenZZZZZZZ/CV-Assistant.git
    cp -R CV-Assistant/cv-assistant ~/.codex/skills/

重新打开 Codex 后，可用以下方式触发：

    用 $cv-assistant 整理我现有的所有 CV，先建立资料库和版本矩阵。

    用 $cv-assistant 读取我在资料库里的批注，生成新的日期戳版本。

    用 $cv-assistant 为这些岗位选择模板并生成所有对应简历。

## 设计原则

- 事实优先：不把参与升级成主导，不把计划写成完成
- 单一事实源：不在多份 CV 中手工维护相互冲突的事实
- 版本有实质差异：不是只换标题，而是重新选择和排序证据
- 用户确认关键决策：尤其是事实纠错、版本拆分和模板选择
- 模板许可证清晰：不打包来源或授权不明的第三方模板
- PDF 必须渲染检查：文本检查不能代替版面检查
- 默认保护隐私：公开仓库不应包含个人资料库或实际简历

## 依赖

- Python 3.9+
- rg
- XeLaTeX 兼容编译器，例如 tectonic
- Poppler 工具：pdfinfo、pdftotext、pdftoppm

## 许可证

仓库中的 Skill、脚本和自带中性模板使用 MIT License。
