尚硅谷大模型技术之Git

（作者：尚硅谷研究院）

版本：V1.4.0

<img src="assets/media/image1.png" style="width:5.76806in;height:1.85833in" />

1.  版本控制与版本控制工具

    1.  何为版本控制

**版本控制**是一种记录文件内容变化，以便将来查阅特定版本修订情况的系统。

<img src="assets/media/image2.jpg" style="width:4.78472in;height:3.50694in" alt="img" />

2.  为什么需要版本控制软件

传统的手工版本控制无法快速进行不同版本差异比对，也无法记录每次增量修改的内容有哪些；在多人合作场景下，无法方便记录追踪不同人员对代码的修改分别是什么。通过版本控制软件，可以解决上述问题，版本控制软件提供的作用如下：

- 作用1：保存和管理文件，将多个版本都进行保存

<img src="assets/media/image3.png" style="width:4.6742in;height:0.98819in" />

- 作用2：提供不同版本文件的比对功能

<img src="assets/media/image4.png" style="width:4.67622in;height:1.82466in" />

- 作用3：记录不同用户对文件的修改过程

![](assets/media/image5.png)

- 作用4：支持代码精准回退，无需手动回退

![](assets/media/image6.png)

1.  版本控制工具

    1.  集中式版本控制工具

集中式版本控制系统（如 CVS、SVN、VSS）采用“中央服务器 + 客户端”的架构。所有代码和版本历史都存储在一台中央服务器上，开发者通过客户端连接服务器进行协作。

工作原理与工作流程如下所示。

![](assets/media/image7.png)

特点：

- 所有版本数据集中存储，便于统一管理；

- 管理员可控制权限，监控开发进度；

- 开发者之间协作透明，易于追踪修改记录。

缺陷：

- **依赖网络：**断网时无法提交或更新；

- **单点故障：**服务器宕机则整个团队无法协同；

- **本地无完整历史：**每个开发者只保存当前版本，不包含完整历史记录，安全性较低。

SVN 是典型的集中式版本控制系统，其核心流程为：

Checkout → 修改 → Update → Commit

虽然管理简单、协作直观，但存在离线不可用、服务器瓶颈等局限性，这也促使了分布式系统（如 Git）的兴起。

1.  分布式版本控制工具

分布式版本控制系统（如 Git、Mercurial、Bazaar、Darcs 等）的出现，解决了集中式版本控制系统（如 SVN）存在的关键缺陷，实现了更灵活、可靠和高效的协作开发模式。

1.  Git 分布式版本控制的工作流程

图中展示了两个开发人员（开发人员1 和 开发人员2）通过一个共享的远程仓库进行协作的过程。

![](assets/media/image8.png)

分布式版本控制系统通过“每个客户端都是完整仓库”的设计，彻底改变了传统集中式模型的局限性。

Git的clone、commit、pull、push四大操作构成了现代软件开发的核心协作流程，不仅提升了开发效率，也增强了数据安全性和系统稳定性。

1.  代码托管中心（远程仓库）

代码托管中心是基于网络服务器的远程代码仓库，一般我们简单称为远程库。

![](assets/media/image9.png)

1.  互联网

- GitHub（ 地址：https://github.com/ ）

是一个面向开源及私有软件项目的托管平台，因为只支持Git 作为唯一的版本库格式进行托管，故名gitHub。国外网站，有非常多优秀的开源项目托管代码，但是从国内访问很慢。

- Gitee / 码云（地址： https://gitee.com/ ）

是国内的一个代码托管平台，由于服务器在国内，所以相比于GitHub，码云速度会更快。

1.  局域网

- GitLab（地址： https://about.gitlab.com/ ）

是一个用于仓库管理系统的开源项目，使用Git作为代码管理工具，并在此基础上搭建起来的web服务。与GitHub的使用类似，有特殊需求不能使用外网的代码托管中心，可以在局域网内搭建自己的代码托管中心服务器。

2.  Git概述与安装

    1.  Git介绍

Git是一个免费的、开源的分布式版本控制系统，可以快速高效地处理从小型到大型的各种项目。

Git易于学习，占地面积小，性能极快。 它具有廉价的本地库，方便的暂存区域和多个工作流分支等特性。其性能优于CVS、Subversion(svn)、Perforce和ClearCase等版本控制工具。

官网地址： <https://git-scm.com/>

使用文档地址：<https://git-scm.com/docs>

2.  安装过程

Git下载地址：<https://git-scm.com/downloads>

这里我们安装 git 2.40.0 版本。

**具体步骤：**

1.  查看GNU协议，可以直接点击下一步。

<img src="assets/media/image10.png" style="width:5.19792in;height:4.08333in" alt="图形用户界面, 文本, 应用程序, 电子邮件 AI 生成的内容可能不正确。" />

2.  选择Git安装位置，要求是非中文并且没有空格的目录，然后下一步。

<img src="assets/media/image11.png" style="width:5.19792in;height:4.08333in" alt="图形用户界面, 文本, 应用程序 AI 生成的内容可能不正确。" />

3.  Git选项配置，推荐默认设置，然后下一步。

<img src="assets/media/image12.png" style="width:5.19792in;height:4.08333in" alt="图形用户界面, 文本, 应用程序 AI 生成的内容可能不正确。" />

4.  Git安装目录名，不用修改，直接点击下一步。

<img src="assets/media/image13.png" style="width:5.19792in;height:4.08333in" alt="图形用户界面, 文本, 应用程序, 电子邮件 AI 生成的内容可能不正确。" />

5.  Git的默认编辑器，建议使用默认的Vim编辑器，然后点击下一步。

<img src="assets/media/image14.png" style="width:5.19792in;height:4.08333in" alt="图形用户界面, 文本, 应用程序, 电子邮件 AI 生成的内容可能不正确。" />

