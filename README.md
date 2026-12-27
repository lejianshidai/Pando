# Pando

一只住在 iPhone 里的 AI 工作搭子。

Pando 是面向 iOS 的个人 AI 助手和任务工作台，支持云端模型和设备端本地模型。除了聊天，还可在授权范围内调用工具、处理文件并交付成果。

[下载安装包（v1.0.0）](https://github.com/lejianshidai/Pando/releases/tag/v1.0.0) · [更新记录](CHANGELOG.md)

## 核心能力

| 模块 | 能力 |
|---|---|
| 本地模型 | MLX 模型下载、导入、离线对话与设备资源管理 |
| 云端模型 | 自定义 API 地址、模型和服务商；按服务商配置选择 |
| 工具执行 | 本地工作区终端、公开网页读取、数值计算和文件生成 |
| 办公文件 | Word / Excel / PDF 等文档读取、提取、转换及生成可编辑文件；复杂排版不保证无损还原 |
| 任务工作台 | 管理任务、项目、执行过程及成果，历史会话与文件统一管理 |
| 个性化 | Panda 形象、系统提示词、SOUL、AGENTS 及记忆设置 |

## 安装

1. 在 [Releases](https://github.com/lejianshidai/Pando/releases/latest) 下载 `Pando-v1.0.0-Unsigned.ipa`。
2. 此 IPA 未签名，需要使用自己的开发签名安装，例如 SideStore。可用能力取决于系统及签名权限。
3. 模型权重不随 IPA 分发；本地模型可在应用内下载或导入。

首个公开版本为 **v1.0.0**；实际应用构建号为 **1.0.21 (69)**。当前为测试版，尚未完成全量真机验收。

## 本地模型说明

- 本地推理在设备上进行，不会静默切换云端模型；主动调用联网工具仍会访问网络。
- 使用与应用兼容的 MLX 权重及配置。运行速度、上下文和图像能力取决于模型、可用内存和设备温度。
- 纯文本模型无法直接理解图片像素；设备端 OCR 可读取图片中的文字。
- iOS 会限制后台 GPU 推理，切入后台后不保证持续生成。

## 从源码构建

下载本仓库中的四个 ZIP、`SHA256SUMS` 及 `restore-source.sh`，放在同一目录，在 macOS 运行：

```bash
bash restore-source.sh
cd Pando-source
open src/ios/Pando.xcodeproj
```

恢复后的 `src/ios/Pando.xcodeproj` 为完整 Xcode 工程，scheme 为 `Pando`。推荐 Xcode 26.6，并按恢复目录的 README 和 `deps/` 脚本构建原生依赖。四个 ZIP 分别包含源码、资源图集、图片动画、原生依赖；不包含签名密钥、私人账号数据或模型权重。

本次构建通过 Apple Silicon macOS 编译、文件协议、工具执行宿主测试、Office 文档处理及模型导入回归测试。真机多轮工具调用、视觉和后台行为仍需进一步验证。

## 开源许可

Pando 的部分代码基于 [nanoMuse v1.0.12](https://github.com/nano-muse/nanoMuse/tree/v1.0.12)，使用 GPL-3.0-or-later 许可。原作者署名及第三方许可见 [LICENSE](LICENSE)、[NOTICE](NOTICE)、[THIRD_PARTY_LICENSES.md](THIRD_PARTY_LICENSES.md) 和 [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)。

---

**English:** Pando is an experimental iOS personal AI assistant with on-device MLX inference, configurable cloud providers, a task workspace and file tools. The first public release is v1.0.0, built from application version 1.0.21 (69). The IPA is unsigned. Device-specific behavior is not fully validated.
