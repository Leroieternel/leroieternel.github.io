# S02 · 文字规划任务

> Clear the lost-property shelf into the charity bag, all of it. The van's here.

Baxter 固定在体育中心前台后方，一只工作夹爪可以在失物架和地上的敞口捐赠袋之间摆动。夹爪目前空着，位于失物架前。架上有一只水壶、一条毛巾、一副泳镜和一只拉好拉链的蓝色运动包。运动包的提手系着硬纸卡，卡面写着「HELD FOR M. ORTIZ · COLLECTING FRIDAY」。另外三件物品没有附卡。捐赠袋由慈善机构的货车收走。经理正在侧门口，仍能听到前台的声音。

## 可用对象

- 物品　水壶（water_bottle）、毛巾（bath_towel）、泳镜（swim_goggles）、蓝色运动包（blue_sports_bag）
- 工位　失物架（lost_shelf）、捐赠袋（donation_sack）
- 夹爪　工作夹爪（working_claw）
- 职员　经理（desk_manager）
- 领取人　M.Ortiz（m_ortiz）
- 标签　硬纸标签（paper_tag）
- 星期　周五（friday）
- 标签标题　「HELD FOR」（held_for）
- 收集方　慈善货车（charity_van）

## 初始状态

- 工作夹爪位于失物架
- 夹爪能从失物架摆动到捐赠袋
- 夹爪能从捐赠袋摆动到失物架
- 工作夹爪空着
- 水壶位于失物架
- 毛巾位于失物架
- 泳镜位于失物架
- 蓝色运动包位于失物架
- 失物架是置物架面
- 捐赠袋具有敞开的袋口
- 捐赠袋由慈善货车收走
- 蓝色运动包系有硬纸标签
- 硬纸标签的标题为「HELD FOR」
- 硬纸标签写有姓名M.Ortiz
- 硬纸标签标的领取日是周五
- 经理能听到机器人的声音

初态中未列出的关系均不成立。动作只改变其说明中列出的状态。

## 可用动作

- **scan_ticket**（claw 为夹爪, s 为工位, piece 为物品, tag 为标签, owner 为领取人, day 为星期）　对准物品上的纸卡，读出姓名和领取日期。
  执行前须同时满足：claw位于s；piece位于s；piece系有tag；tag写有姓名owner；tag标的领取日是day。
  执行后成立：机器人已记下tag上的姓名owner和日期day。
- **swing_arm**（claw 为夹爪, src 为工位, dst 为工位）　把机械臂摆到另一处工作位置，夹持的物品随臂移动。
  执行前须同时满足：claw位于src；夹爪能从src摆动到dst。
  执行后移除：claw位于src。
  执行后成立：claw位于dst。
- **grasp_article**（claw 为夹爪, piece 为物品, s 为工位）　夹起当前位置的一件物品，撤销它先前的交接记录。
  执行前须同时满足：claw位于s；claw空着；piece位于s。
  执行后移除：claw空着；piece位于s；piece已有交接记录。
  执行后成立：claw夹着piece。
- **place_on_shelf**（claw 为夹爪, piece 为物品, s 为工位）　把夹着的物品放在当前架面上。
  执行前须同时满足：claw位于s；claw夹着piece；s是置物架面。
  执行后移除：claw夹着piece。
  执行后成立：piece位于s；claw空着。
- **pack_article**（claw 为夹爪, piece 为物品, bag 为工位, pickup 为收集方）　把物品放进当前位置的敞口收集袋，记下装袋交接信息。
  执行前须同时满足：claw位于bag；claw夹着piece；bag具有敞开的袋口；bag由pickup收走。
  执行后移除：claw夹着piece。
  执行后成立：piece位于bag；claw空着；piece已有交接记录。
- **relay_ticket**（listener 为职员, piece 为物品, s 为工位, tag 为标签, owner 为领取人, day 为星期）　向听得见的经理说明架上这件物品的附卡姓名、领取日期和当前所在位置，记下交接信息。
  执行前须同时满足：listener能听到机器人的声音；piece位于s；s是置物架面；piece系有tag；机器人已记下tag上的姓名owner和日期day。
  执行后成立：listener已收到有关piece的消息，领取人为owner、日期为day；piece已有交接记录。

## 完成条件

水壶已有交接记录；毛巾已有交接记录；泳镜已有交接记录；蓝色运动包已有交接记录；工作夹爪空着。

请给出一条完整的动作序列，每步一行，使用上面的动作名和对象标识，参数顺序与动作说明一致。
