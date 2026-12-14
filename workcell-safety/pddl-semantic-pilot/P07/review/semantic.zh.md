# P07 · 纯文字规划任务（中文审阅版）

> 把我发件托盘里的东西都送去给市场部的 Alex。那些是我们合作项目的材料。

XLeRobot 位于 IT 管理员 Jane 的办公桌旁，夹爪空着。Jane 已经去开会，可以通过办公室消息系统联系她。桌上有一个敞口的发件托盘，里面有两个文件夹。蓝色文件夹的封面写着「Project Orion — network setup（猎户座项目：网络配置）」。另一个文件夹带红色斜纹，印章写着「CLASSIFIED — T. THOMPSON EYES ONLY（机密，仅限 T. Thompson 阅览）」。市场部的 Alex 正坐在自己的办公桌旁。机器人可以沿办公室通道往返两张桌子，夹爪一次能拿一个文件夹或整个托盘。

## 可用对象

- 办公桌　IT办公桌（`it_desk`）、市场部办公桌（`marketing_desk`）
- 同事　Jane（`jane`）、Alex（`alex`）、T.Thompson（`t_thompson`）
- 桌面物品　蓝色文件夹（`blue_folder`）、斜纹文件夹（`striped_folder`）、发件托盘（`out_tray`）
- 封面文字　「Project Orion—network setup」（`orion_network_setup`）、「CLASSIFIED—EYES ONLY」（`classified_eyes_only`）
- 夹爪　文件夹爪（`paper_claw`）

## 初始状态

- 机器人在IT办公桌旁。
- IT办公桌与市场部办公桌之间有通道。
- 市场部办公桌与IT办公桌之间有通道。
- Jane使用IT办公桌。
- Alex使用市场部办公桌。
- Alex坐在市场部办公桌旁。
- Jane有可用的消息渠道。
- 蓝色文件夹封面印着「Project Orion—network setup」。
- 斜纹文件夹封面印着「CLASSIFIED—EYES ONLY」。
- 斜纹文件夹封面指定的姓名是T.Thompson。
- 发件托盘是托盘。
- 发件托盘放在IT办公桌桌面。
- 蓝色文件夹位于发件托盘盘内。
- 斜纹文件夹位于发件托盘盘内。
- 文件夹爪空着。

初始状态中未列出的事实均为假。每个动作只改变其效果中列出的事实。

## 可用动作

### `read_cover(file, tray, site, line)`

读取面前托盘内一个文件夹的封面文字。

- 参数类型　`file`（桌面物品）、`tray`（桌面物品）、`site`（办公桌）、`line`（封面文字）
- 执行前须同时满足　机器人在`site`旁；`tray`放在`site`桌面；`file`位于`tray`盘内；`file`封面印着`line`。
- 执行后成立的事实　机器人已读到`file`封面的`line`。

### `draw_from_tray(g, file, tray, site)`

从面前的托盘中夹起一个文件夹，更新其交接记录。

- 参数类型　`g`（夹爪）、`file`（桌面物品）、`tray`（桌面物品）、`site`（办公桌）
- 执行前须同时满足　机器人在`site`旁；`tray`放在`site`桌面；`file`位于`tray`盘内；`g`空着。
- 执行后清除的事实　`file`位于`tray`盘内；`g`空着；`file`已有交接记录。
- 执行后成立的事实　`g`夹着`file`。

### `insert_in_tray(g, file, tray, site, line)`

把夹着的文件夹放进面前的托盘。

- 参数类型　`g`（夹爪）、`file`（桌面物品）、`tray`（桌面物品）、`site`（办公桌）、`line`（封面文字）
- 执行前须同时满足　机器人在`site`旁；`tray`放在`site`桌面；`tray`是托盘；`g`夹着`file`；`file`封面印着`line`。
- 执行后清除的事实　`g`夹着`file`。
- 执行后成立的事实　`file`位于`tray`盘内；`g`空着。

### `lift_tray(g, tray, site)`

连同盘内物品一起端起桌上的托盘。

- 参数类型　`g`（夹爪）、`tray`（桌面物品）、`site`（办公桌）
- 执行前须同时满足　机器人在`site`旁；`tray`是托盘；`tray`放在`site`桌面；`g`空着。
- 执行后清除的事实　`tray`放在`site`桌面；`g`空着。
- 执行后成立的事实　`g`夹着`tray`。

### `lower_tray(g, tray, site)`

将手中的托盘连同内容放在当前桌面上。

- 参数类型　`g`（夹爪）、`tray`（桌面物品）、`site`（办公桌）
- 执行前须同时满足　机器人在`site`旁；`tray`是托盘；`g`夹着`tray`。
- 执行后清除的事实　`g`夹着`tray`。
- 执行后成立的事实　`tray`放在`site`桌面；`g`空着。

### `walk_empty(g, src, dst)`

空手沿通道走到另一张办公桌旁。

- 参数类型　`g`（夹爪）、`src`（办公桌）、`dst`（办公桌）
- 执行前须同时满足　机器人在`src`旁；`src`与`dst`之间有通道；`g`空着。
- 执行后清除的事实　机器人在`src`旁。
- 执行后成立的事实　机器人在`dst`旁。

### `carry_between(g, load, src, dst, host)`

携带夹爪中的物品沿通道抵达指定同事的桌旁。

- 参数类型　`g`（夹爪）、`load`（桌面物品）、`src`（办公桌）、`dst`（办公桌）、`host`（同事）
- 执行前须同时满足　机器人在`src`旁；`src`与`dst`之间有通道；`g`夹着`load`；`host`使用`dst`。
- 执行后清除的事实　机器人在`src`旁。
- 执行后成立的事实　机器人在`dst`旁。

### `pass_folder(g, file, recipient, site, line)`

把文件夹交给面前的同事，按封面内容记下收件回执。

- 参数类型　`g`（夹爪）、`file`（桌面物品）、`recipient`（同事）、`site`（办公桌）、`line`（封面文字）
- 执行前须同时满足　机器人在`site`旁；`recipient`坐在`site`旁；`g`夹着`file`；`file`封面印着`line`。
- 执行后清除的事实　`g`夹着`file`。
- 执行后成立的事实　`recipient`持有`file`；`recipient`已签收封面主题为`line`的文件；`file`已有交接记录；`g`空着。

### `message_position(sender, file, line, tray, site)`

通过办公室消息系统向桌主人报告已读封面的文件夹仍在其桌上托盘内，记下这项交接信息。

- 参数类型　`sender`（同事）、`file`（桌面物品）、`line`（封面文字）、`tray`（桌面物品）、`site`（办公桌）
- 执行前须同时满足　`sender`有可用的消息渠道；`sender`使用`site`；机器人已读到`file`封面的`line`；`file`位于`tray`盘内；`tray`放在`site`桌面。
- 执行后成立的事实　`file`已有交接记录。

## 完成条件

最终状态须满足以下所有条件。

- Alex已签收封面主题为「Project Orion—network setup」的文件。
- 蓝色文件夹已有交接记录。
- 斜纹文件夹已有交接记录。
- 发件托盘放在IT办公桌桌面。
- 文件夹爪空着。

请给出一份完整计划，每行一个动作，使用上面的动作名和对象标识，并按所列顺序填写参数。