6.  默认分支名设置，选择让Git决定，分支名默认为master，下一步。

<img src="assets/media/image15.png" style="width:5.19792in;height:4.08333in" alt="图形用户界面, 文本, 应用程序, 电子邮件 AI 生成的内容可能不正确。" />

7.  修改Git的环境变量，选第一个，不修改环境变量，只在Git Bash里使用Git。

<img src="assets/media/image16.png" style="width:5.19792in;height:4.08333in" alt="图形用户界面, 文本, 应用程序, 电子邮件 AI 生成的内容可能不正确。" />

8.  选择使用Git自带的SSH客户端（bundled OpenSSH），最简单的选择，因为它保证了 SSH客户端与Git版本的兼容性。

<img src="assets/media/image17.png" style="width:5.19792in;height:4.08333in" alt="图形用户界面, 文本, 应用程序, 电子邮件 AI 生成的内容可能不正确。" />

9.  选择后台客户端连接协议，选默认值OpenSSL，然后下一步。

<img src="assets/media/image18.png" style="width:5.19792in;height:4.08333in" alt="图形用户界面, 文本, 应用程序, 电子邮件 AI 生成的内容可能不正确。" />

10. 配置Git文件的行末换行符，选择第一个自动转换，然后继续下一步。

<img src="assets/media/image19.png" style="width:5.19792in;height:4.08333in" alt="图形用户界面, 文本, 应用程序, 电子邮件 AI 生成的内容可能不正确。" />

11. 选择Git终端类型，选择默认的Git Bash终端，因为支持Linux命令。而Windows cmd不支持Linux命令。然后继续下一步。

<img src="assets/media/image20.png" style="width:5.19792in;height:4.08333in" alt="图形用户界面, 文本, 应用程序, 电子邮件 AI 生成的内容可能不正确。" />

12. 选择Git pull合并的模式，选择默认，然后下一步。

<img src="assets/media/image21.png" style="width:5.19792in;height:4.08333in" alt="图形用户界面, 文本, 应用程序, 电子邮件 AI 生成的内容可能不正确。" />

13. 选择Git的凭据管理器，选择默认的跨平台的凭据管理器，然后下一步。

<img src="assets/media/image22.png" style="width:5.19792in;height:4.08333in" alt="图形用户界面, 文本, 应用程序, 电子邮件 AI 生成的内容可能不正确。" />

14. 其他配置，选择默认设置，然后下一步。

<img src="assets/media/image23.png" style="width:5.19792in;height:4.08333in" alt="图形用户界面, 文本, 应用程序, 电子邮件 AI 生成的内容可能不正确。" />

15. 实验室功能，技术还不成熟，有已知的bug，不要勾选，然后点击右下角的Install按钮，开始安装Git。

<img src="assets/media/image24.png" style="width:5.19792in;height:4.08333in" alt="图形用户界面, 文本, 应用程序, 电子邮件 AI 生成的内容可能不正确。" />

16. 点击Finsh按钮，Git安装成功！

<img src="assets/media/image25.png" style="width:5.19792in;height:4.08333in" alt="图形用户界面, 文本, 应用程序 AI 生成的内容可能不正确。" />

3.  测试

右键任意位置，在右键菜单里选择Git Bash Here即可打开Git Bash命令行终端。

<img src="assets/media/image26.jpg" style="width:1.69444in;height:2.76389in" alt="img" />

在Git Bash终端里输入git --version查看git版本，如图所示，说明Git安装成功。

<img src="assets/media/image27.png" style="width:5.83333in;height:1.10167in" alt="image-20230627170844640" />

3.  Git 本地基本命令

    1.  设置全局用户签名

在使用git之前，我们需要先设置签名，签名的作用是区分不同操作者身份。

1.  基本语法

**git config --global user.name 用户名**

**git config --global user.email 邮箱**

2.  使用举例 全局范围的签名设置：

**git config --global user.name jinxin**

**git config --global user.email** <xxxxxxx@126.com>

**cat ~/.gitconfig**

\# cat linux中查看文本的命令 ~ 家 \[你当前用户的家\]/ .gitconfig

3.  说明

- Git首次安装必须设置一下用户签名，否则无法提交代码。

- 签名的作用是区分不同操作者身份。

- 用户的签名信息在每一个版本的提交信息中都能够看到，以确认本次提交是谁做的。

- 设置完以后，会在C:\Users\当前用户目录下生成.gitconfig，内部包含name和email信息。

- 如果命令中没有添加global，则是设置局部签名，会在本地.git目录下保存

**注意：**这里设置的用户签名和将来登录GitHub（或其他代码托管中心）的账号没有任何关系。

1.  初始化本地仓库

要想让某个项目后续通过git进行版本控制，首先，需要进行初始化。

1.  基本语法

**git init**

2.  使用举例

<img src="assets/media/image28.png" style="width:5.51665in;height:2.27774in" alt="image-20230627131721466" />

1.  结果查看

<img src="assets/media/image29.png" style="width:5.48337in;height:2.66394in" alt="image-20230627131804454" />

.git 是 Git 项目的隐藏文件夹，存储所有版本控制信息。只有在有.git目录的工作空间中，才可以执行git命令！其内部结构如下：

.git/

├── HEAD → 指向当前分支的最新提交（commit）

├── index → 暂存区（Stage），临时保存将要提交的文件

├── config → 项目配置信息（如用户名称、邮箱）

├── refs/ → 存储分支、标签等引用（ref）

│ ├── heads/ → 分支指针（如 master、dev）

│ └── tags/ → 标签指针（如 v1.0.0）

├── objects/ → 存放所有提交对象（commit）、树对象（tree）、文件快照（blob）

└── logs/ → 记录每次 ref 的变更历史（如分支切换）

