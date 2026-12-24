# Aidoku 中文源聚合

聚合多个社区 Aidoku 源列表中的**中文（lang=zh）**源，镜像 `.aix` 与图标，自带列表可直接添加。

## 添加到 Aidoku

在 Aidoku「源列表」中添加：

```
https://raw.githubusercontent.com/doimty/aidoku-sources/main/public/
```

## 来源

- [suiyuran/aidoku-zh-sources](https://github.com/suiyuran/aidoku-zh-sources)（25 中文源）
- [WhisperKit/zh-sources](https://github.com/WhisperKit/zh-sources)（12）
- [geniusgordon/aidoku-community-sources](https://github.com/geniusgordon/aidoku-community-sources)（2）
- [Skittyblock/aidoku-community-sources](https://github.com/Skittyblock/aidoku-community-sources)（其中 3 个中文源）
- beerpiss/aidoku-ln-sources 无中文源，未纳入

去重：同 id 保留版本高者（zh.18mh、zh.manhuaren 各去重 1）。上游 index 中 3 个源版本过期导致 404（zh.bilicomic、zh.komiic、zh.mycomic），已按仓库实际文件修正为新版纳入。共 **40 个中文源**。

各源版权归原作者/上游仓库所有，本仓库仅做聚合镜像。可用性测试见 [SOURCE-TEST.md](SOURCE-TEST.md)，聚合细节见 [AGGREGATION-REPORT.md](AGGREGATION-REPORT.md)。重新聚合：`python3 aggregate.py`。
