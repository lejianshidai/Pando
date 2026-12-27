# Pando iOS · 1.0.19 (66)
最新版 iOS 源码快照，尚未编译验证，不含 IPA、模型权重、账号数据或签名凭据。此仓库不发布 Release。
 
## 源码与 Xcode 工程
下载以下三个 ZIP 并解压至同一个目录，实际 Xcode 工程位于 `android/src/ios/Minis.xcodeproj`：
- `Pando-iOS-1.0.19-source.zip`：完整 iOS 源码、项目文件、本地化和工程配置。
- `Pando-iOS-1.0.19-assets.zip`：Asset Catalog。
- `Pando-iOS-1.0.19-media.zip`：其余图片等资源。

构建依赖使用公开上游 nanoMuse v1.0.12，固定提交 `4c702503dbd14f5b09d0f62dce9387175c6b3f98`。在 macOS 上运行 `bash restore-source.sh`，可拉取该上游、验证固定提交并将本次完整 iOS 快照覆盖到一个新目录。依赖构建说明见 `android/BUILDING.md` 与 `android/deps`。需自行配置 Xcode 签名与服务商，未包含 API 密钥。

## 许可
Pando 是基于 [nanoMuse](https://github.com/nano-muse/nanoMuse/tree/v1.0.12)（其移动端继承 OpenMinis）的修改版本。保留 GPL-3.0-or-later、第三方许可与原作者声明，见 LICENSE、NOTICE 和 THIRD_PARTY_NOTICES.md；并非原项目官方发行。