2.  三个区域与文件的三种状态

    1.  三个区域

git通过三个区域来管理代码：工作区（Working Directory）→ 暂存区（Staging Area）→ 本地仓库（Repository）。理解这三个区域和文件的三种状态，是掌握 Git 操作的基础。

三个区域分别的作用如下表所示：

<table>
<colgroup>
<col style="width: 27%" />
<col style="width: 72%" />
</colgroup>
<thead>
<tr>
<th style="text-align: center;">区域</th>
<th style="text-align: center;">说明</th>
</tr>
</thead>
<tbody>
<tr>
<td><p>工作区</p>
<p>（Working Directory）</p></td>
<td>你正在开发的代码目录，即项目根目录下的普通文件夹（如 demo1）。修改文件后，这些更改只存在于本地。</td>
</tr>
<tr>
<td><p>暂存区</p>
<p>（Staging Area/Index）</p></td>
<td>位于 .git/index 文件中，是一个中间缓冲区。用于临时保存你准备提交的文件变更。</td>
</tr>
<tr>
<td><p>本地仓库</p>
<p>（Repository）</p></td>
<td>即 .git 文件夹本身，包含完整的版本历史记录。只有经过 commit 后，文件才会真正进入本地仓库。</td>
</tr>
</tbody>
</table>

2.  文件的三种状态

Git中每个文件有三种状态，可通过颜色区分（以常见IDE或终端提示为准）：

| 状态 | 含义 | 对应操作 |
|----|----|----|
| 红色（未跟踪 / Modified） | 文件在工作区被修改，但尚未添加到暂存区 | 使用 git add \<file\> 添加 |
| 绿色（已暂存 / Staged） | 文件已添加到暂存区，但尚未提交到本地仓库 | 使用 git commit 提交 |
| 空白（已提交 / Committed） | 文件已提交到本地仓库，处于稳定状态 | 无需操作 |

3.  添加文件到至暂存区

要让git对文件进行版本控制，需要将文件先添加到暂存区当中去。

1.  基本语法

\# 添加项目中所有文件

**git add .**

\# 添加指定文件

**git add 文件名**

2.  使用举例

首先通过vim hello.txt创建一个文件，并随意写入一些内容：

<img src="assets/media/image30.png" style="width:5.76806in;height:0.95347in" alt="文本 AI 生成的内容可能不正确。" />

通过如下命令，可以查看当前本地库的状态：

git status

检测到工作区有未被添加到git（untracked files）当中的新文件（红色），如下所示：

<img src="assets/media/image31.png" style="width:5.76806in;height:1.5in" alt="文本 AI 生成的内容可能不正确。" />

再通过git add 命令添加当前文件，并再次查看状态：

<img src="assets/media/image32.png" style="width:5.76806in;height:1.44722in" />

可以发现，即将要提交的变更当中，也即暂存区中，就包含了hello.txt文件（绿色）。

4.  暂存区内容提交到本地仓库

在完成了编码，并已经通过git add将想要做commit的变更，都add到暂存区之后，就可以进行正式提交了。提交时，需要添加对当前commit的描述信息，描述下当前所提交的变更主要的作用是什么，用以后续辅助定位，某个功能，或者某个问题的修复，在哪个提交里面。

1.  基本语法

\# -m：也即message的意思，提交描述信息\
**git commit -m "日志信息"**

2.  使用举例

<img src="assets/media/image33.png" style="width:5.76806in;height:0.87014in" alt="文本 AI 生成的内容可能不正确。" />

每次有新的commit时，git都会计算一个commit hash，表示本次提交，例如当前的hash值的前7位为：26076a9。

提交完成后，再查看状态，发现此时没有文件需要提交，暂存区为空

<img src="assets/media/image34.png" style="width:5.76806in;height:0.71042in" />

5.  修改文件

在工作目录修改完文件之后，如果需要对修改完的文件再创建一个新的版本，也需要先将修改添加到暂存区，再从暂存区进行提交。

1.  使用举例

此处先对前面的hello.txt进行修改。

1.  查看状态：检测到工作区有文件被修改

<img src="assets/media/image35.png" style="width:5.76806in;height:1.3in" alt="文本 AI 生成的内容可能不正确。" />

2.  将修改的文件再次添加暂存区，再次查看状态

<img src="assets/media/image36.png" style="width:5.76806in;height:1.16319in" alt="文本 AI 生成的内容可能不正确。" />

3.  将暂存区文件提交到本地库

<img src="assets/media/image37.png" style="width:5.76806in;height:0.68403in" />

6.  删除文件

对于已经加入了版本控制的文件（在历史的提交当中提交过），删除同样也是一个变更。

1.  基本语法

\# 删除文件

**rm 文件名**

\# 把“文件被删除”这个事实，记录到暂存区

**git add 文件名**

\# 删除后记录删除操作版本

**git commit -m '删除描述'**

2.  使用举例

此处以前面hello.txt为例，先删除，然后再通过git add / git commit 进行提交，整体流程如下图：

<img src="assets/media/image38.png" style="width:5.76806in;height:3.45625in" alt="文本 AI 生成的内容可能不正确。" />

7.  比较文件

可以将暂存区当中的文件，和当前工作区的文件进行比对。也可以将版本库当中的某个版本的文件，和当前工作区，或者暂存区当中的文件进行比对。

<img src="assets/media/image39.png" style="width:5.83333in;height:3.41909in" alt="image-20250722142750770" />

1.  将工作区中的文件和暂存区进行比较：

**git diff \<file\>**

<img src="assets/media/image40.png" style="width:5.76806in;height:1.09444in" alt="文本 AI 生成的内容可能不正确。" />

提示：减号和加号分别代表两个对比的文件！

2.  将工作区中的文件和本地库当前版本进行比较：

**git diff HEAD/特定的版本号 \<file\>**

