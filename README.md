# CV助手 / CV Assistant

[中文](#中文) | [English](#english)

> 从事实资料库、本人批注和版本矩阵，到多岗位简历生成与 PDF 质检。
>
> From an evidence-backed knowledge base and user annotations to role-specific CVs and verified PDFs.

## 中文

CV助手是一个面向 Codex 的可复用 Skill：把散落的旧简历、项目材料和本人批注整理成带日期戳的事实资料库，再定义真正需要的岗位版本、选择合适模板、批量生成简历并完成 PDF 质检。

它解决的不是“帮我润色一份简历”，而是建立一套可以持续维护、统一更新、按岗位输出的 CV 系统。

### 工作流

1. 盘点已有 CV、项目材料、论文、作品集和个人主页
2. 建立唯一事实源 CV Knowledge Base
3. 将冲突、缺失和不确定信息集中给本人批注
4. 根据目标岗位的证据需求定义版本矩阵
5. 对比模板的可读性、容量、ATS、语言支持和许可证
6. 用户确认模板后生成不同岗位版本
7. 编译、渲染并逐页检查最终 PDF
8. 资料更新时只从知识库向受影响版本传播

### 目录

- cv-assistant/SKILL.md：核心工作流
- cv-assistant/references：资料库 schema、版本设计、模板选择和质检规则
- cv-assistant/assets：资料库、版本矩阵和中性 LaTeX 模板
- cv-assistant/scripts：创建、定位、校验资料库和检查 PDF 的脚本

### 安装

可以让 Codex 使用 skill-installer 从本仓库安装 cv-assistant 子目录。

也可以手动安装：

    git clone https://github.com/BowenZZZZZZZ/CV-Assistant.git
    cp -R CV-Assistant/cv-assistant ~/.codex/skills/

重新打开 Codex 后，可以这样触发：

    用 $cv-assistant 整理我现有的所有 CV，先建立资料库和版本矩阵。

    用 $cv-assistant 读取我在资料库里的批注，生成新的日期戳版本。

    用 $cv-assistant 为这些岗位选择模板并生成所有对应简历。

### 设计原则

- 事实优先：不把参与升级成主导，不把计划写成完成
- 单一事实源：不在多份 CV 中手工维护相互冲突的事实
- 版本有实质差异：不是只换标题，而是重新选择和排序证据
- 用户确认关键决策：尤其是事实纠错、版本拆分和模板选择
- 模板许可证清晰：不打包来源或授权不明的第三方模板
- PDF 必须渲染检查：文本检查不能代替版面检查
- 默认保护隐私：公开仓库不应包含个人资料库或实际简历

### 依赖

- Python 3.9+
- rg
- XeLaTeX 兼容编译器，例如 tectonic
- Poppler 工具：pdfinfo、pdftotext、pdftoppm

## English

CV Assistant is a reusable Codex skill that turns scattered resumes, project records, publications, portfolio material, and user annotations into a dated source of truth. It then defines the genuinely distinct CV variants a person needs, supports an explicit template-selection step, generates role-specific documents, and verifies the final PDFs.

The goal is not merely to polish one resume. It is to build a maintainable CV system with consistent facts, deliberate variants, and repeatable quality control.

### Workflow

1. Inventory existing CVs, project files, publications, portfolios, and public profiles
2. Build a single source of truth: the CV Knowledge Base
3. Collect conflicts, missing facts, and uncertainties for user annotation
4. Define a version matrix based on the evidence rewarded by target roles
5. Compare templates for readability, capacity, ATS safety, language support, and licensing
6. Generate distinct role-specific CVs after the user confirms the template
7. Compile, render, and inspect every final PDF page
8. Propagate future changes from the knowledge base only to affected variants

### Repository structure

- cv-assistant/SKILL.md: core workflow
- cv-assistant/references: knowledge-base schema, version design, template selection, and QA rules
- cv-assistant/assets: knowledge-base template, version-matrix template, and neutral LaTeX template
- cv-assistant/scripts: utilities for creating, locating, and validating the knowledge base and checking PDFs

### Installation

Ask Codex to use skill-installer to install the cv-assistant subdirectory from this repository.

Or install it manually:

    git clone https://github.com/BowenZZZZZZZ/CV-Assistant.git
    cp -R CV-Assistant/cv-assistant ~/.codex/skills/

Restart Codex, then invoke the skill with prompts such as:

    Use $cv-assistant to review all my existing CVs and create a knowledge base and version matrix first.

    Use $cv-assistant to integrate my annotations and create a new dated knowledge-base edition.

    Use $cv-assistant to compare templates and generate every confirmed CV variant.

### Design principles

- Evidence first: never upgrade participation to leadership or planned work to completed work
- One source of truth: avoid manually maintaining conflicting facts across CV files
- Meaningful variants: reorder and select evidence instead of changing only the headline
- User confirmation for consequential choices, especially fact corrections, version splits, and template selection
- Clear licensing: do not bundle third-party templates with unclear or restrictive terms
- Rendered PDF inspection is mandatory; extracted text cannot validate layout
- Privacy by default: public repositories should not contain a person's actual knowledge base or CVs

### Requirements

- Python 3.9+
- rg
- An XeLaTeX-compatible compiler such as tectonic
- Poppler tools: pdfinfo, pdftotext, and pdftoppm

## License

The skill, scripts, and bundled neutral template are released under the MIT License.
