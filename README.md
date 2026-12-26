# AI Workbench · 本地 AI 开源作品集

聚焦面向普通用户和创作者的 AI 应用。

## 自建项目：CutForge 智能投放素材中台

- [宣传作品集与互动案例](cutforge/index.html) · [安装、接口与部署说明](cutforge/README.md) · [后端入口](cutforge/server.py)
- 从参考广告提炼镜头功能与节奏，锁定授权/原创主体，逐镜生成提示词、图像与视频，再剪辑及质检。
- 本地版可执行原创样片拆镜、提示词草案、排序、运镜、轻调色、MP4 / SRT 导出和媒体规则质检。即梦同源 Seedream/Seedance 的方舟接口需在服务端配置权限；静态案例不会发送素材或发起生成。

## 开源应用精选

- [作品集主页源码](index.html)：含广告粗剪交互演示。静态页面可直接在浏览器打开，演示不上传文件，也不实际调用模型或导出视频。
- [广告素材剪辑案例与试用指南](AD-CUT.md)：包含实际操作、选段策略和验收清单。

### 项目清单

| 应用 | 用来做什么 | 本地试用入口 | GitHub Fork | 上游授权与收录时的提交 |
| --- | --- | --- | --- | --- |
| FunClip | 识别口播后按文本或说话人剪出片段 | [安装与排障](https://github.com/modelscope/FunClip/blob/8079970de3b951fab0219e6eaf9666aa1418c83a/docs/installation.md) · [发布包](https://github.com/modelscope/FunClip/releases/latest) | [FunClip](https://github.com/qiuyang2002222-star/FunClip) | [MIT · 8079970](https://github.com/modelscope/FunClip/blob/8079970de3b951fab0219e6eaf9666aa1418c83a/LICENSE) |
| Upscayl | 放大低分辨率的商品图、封面图 | [桌面客户端下载](https://upscayl.org/download) | [upscayl](https://github.com/qiuyang2002222-star/upscayl) | [AGPL-3.0 · a00d55f](https://github.com/upscayl/upscayl/blob/a00d55fee90e0f9435d5eaa86e76700df8199af8/LICENSE) |
| Buzz | 在本地转写音视频，导出 SRT、VTT 或 TXT | [Buzz Classic](https://buzzcaptions.com/) | [buzz](https://github.com/qiuyang2002222-star/buzz) | [MIT · 67db33e](https://github.com/chidiwilliams/buzz/blob/67db33ed190537f41e1db987a568ab95c96467b6/LICENSE) |
| Jan | 在桌面下载和运行语言模型，试写广告脚本变体或做通用对话 | [Jan Desktop 下载](https://github.com/janhq/jan/releases) | [jan](https://github.com/qiuyang2002222-star/jan) | [Apache-2.0 · 49a84bd](https://github.com/janhq/jan/blob/49a84bdeaebdfc0f36c00f252eb638f516a48432/LICENSE) |

四个应用由其各自上游作者维护，Fork 保留提交历史及授权。未在本机安装或端到端验证四个应用。首次安装、下载模型通常需要联网；连接云模型时，数据将按所选服务的规则处理。本仓库未打包模型权重、商业广告或第三方安装包。用于商用素材时，请另行核对模型、字体、音乐及素材授权。