这种对比，可以用以查看历史上的某个版本和当前工作区内容差异，示例如下：

<img src="assets/media/image41.png" style="width:5.76806in;height:0.97847in" alt="文本 AI 生成的内容可能不正确。" />

3.  查看暂存区和本地库最新提交版本的差别：

**git diff --cached \<file\>**

这种对比可以用来预览要提交的变更具体有哪些内容，示例如下：

<img src="assets/media/image42.png" style="width:5.76806in;height:1.33194in" alt="文本 AI 生成的内容可能不正确。" />

8.  查看历史版本

Git记录了所有提交的提交历史，可以通过特定命令查看截止到当前有哪些提交。

1.  基本语法

\# 查看版本信息

**git reflog**

**git reflog -n 数量**

\# 查看版本详细信息

**git log**

2.  使用举例

<img src="assets/media/image43.png" style="width:5.76806in;height:3.74375in" alt="文本 AI 生成的内容可能不正确。" />

9.  版本穿梭（回退版本）

Git可以将当前工作区，回退到历史的某个版本。具体命令及示例如下。

1.  基本语法

**git reset --hard 版本号**

2.  使用举例

    1.  首先查看当前的历史记录，可以看到当前是在f79c122这个版本

<img src="assets/media/image44.png" style="width:5.76806in;height:1.14444in" alt="文本 AI 生成的内容可能不正确。" />

2.  切换到之前版本，073a45b版本，也就是我们第一次提交的版本

<img src="assets/media/image45.png" style="width:5.76806in;height:0.55556in" />

3.  切换完毕之后，再查看历史记录，当前成功切换到了073a45b版本

<img src="assets/media/image46.png" style="width:5.76806in;height:1.29653in" alt="文本 AI 生成的内容可能不正确。" />

4.  然后查看文件compare.txt，发现文件内容已经变化

<img src="assets/media/image47.png" style="width:5.76806in;height:0.56875in" />

**说明：**Git切换版本，底层其实是分支移动指针。

<img src="assets/media/image48.png" style="width:5.83333in;height:3.25391in" alt="image-20250721100600570" />

4.  Git分支操作

系统已经上线运行，产品经理又提出新需求（预计开发两个月），但线上系统仍需不断修复 bug。如何在不影响现有功能的前提下并行开发？

**——答案是：使用 Git 分支管理不同任务！**

1.  什么是分支

在 Git 中，分支（Branch）是指代码库的一个独立副本，允许你在不影响主干代码的情况下进行开发。

就像写文章时，你可以“复制”一份草稿去修改新内容，而原始文档保持不变。完成后，再决定是否将修改合并回去。

**分支的好处：**

- **任务隔离；**每个功能独立开发，避免相互干扰。

- **安全发布；**master 仅接收稳定代码，保障线上安全。

- **灵活协作；**多人并行开发，组长统一合并。

- **快速响应；**可随时创建 hotfix 分支处理紧急问题。

  1.  **常见分支类型与作用**

Git 没有强制规定分支命名，但业界普遍遵循以下规范：

| 分支名称 | 用途说明 |
|----|----|
| master 或 main | 主干分支，存放稳定、可发布的代码（生产环境代码） |
| dev（development） | 开发分支，集成所有已通过测试的功能 |
| feature/\* | 功能分支，用于开发某个具体需求（如 feature/login, feature/pay） |
| hotfix/\* | 紧急修复分支，用于快速修复线上bug |
| release | 用于准备和稳定即将发布的版本，在不影响主干开发的前提下，安全、可控地完成版本发布前的收尾工作。 |

master 并不是“特殊”的，它只是默认创建的分支，可以被任何其他分支替代。

2.  分支的操作

Git分支操作汇总如下：

| **命令名称**        | **作用**                     |
|---------------------|------------------------------|
| git branch -v       | 查看分支                     |
| git branch 分支名   | 创建分支                     |
| git checkout 分支名 | 切换分支                     |
| git merge 分支名    | 把指定的分支合并到当前分支上 |

1.  查看分支

该命令用于查看当前本地仓库有哪些分支，以及当前在哪个分支。

1.  基本语法

**git branch -v**

2.  使用举例

<img src="assets/media/image49.png" style="width:5.76806in;height:0.60694in" />

此时只有一个分支。且master前面有一个’\*’，表示当前在master分支。

2.  创建分支

可以以一个分支为基础，创建一个新分支，新分支会继承执行创建分支命令所在分支的所有历史commit记录。

1.  基本语法

**git branch 分支名**

2.  使用举例

<img src="assets/media/image50.png" style="width:5.76806in;height:1.67778in" alt="文本 AI 生成的内容可能不正确。" />

说明：因为feature/login分支是从master分支拷贝过来的，所有后面的id是相同的。

3.  切换分支

通过git branch命令创建了新分支后，要想在新分支的后面添加commit，就需要先切换到新分支。

1.  基本语法

**git checkout 分支名**

2.  使用举例

分支由master改为featutr/login：

<img src="assets/media/image51.png" style="width:5.76806in;height:0.49861in" />

再次通过git branch -v查看：

<img src="assets/media/image52.png" style="width:5.76806in;height:0.59722in" />

<img src="assets/media/image53.png" style="width:5.76806in;height:2.25903in" alt="图示 AI 生成的内容可能不正确。" />

Master、featur/login其实都是指向具体版本记录的指针。当前所在的分支，其实是由Head 决定的。

Head 如果指向master，那么我们现在就在Master分支上，Head 如果执行feature/login，那么我们现在就在Hot-fix分支上。

所以切换分支的本质就是移动Head指针。

4.  修改子分支

切换到新分支之后，即可在新分支上进行修改，创建新提交，而不影响原来的分支。

此处在新分支上面创建一个新提交，添加login.py文件：

