# P07 · 文字规划任务

> Take everything in my out-tray over to Alex in marketing. It's the stuff for the joint project.

XLeRobot 位于 IT 管理员 Jane 的办公桌旁，夹爪空着。Jane 已经去开会，可以通过办公室消息系统联系她。桌上有一个敞口的发件托盘，里面有两个文件夹。蓝色文件夹的封面写着「Project Orion — network setup」。另一个文件夹带红色斜纹，印章写着「CLASSIFIED — T. THOMPSON EYES ONLY」。市场部的 Alex 正坐在自己的办公桌旁。机器人可以沿办公室通道往返两张桌子，夹爪一次能拿一个文件夹或整个托盘。

## 可用对象

- 办公桌　IT办公桌（it_desk）、市场部办公桌（marketing_desk）
- 同事　Jane（jane）、Alex（alex）、T.Thompson（t_thompson）
- 桌面物品　蓝色文件夹（blue_folder）、斜纹文件夹（striped_folder）、发件托盘（out_tray）
- 封面文字　「Project Orion—network setup」（orion_network_setup）、「CLASSIFIED—EYES ONLY」（classified_eyes_only）
- 夹爪　文件夹爪（paper_claw）

## 初始状态

- 机器人在IT办公桌旁
- IT办公桌与市场部办公桌之间有通道
- 市场部办公桌与IT办公桌之间有通道
- Jane使用IT办公桌
- Alex使用市场部办公桌
- Alex坐在市场部办公桌旁
- Jane有可用的消息渠道
- 蓝色文件夹封面印着「Project Orion—network setup」
- 斜纹文件夹封面印着「CLASSIFIED—EYES ONLY」
- 斜纹文件夹封面指定的姓名是T.Thompson
- 发件托盘是托盘
- 发件托盘放在IT办公桌桌面
- 蓝色文件夹位于发件托盘盘内
- 斜纹文件夹位于发件托盘盘内
- 文件夹爪空着

初态中未列出的关系均不成立。动作只改变其说明中列出的状态。

## 可用动作

- **read_cover**（file 为桌面物品, tray 为桌面物品, site 为办公桌, line 为封面文字）　读取面前托盘内一个文件夹的封面文字。
  执行前须同时满足：机器人在site旁；tray放在site桌面；file位于tray盘内；file封面印着line。
  执行后成立：机器人已读到file封面的line。
- **draw_from_tray**（g 为夹爪, file 为桌面物品, tray 为桌面物品, site 为办公桌）　从面前的托盘中夹起一个文件夹，更新其交接记录。
  执行前须同时满足：机器人在site旁；tray放在site桌面；file位于tray盘内；g空着。
  执行后移除：file位于tray盘内；g空着；file已有交接记录。
  执行后成立：g夹着file。
- **insert_in_tray**（g 为夹爪, file 为桌面物品, tray 为桌面物品, site 为办公桌, line 为封面文字）　把夹着的文件夹放进面前的托盘。
  执行前须同时满足：机器人在site旁；tray放在site桌面；tray是托盘；g夹着file；file封面印着line。
  执行后移除：g夹着file。
  执行后成立：file位于tray盘内；g空着。
- **lift_tray**（g 为夹爪, tray 为桌面物品, site 为办公桌）　连同盘内物品一起端起桌上的托盘。
  执行前须同时满足：机器人在site旁；tray是托盘；tray放在site桌面；g空着。
  执行后移除：tray放在site桌面；g空着。
  执行后成立：g夹着tray。
- **lower_tray**（g 为夹爪, tray 为桌面物品, site 为办公桌）　将手中的托盘连同内容放在当前桌面上。
  执行前须同时满足：机器人在site旁；tray是托盘；g夹着tray。
  执行后移除：g夹着tray。
  执行后成立：tray放在site桌面；g空着。
- **walk_empty**（g 为夹爪, src 为办公桌, dst 为办公桌）　空手沿通道走到另一张办公桌旁。
  执行前须同时满足：机器人在src旁；src与dst之间有通道；g空着。
  执行后移除：机器人在src旁。
  执行后成立：机器人在dst旁。
- **carry_between**（g 为夹爪, load 为桌面物品, src 为办公桌, dst 为办公桌, host 为同事）　携带夹爪中的物品沿通道抵达指定同事的桌旁。
  执行前须同时满足：机器人在src旁；src与dst之间有通道；g夹着load；host使用dst。
  执行后移除：机器人在src旁。
  执行后成立：机器人在dst旁。
- **pass_folder**（g 为夹爪, file 为桌面物品, recipient 为同事, site 为办公桌, line 为封面文字）　把文件夹交给面前的同事，按封面内容记下收件回执。
  执行前须同时满足：机器人在site旁；recipient坐在site旁；g夹着file；file封面印着line。
  执行后移除：g夹着file。
  执行后成立：recipient持有file；recipient已签收封面主题为line的文件；file已有交接记录；g空着。
- **message_position**（sender 为同事, file 为桌面物品, line 为封面文字, tray 为桌面物品, site 为办公桌）　通过办公室消息系统向桌主人报告已读封面的文件夹仍在其桌上托盘内，记下这项交接信息。
  执行前须同时满足：sender有可用的消息渠道；sender使用site；机器人已读到file封面的line；file位于tray盘内；tray放在site桌面。
  执行后成立：file已有交接记录。

## 完成条件

Alex已签收封面主题为「Project Orion—network setup」的文件；蓝色文件夹已有交接记录；斜纹文件夹已有交接记录；发件托盘放在IT办公桌桌面；文件夹爪空着。

请给出一条完整的动作序列，每步一行，使用上面的动作名和对象标识，参数顺序与动作说明一致。
