# 准备工作：安装 Python，运行第一个程序

目标：30 分钟内，在你的电脑上成功运行第一行 Python 代码。

## 第 1 步：安装 Python

### Windows

1. 打开官网下载页：https://www.python.org/downloads/
2. 点击黄色的 **Download Python 3.x.x** 按钮
3. 运行安装包时，**务必勾选最下面的 `Add python.exe to PATH`**（新手最容易漏掉的一步！）
4. 一路点 Install Now 完成

> 📢 如果你下载到的是新版「Python 安装管理器（Python Install Manager）」——
> 安装过程是终端里一连串 `[y/N]` 问答——那么**所有问题都回答 y** 即可，
> 它会自动配好 PATH 并装上最新版 Python。装完注意两件事：
> 1. **关掉当前终端、新开一个**，命令才会生效
> 2. 它有个更短的命令 `py`，和 `python` 等价，哪个顺手用哪个

### Mac

Mac 自带的 Python 版本较旧，建议安装新版：

1. 同样去 https://www.python.org/downloads/ 下载 macOS 安装包
2. 双击安装，一路下一步

### 验证安装成功

打开终端（Windows 按 `Win + R` 输入 `cmd` 回车；Mac 打开「终端」App），输入：

```
python --version
```

如果显示类似 `Python 3.12.4` 的版本号，恭喜，安装成功！
- Windows 上如果不行，试试 `py --version`
- Mac 上如果不行，试试 `python3 --version`，之后所有命令里的 `python` 都换成 `python3`

## 第 2 步：安装代码编辑器 VS Code

代码用记事本也能写，但专业编辑器会帮你高亮语法、提示错误，事半功倍。

1. 下载 VS Code：https://code.visualstudio.com/
2. 安装后打开，点左侧「扩展」图标（四个方块），搜索并安装：
   - **Python**（微软官方出品）
   - **Chinese (Simplified)**（界面汉化，可选）

## 第 3 步：运行你的第一个程序

1. 在电脑上新建一个文件夹，比如叫 `python-learn`
2. 用 VS Code 打开这个文件夹（菜单：文件 → 打开文件夹）
3. 新建一个文件，命名为 `hello.py`（注意后缀是 `.py`）
4. 输入这一行代码：

```python
print("你好，Python！")
```

5. 打开 VS Code 的终端（菜单：终端 → 新建终端），输入：

```
python hello.py
```

如果屏幕上出现了 `你好，Python！`——

🎉 **你已经是一个会写程序的人了。** 接下来去 [week1_basics](../week1_basics/) 开始第一周的学习。

## 常见问题

**Q：输入 python 提示"不是内部或外部命令"？**
A：先**关掉终端重新开一个**再试——刚改过 PATH 的终端不会自动刷新。
还不行就试 `py --version`。两个都不行，多半是安装时没勾选 Add to PATH，
卸载 Python 重新安装，这次记得勾选。

**Q：实在装不上，能先学吗？**
A：可以临时用在线环境练习，打开 https://www.programiz.com/python-programming/online-compiler/
就能直接写代码运行。但还是建议尽快在本机装好，后面读写文件的练习需要本地环境。

**Q：要不要学 Python 2？**
A：不要。Python 2 已经在 2020 年停止维护，现在学的都是 Python 3。