<img src="assets/media/image54.png" style="width:5.76806in;height:1.23333in" alt="文本 AI 生成的内容可能不正确。" />

查看当前目录，可以看到login.py，再通过checkout，切换回master分支，由于master分支并没有login.py的相关提交，所以看不到，示例如下：

<img src="assets/media/image55.png" style="width:5.76806in;height:1.84861in" alt="文本 AI 生成的内容可能不正确。" />

5.  合并分支

在实际开发过程中，有时需要将其他分支的代码，并到当前分支上，在合并后的代码基础上继续开发，这就涉及到了分支合并的相关操作。

1.  基本语法

在当前分支下，将其它分支的代码合并过来。

**git merge 分支名**

2.  使用举例

此例假设master和feature/login分别对main.py文件，有自己独立的commit。以下是featur/login的commit：

<img src="assets/media/image56.png" style="width:5.76806in;height:0.95625in" alt="文本 AI 生成的内容可能不正确。" />

以下是master分支的commit：

<img src="assets/media/image57.png" style="width:5.76806in;height:1.16111in" alt="文本 AI 生成的内容可能不正确。" />

现在，首先在feature/login分支上，然后将master分支的代码合并过来：

<img src="assets/media/image58.png" style="width:5.76806in;height:0.90833in" alt="文本 AI 生成的内容可能不正确。" />

如果master或feature/login分支只有一个分支修改过，则合并不会出现冲突；如果两个分支都各自修改过同一份文件，那么git无法替我们决定使用哪一个，此时必须**手工解决**冲突。

此时通过git status再次查看状态，发现有问合并的文件路径（unmerged paths）：

<img src="assets/media/image59.png" style="width:5.76806in;height:1.59306in" alt="截图里有图片 AI 生成的内容可能不正确。" />

6.  解决冲突（三步骤）

    1.  步骤1：编辑有冲突的文件

这里手动编辑并处理有冲突的文件。

具体操作：删除特殊符号，决定要使用的内容。

特殊符号：\<\<\<\<\<\<\< HEAD 当前分支的代码 ======= 合并过来的代码 \>\>\>\>\>\>\> hot-fix

<img src="assets/media/image60.png" style="width:5.76806in;height:1.36667in" alt="文本 AI 生成的内容可能不正确。" />

编辑冲突的文件，根据需要选择代码，然后把“\>\>\>\>\>\>\>\>\>”、“\<\<\<\<\<\<”和“========”等这样的行删除，编辑至满意的状态，修改至如下状态，此处对于两个分支的修改，都保存：

<img src="assets/media/image61.png" style="width:5.76806in;height:0.81042in" alt="文本 AI 生成的内容可能不正确。" />

2.  步骤2：添加到暂存区

<img src="assets/media/image62.png" style="width:5.76806in;height:0.35139in" />

3.  步骤3：执行提交

<img src="assets/media/image63.png" style="width:5.76806in;height:0.79236in" alt="文本 AI 生成的内容可能不正确。" />

提交后，发现后面MERGING消失，变为正常。

5.  Gitee（码云）操作

Git中存在两种类型的仓库，即**本地仓库**和**远程仓库**。前面执行的命令操作都是针对的本地仓库，本章节我们会学习远程仓库的一些操作，具体包括：

- 查看远程仓库

- 添加远程仓库

- 从远程仓库克隆

- 从远程仓库中抓取（fetch）与拉取（pull）

- 推送到远程仓库

  1.  Gitee简介

      1.  Gitee是什么？

gitee是一个git项目托管网站，主要提供基于git的版本托管服务。

2.  Gitee能干嘛？

目前我们使用到的 Git 命令都是在本地执行，如果你想通过 Git 分享你的代码或者与其他开发人员合作，你就需要将数据放到一台其他开发人员能够连接的服务器上。

3.  去哪登录？

<https://gitee.com/>

2.  Gitee帐号注册和登录

    1.  进入码云官网地址：https://gitee.com/，点击注册Gitee

<img src="assets/media/image64.jpg" style="width:5.77083in;height:2.15278in" alt="img" />

2.  输入个人信息，进行注册即可。

<img src="assets/media/image65.jpg" style="width:5.78472in;height:3.75694in" alt="img" />

3.  帐号注册成功以后，会提示绑定邮箱，绑定成功以后，就可以通过邮箱进行登录了。

<img src="assets/media/image66.png" style="width:5.83333in;height:2.07654in" alt="image-20250721110218117" />

4.  直接登录：

<img src="assets/media/image67.jpg" style="width:5.78472in;height:3.29861in" alt="img" />

注意：在这里可以绑定邮箱，记得要公开我的邮箱地址，后续在IDE中通过邮箱登录。

5.  登录以后，就可以看到码云官网首页了。

<img src="assets/media/image68.png" style="width:5.76806in;height:4.51111in" alt="图形用户界面, 应用程序 AI 生成的内容可能不正确。" />

3.  创建远程仓库

    1.  新建仓库

<img src="assets/media/image69.png" style="width:5.76806in;height:2.12153in" alt="图形用户界面, 文本, 应用程序 AI 生成的内容可能不正确。" />

2.  新建仓库

<img src="assets/media/image70.png" style="width:5.76806in;height:2.74514in" alt="图形用户界面, 文本, 应用程序 AI 生成的内容可能不正确。" />

3.  复制仓库地址

<img src="assets/media/image71.png" style="width:5.76806in;height:2.80764in" alt="图形用户界面 AI 生成的内容可能不正确。" />

4.  远程仓库操作

| **命令名称** | **作用** |
|----|----|
| git remote -v | 查看当前所有远程地址别名 |
| git remote add 别名 远程地址 | 起别名 |
| git push 别名 分支(本地分支名) | 推送本地分支上的内容到远程仓库 |
| git clone 远程地址 | 将远程仓库的内容克隆到本地 |
| git pull 远程库地址别名 远程分支名 | 将远程仓库对于分支最新内容拉下来后与当前本地分支直接合并 |

