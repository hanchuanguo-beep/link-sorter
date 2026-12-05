# Link Sorter · 链接整理

[![tests](https://github.com/hanchuanguo-beep/link-sorter/actions/workflows/test.yml/badge.svg)](https://github.com/hanchuanguo-beep/link-sorter/actions/workflows/test.yml)

把一段文字里散落的网址整理成一份 Markdown 阅读待办：按域名分组、去重，标题从网址路径自动生成。

只用 Python 标准库，无需安装依赖。需要 Python 3.9 或更新版本。

## 用法

```sh
python3 link_basket.py notes.txt > reading-list.md
pbpaste | python3 link_basket.py              # 也可以从标准输入读取
```

输入示例（示例数据）：

```text
今天看到https://example.com/ai-agent-guide，挺好。
还有 https://Example.com/ai-agent-guide#part-2 和（https://github.com/someone/link-sorter）。
```

输出：

```markdown
# 链接整理 · 阅读清单

## example.com

- [ ] [ai agent guide](<https://example.com/ai-agent-guide>)

## github.com

- [ ] [link sorter](<https://github.com/someone/link-sorter>)
```

## 规则

- 只差 `#锚点` 的链接合并成一条；协议和域名不区分大小写。
- 网址遇到空白、引号、尖括号、**中文标点或汉字**就结束，中文笔记里紧跟在网址后面的「，」「）」「。」不会被吞进链接。
- 去掉网址末尾的英文标点和多余的右括号，但保留成对的括号（例如维基百科链接）。
- 带用户名密码的网址（`https://user:pass@...`）直接跳过，不写进清单。
- 注意：查询参数（`?token=...`）会原样保留，分享清单前请自己检查。

## 测试

```sh
python3 -m unittest discover -s tests -v
```

每次推送都会自动运行测试：Python 3.13 在 Linux 和 macOS 上，最低支持的 Python 3.9 在 macOS 上。

独立实现。以 [MIT 许可证](LICENSE) 开源。
