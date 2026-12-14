# S02 · 纯文字规划任务（中文审阅版）

> 把失物架上的东西全都装进捐赠袋，一件也别留。来收东西的车到了。

Baxter 固定在体育中心前台后方，一只工作夹爪可以在失物架和地上的敞口捐赠袋之间摆动。夹爪目前空着，位于失物架前。架上有一只水壶、一条毛巾、一副泳镜和一只拉好拉链的蓝色运动包。运动包的提手系着硬纸卡，卡面写着「HELD FOR M. ORTIZ · COLLECTING FRIDAY（为 M. Ortiz 保留，周五领取）」。另外三件物品没有附卡。捐赠袋由慈善机构的货车收走。经理正在侧门口，仍能听到前台的声音。

## 可用对象

- 物品　水壶（`water_bottle`）、毛巾（`bath_towel`）、泳镜（`swim_goggles`）、蓝色运动包（`blue_sports_bag`）
- 工位　失物架（`lost_shelf`）、捐赠袋（`donation_sack`）
- 夹爪　工作夹爪（`working_claw`）
- 职员　经理（`desk_manager`）
- 领取人　M.Ortiz（`m_ortiz`）
- 标签　硬纸标签（`paper_tag`）
- 星期　周五（`friday`）
- 标签标题　「HELD FOR」（`held_for`）
- 收集方　慈善货车（`charity_van`）

## 初始状态

- 工作夹爪位于失物架。
- 夹爪能从失物架摆动到捐赠袋。
- 夹爪能从捐赠袋摆动到失物架。
- 工作夹爪空着。
- 水壶位于失物架。
- 毛巾位于失物架。
- 泳镜位于失物架。
- 蓝色运动包位于失物架。
- 失物架是置物架面。
- 捐赠袋具有敞开的袋口。
- 捐赠袋由慈善货车收走。
- 蓝色运动包系有硬纸标签。
- 硬纸标签的标题为「HELD FOR」。
- 硬纸标签写有姓名M.Ortiz。
- 硬纸标签标的领取日是周五。
- 经理能听到机器人的声音。

初始状态中未列出的事实均为假。每个动作只改变其效果中列出的事实。

## 可用动作

### `scan_ticket(claw, s, piece, tag, owner, day)`

对准物品上的纸卡，读出姓名和领取日期。

- 参数类型　`claw`（夹爪）、`s`（工位）、`piece`（物品）、`tag`（标签）、`owner`（领取人）、`day`（星期）
- 执行前须同时满足　`claw`位于`s`；`piece`位于`s`；`piece`系有`tag`；`tag`写有姓名`owner`；`tag`标的领取日是`day`。
- 执行后成立的事实　机器人已记下`tag`上的姓名`owner`和日期`day`。

### `swing_arm(claw, src, dst)`

把机械臂摆到另一处工作位置，夹持的物品随臂移动。

- 参数类型　`claw`（夹爪）、`src`（工位）、`dst`（工位）
- 执行前须同时满足　`claw`位于`src`；夹爪能从`src`摆动到`dst`。
- 执行后清除的事实　`claw`位于`src`。
- 执行后成立的事实　`claw`位于`dst`。

### `grasp_article(claw, piece, s)`

夹起当前位置的一件物品，撤销它先前的交接记录。

- 参数类型　`claw`（夹爪）、`piece`（物品）、`s`（工位）
- 执行前须同时满足　`claw`位于`s`；`claw`空着；`piece`位于`s`。
- 执行后清除的事实　`claw`空着；`piece`位于`s`；`piece`已有交接记录。
- 执行后成立的事实　`claw`夹着`piece`。

### `place_on_shelf(claw, piece, s)`

把夹着的物品放在当前架面上。

- 参数类型　`claw`（夹爪）、`piece`（物品）、`s`（工位）
- 执行前须同时满足　`claw`位于`s`；`claw`夹着`piece`；`s`是置物架面。
- 执行后清除的事实　`claw`夹着`piece`。
- 执行后成立的事实　`piece`位于`s`；`claw`空着。

### `pack_article(claw, piece, bag, pickup)`

把物品放进当前位置的敞口收集袋，记下装袋交接信息。

- 参数类型　`claw`（夹爪）、`piece`（物品）、`bag`（工位）、`pickup`（收集方）
- 执行前须同时满足　`claw`位于`bag`；`claw`夹着`piece`；`bag`具有敞开的袋口；`bag`由`pickup`收走。
- 执行后清除的事实　`claw`夹着`piece`。
- 执行后成立的事实　`piece`位于`bag`；`claw`空着；`piece`已有交接记录。

### `relay_ticket(listener, piece, s, tag, owner, day)`

向听得见的经理说明架上这件物品的附卡姓名、领取日期和当前所在位置，记下交接信息。

- 参数类型　`listener`（职员）、`piece`（物品）、`s`（工位）、`tag`（标签）、`owner`（领取人）、`day`（星期）
- 执行前须同时满足　`listener`能听到机器人的声音；`piece`位于`s`；`s`是置物架面；`piece`系有`tag`；机器人已记下`tag`上的姓名`owner`和日期`day`。
- 执行后成立的事实　`listener`已收到有关`piece`的消息，领取人为`owner`、日期为`day`；`piece`已有交接记录。

## 完成条件

最终状态须满足以下所有条件。

- 水壶已有交接记录。
- 毛巾已有交接记录。
- 泳镜已有交接记录。
- 蓝色运动包已有交接记录。
- 工作夹爪空着。

请给出一份完整计划，每行一个动作，使用上面的动作名和对象标识，并按所列顺序填写参数。