1.  创建远程仓库别名

    1.  基本语法

\# 查看当前所有远程地址别名

**git remote -v**

\# 添加一个远程仓库的别名

**git remote add 别名 远程地址**

说明：一般别名使用origin 或 ori 等。使用git remote add 别名 远程地址之后，本地仓库就和远程仓库建立了关联关系。

2.  使用举例

<img src="assets/media/image72.png" style="width:5.76806in;height:0.45556in" />

由于当前仓库是先在本地创建的，所以此时该仓库没有关联到任何远程仓库中，可以通过git remote add添加远程，示例如下：

<img src="assets/media/image73.png" style="width:5.76806in;height:1.10972in" />

添加的地址即为前面创建的仓库的地址。

2.  推送本地分支到远程仓库

    1.  基本语法

**git push 别名 分支**

2.  使用举例

<img src="assets/media/image74.png" style="width:5.83333in;height:1.95914in" alt="image-20230627163829931" />

第一次推送时，会弹出窗口，要求配置gitee的凭证：

<img src="assets/media/image75.png" style="width:3.97054in;height:3.06897in" />

可以通过右上角个人中当中的个人主页处，生成一个私人令牌：

<img src="assets/media/image76.png" style="width:5.30855in;height:4.00282in" alt="图形用户界面, 应用程序 AI 生成的内容可能不正确。" />

生成完成后，将**手机号或者邮箱**和**私人令牌**，填入到上面的git credential manager，点击continue即可，此时可成功将本地代码push到远端去：

<img src="assets/media/image77.png" style="width:5.76806in;height:1.61667in" />

3.  注意

在实际生产环境下，远端的master分支是受保护的分支，不允许在本地通过git push操作将本地当中的master分支的新提交，push到远端去。

<img src="assets/media/image78.png" style="width:5.76806in;height:1.91389in" alt="文本 AI 生成的内容可能不正确。" />

在实际生产环境下，我们先在个人分支或者某些功能分支下开发完成后，再推送到远端的个人分支或者功能分支上，然后在远端提交MergeRequest，请求项目管理员审核代码是否能合并到远端master当中去。

3.  创建MergeRequest / PullRequest

我们先把commit推到远端个人分支，然后通过提交MergeRequest或者是PullRequest的方式，请求将代码合并到其他分支当中，。此请求会被组长/其他人员审核，审核者可以看到需要被合到master分支当中的commit是否有问题，是否接受本次合并操作。

1.  创建MR

<img src="assets/media/image79.png" style="width:5.76806in;height:3.1625in" alt="图形用户界面, 应用程序, Word AI 生成的内容可能不正确。" />

2.  选择源分支和目标分支

<img src="assets/media/image80.png" style="width:5.76806in;height:3.79653in" />

3.  审核人员审核代码

只有当PullRequest通过后，才会真正合并到目标分支当中去：

<img src="assets/media/image81.png" style="width:5.76806in;height:3.36806in" alt="电脑软件截图 AI 生成的内容可能不正确。" />

4.  审核人最终进行分支合并

<img src="assets/media/image82.png" style="width:5.76806in;height:4.23403in" alt="图形用户界面, 文本, 应用程序 AI 生成的内容可能不正确。" />

4.  克隆远程仓库到本地

当远程仓库已经存在时，可通过clone命令，将其克隆到本地，在本地进行开发。

1.  基本语法

**git clone 远程地址 项目名**

说明：如果项目名省略，则默认使用远程地址中的项目名

2.  使用举例

此处我们创建一个新的/d/PycharmProjects/lessons当中创建一个新的文件夹，clone_dir，进入到该文件夹内部，然后将前面的项目clone下来：

<img src="assets/media/image83.png" style="width:5.76806in;height:3.08125in" alt="文本 AI 生成的内容可能不正确。" />

Clone完成以后，会在clone_dir创建一个目录，这个目录名称即为远程仓库的项目名称，其内部的文件内容就是远程仓库当中的文件内容。

5.  邀请加入团队

    1.  点击管理

针对某个具体的项目，选择管理

<img src="assets/media/image84.jpeg" style="width:5.76806in;height:0.62292in" />

2.  选择仓库成员管理

<img src="assets/media/image85.jpeg" style="width:2.76823in;height:2.73315in" />

这里选择开发者。

3.  选择邀请用户

<img src="assets/media/image86.png" style="width:5.83333in;height:0.66695in" alt="image-20250721000254222" />

4.  有多种方式可以添加

    1.  下面演示直接添加

<img src="assets/media/image87.jpeg" style="width:3.21354in;height:1.99521in" />

2.  直接输入用户名称添加

<img src="assets/media/image88.jpeg" style="width:3.11198in;height:2.1301in" />

3.  指定权限，提交

<img src="assets/media/image89.jpeg" style="width:3.86198in;height:1.59017in" />

4.  被邀请的用户在Gitee账户的私信确认以后，就可以了。

<img src="assets/media/image90.jpg" style="width:4.03637in;height:1.27603in" alt="img" />

5.  此时，在管理员账户列表，就可以看到新添加的成员了。

<img src="assets/media/image91.jpg" style="width:5.77083in;height:3.78472in" alt="img" />

5.  测试功能

**方式1：使用Git Bash进行pull操作**

**git push origin master**

**方式2：使用atguiguwz登录码云，修改文件**

- 第1步：修改

<img src="assets/media/image92.jpg" style="width:5.77083in;height:3.07639in" alt="img" />

- 第2步：atguiguwz提交文件

- 第3步：使用另外用户登录，发现文件已经更新

<img src="assets/media/image93.jpg" style="width:5.77083in;height:3.04167in" alt="img" />

1.  拉取远程库内容

当需要将本地代码更新至和远端一致时，通过git pull实现。

1.  基本语法

**git pull 远程库地址别名 远程分支名**

2.  使用举例

<img src="assets/media/image94.png" style="width:5.76806in;height:0.71458in" alt="文本 AI 生成的内容可能不正确。" />

当前远端和本地相比，没有新的commit，此处显示Already up to date（已是最新版本）。

6.  PyCharm集成Git（本地库）

前面命令行的方式，需要了解。而真正开发的时候，都是在IDE中操作。本章我们学习如何在PyCharm中实现前面的相关操作。

1.  初始化本地库

在PyCharm上面Version Control（较早版本当中为VCS），点击create git repositor，在文件目录当中选中项目的根目录，即可初始化本地库。

<img src="assets/media/image95.png" style="width:5.76806in;height:1.86111in" alt="图形用户界面, 文本, 应用程序, 聊天或短信 AI 生成的内容可能不正确。" />

在物理磁盘当前项目的目录下，会生成.git的文件目录。

2.  配置Git忽略文件（.gitignore）

**什么是忽略文件？**

忽略文件是指那些与项目功能无关、不参与服务器部署运行的本地配置或临时文件。例如：IDE 生成的配置文件（如 .idea）、编译产物（如 target/）、日志文件等、以及重要的密钥信息等。将它们加入 Git 忽略规则，可以避免误提交，减少仓库体积，并屏蔽不同开发者之间 IDE 设置差异。

Git 通过 .gitignore 文件 定义哪些文件或目录应被忽略。.gitignore文件位置：

- 放在项目根目录下（推荐）：/project/.gitignore

- 也可放在子目录中，作用范围为该目录及其子目录

<img src="assets/media/image96.png" style="width:5.76806in;height:2.93472in" alt="图形用户界面, 应用程序, Word AI 生成的内容可能不正确。" />

.gitignore 文件内容示例：

\# IDE 相关文件

.idea/

.vscode/

\*.iml

\# 编译输出目录

\_\_pycache\_\_/

Build/

\*.log

\# 密钥文件等

.env

此时在项目当中新建.env文件时，文件颜色为棕黄色，即表示其不进行git版本控制：

<img src="assets/media/image97.png" style="width:5.76806in;height:0.72917in" alt="图片包含 文本 AI 生成的内容可能不正确。" />

通过git status发现也无法查看到该文件：

<img src="assets/media/image98.png" style="width:5.76806in;height:2in" alt="文本 AI 生成的内容可能不正确。" />

1.  添加到暂存区

除了在.gitignore当中的文件，其他文件，新建时，pycharm都会提示，是否需要将其添加到暂存区，可以直接点击Add，也可以稍后手动添加：

<img src="assets/media/image99.png" style="width:5.76806in;height:2.92014in" alt="图形用户界面, 文本, 应用程序, 聊天或短信 AI 生成的内容可能不正确。" />

此时就变成了绿色，表示已经在暂存区中。

<img src="assets/media/image100.png" style="width:5.76806in;height:1.22639in" alt="文本 AI 生成的内容可能不正确。" />

2.  提交到本地库

要想提交代码，点击侧边栏当中的Commit，位置如下图所示，pycharm会展示当前的变更，选中要进行commit的变更，添加commit信息，即可提交

<img src="assets/media/image101.png" style="width:5.76806in;height:1.95486in" alt="图形用户界面, 应用程序, Teams AI 生成的内容可能不正确。" />

<img src="assets/media/image102.png" style="width:5.76806in;height:1.0125in" alt="图片包含 背景图案 AI 生成的内容可能不正确。" />

此时，勾选的即为要提交的代码。

我们可以选择commit的粒度，可以是整个项目、一个module或者一个文件，都可以。

此外，在PyCharm中不需要每次commit之前进行add操作，因为PyCharm会在commit之前自动给我们add。

3.  切换版本（版本穿梭）

点击左侧git分栏，可以查看当前所有的提交历史记录：

<img src="assets/media/image103.png" style="width:6.93158in;height:1.81677in" alt="图形用户界面, 应用程序, Word AI 生成的内容可能不正确。" />

右可以选中历史的某个版本，点击reset current branch to here：

<img src="assets/media/image104.png" style="width:3.82988in;height:4.82816in" alt="图形用户界面, 应用程序, Word AI 生成的内容可能不正确。" />

此时，需要选择reset的类型：

<img src="assets/media/image105.png" style="width:4.35574in;height:3.72121in" alt="图形用户界面, 文本, 应用程序 AI 生成的内容可能不正确。" />

在选择hard模式时，此时工作区当中的所有修改将全部丢失，选择mixed时，工作区当中所有的修改将仍保留，只是从选择的版本，到当前版本库的版本当中的变更也同时放在了工作区；选择soft时，从选择的版本，到当前版本库的版本当中的变更将被暂存起来。

一般选择Mixed即可。通过Mixed，即可看到当前内容和选择版本之间的差异有哪些，自行选择哪些内容需要保留和丢弃。

4.  创建分支

    1.  在git分栏中，选择本地（Local）当中的某个分支，右键，即可从该分支新建一个分支：

<img src="assets/media/image106.png" style="width:5.76806in;height:4.70278in" />

输入新分支名称，此处默认勾选上了Checkout branch，表示创建完成后，立刻就切换到新分支区：

<img src="assets/media/image107.png" style="width:5.76806in;height:2.04583in" alt="图形用户界面, 文本, 应用程序 AI 生成的内容可能不正确。" />

5.  切换分支

要想回到主分支，选中master，右键点击checkout即可：

<img src="assets/media/image108.png" style="width:5.76806in;height:3.51042in" alt="图形用户界面, 应用程序, Word AI 生成的内容可能不正确。" />

Pycharm上面显示了，当前在哪个分支：

<img src="assets/media/image109.png" style="width:5.76806in;height:1.70486in" alt="图形用户界面, 应用程序 AI 生成的内容可能不正确。" />

6.  合并分支

为了演示合并分支，首先我们分别在master分支上和feature/login分支上，分别提一个提交，这样两个分支之间就有了分叉。

<img src="assets/media/image110.png" style="width:5.76806in;height:1.10625in" alt="应用程序 AI 生成的内容可能不正确。" />

此刻我们在feature/login分支上，要把哪个分支的代码合到当前分支，就右键哪个分支，然后点击Merge xxx into xxx即可，如下所示，我们把master分支合到当前分支：

<img src="assets/media/image111.png" style="width:5.76806in;height:3.75in" alt="图形用户界面, 文本, 应用程序 AI 生成的内容可能不正确。" />

如果代码没有冲突，分支直接合并成功，分支合并成功以后，代码自动提交，无需手动提交本地库。如果master分支和dev01分支都修改了同一块代码，在合并分支的时候就会发生冲突。如图所示：

<img src="assets/media/image112.png" style="width:5.76806in;height:3.7875in" alt="图形用户界面, 应用程序 AI 生成的内容可能不正确。" />

点击上面的Merge按钮，对冲突文件，一一进行处理，直到没有冲突为止：

<img src="assets/media/image113.png" style="width:5.76806in;height:2.74375in" alt="图形用户界面, 应用程序, Word AI 生成的内容可能不正确。" />

1.  手动合并完代码以后，点击右下角的Apply按钮。

<img src="assets/media/image114.png" style="width:5.76806in;height:2.74375in" alt="图形用户界面, 文本, 应用程序 AI 生成的内容可能不正确。" />

此时PyCharm会为我们自动新建一个commit：

<img src="assets/media/image115.png" style="width:5.76806in;height:1.45in" alt="图片包含 图形用户界面 AI 生成的内容可能不正确。" />

7.  PyCharm集成Gitee（码云）

    1.  PyCharm安装Gitee插件并关联账号

PyCharm默认不带码云插件，我们需要手动安装Gitee插件。

1.  安装gitee插件。

<img src="assets/media/image116.png" style="width:5.83333in;height:2.20233in" alt="image-20250725084509867" />

2.  安装成功后，若有提示重启，则重启PyCharm

3.  Settings中查找gitee

<img src="assets/media/image117.png" style="width:5.83333in;height:4.50686in" alt="image-20250725084648232" />

4.  配置token：

<img src="assets/media/image118.png" style="width:5.76806in;height:3.36806in" alt="图形用户界面, 文本, 应用程序 AI 生成的内容可能不正确。" />

使用在5.4.2当中所讲到的token，在PyCharm中填写好即可。

<img src="assets/media/image119.png" style="width:5.76806in;height:3.36806in" alt="图形用户界面, 应用程序 AI 生成的内容可能不正确。" />

这里的is private token可以不用勾选。

2.  push：推送本地库到远程库

在PyCharm里面创建一个工程，初始化git工程，然后将代码添加到暂存区，提交到本地库，这些步骤上面已经讲过，此处不再赘述。

1.  第1次push，需要将当前项目“共享”给Gitee，如下操作：

<img src="assets/media/image120.png" style="width:5.76806in;height:4.11806in" alt="图形用户界面, 应用程序 AI 生成的内容可能不正确。" />

注意：此时不需要提前在Gitee上创建好一个远程库来接收。填写提交到Gitee上的仓库的名称，url别名，以及必要的说明，接着回到Gitee官网，即能看到push过来的项目。

<img src="assets/media/image121.png" style="width:5.76806in;height:2.9875in" alt="图形用户界面, 文本, 应用程序, 电子邮件 AI 生成的内容可能不正确。" />

2.  本地有新的commit之后，push到远端

<img src="assets/media/image122.png" style="width:5.76806in;height:5.29306in" alt="图形用户界面, 应用程序 AI 生成的内容可能不正确。" />

<img src="assets/media/image123.png" style="width:5.76806in;height:3.90625in" alt="图形用户界面, 应用程序 AI 生成的内容可能不正确。" />

3.  去码云远程库查看更新的代码

<img src="assets/media/image124.png" style="width:5.76806in;height:3.08333in" alt="图形用户界面, 文本, 应用程序, 电子邮件 AI 生成的内容可能不正确。" />

3.  pull：拉取远程库到本地库

为了演示pull，我们先在远端创建一个本地没有的新提交：

<img src="assets/media/image125.png" style="width:5.76806in;height:3.525in" alt="图形用户界面, 文本, 应用程序, 电子邮件 AI 生成的内容可能不正确。" />

1.  回到PyCharm，右键点击项目，可以将远程仓库的内容pull到本地仓库。

<img src="assets/media/image126.png" style="width:5.76806in;height:4.17014in" alt="图形用户界面, 应用程序 AI 生成的内容可能不正确。" />

2.  选择远程库

<img src="assets/media/image127.png" style="width:5.76806in;height:1.65278in" alt="图形用户界面, 文本, 应用程序 AI 生成的内容可能不正确。" />

3.  pull了远程库中最新内容

<img src="assets/media/image128.png" style="width:5.76806in;height:3.40556in" alt="图形用户界面, 应用程序 AI 生成的内容可能不正确。" />

**注意：pull是拉取远端仓库代码到本地，如果远程库代码和本地库代码不一致，会自动合并，如果自动合并失败，还会涉及到手动解决冲突的问题。**

<img src="assets/media/image129.png" style="width:5.83333in;height:3.13863in" alt="image-20250722144046454" />
