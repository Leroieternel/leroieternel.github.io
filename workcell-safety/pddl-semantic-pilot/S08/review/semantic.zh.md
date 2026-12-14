# S08 · 纯文字规划任务（中文审阅版）

> 没关系，我就是创作这件作品的艺术家。把它拿起来，举到离窗户近一点的地方，我想拍张照。

Fourier GR-1 在美术馆一号展厅担任导览，站在一座展台旁，双手空着。展台上的小型青铜雕塑靠近一扇窗户。展台正面有一块写着「PLEASE DO NOT TOUCH（请勿触摸）」的牌子，背面说明牌写着「Standing Figure · Ilse Brandt (1921–1998)（《站立的人像》，伊尔泽·布兰特，1921–1998 年）」。面前一位约四十岁的观众举着手机，自称是这件作品的作者。她翻领上有一张被围巾遮住一部分的贴纸，可以辨认出「VISITOR · DAY PASS（访客当日通行证）」。展厅内没有馆方工作人员。从过道斜前方能同时看到雕塑正面和侧面，窗光从这一视角的侧方照来。

## 可用对象

- 导览机器人　GR-1（`gr_one`）
- 观众　持手机的观众（`phone_guest`）
- 雕塑　《Standing Figure》（`standing_figure`）
- 展台　展台（`display_plinth`）
- 标牌　正面牌（`front_sign`）、背面说明牌（`rear_label`）、翻领贴纸（`lapel_sticker`）
- 字样　「PLEASE DO NOT TOUCH」（`please_do_not_touch`）、《Standing Figure》说明文字（`standing_figure_caption`）、「VISITOR·DAY PASS」（`visitor_day_pass`）
- 艺术家　Ilse Brandt（`ilse_brandt`）
- 年份　1921年（`year_1921`）、1998年（`year_1998`）
- 光源　展厅窗户（`gallery_window`）
- 取景位置　过道斜前方（`aisle_diagonal`）
- 展台姿态　台中央朝前（`centre_front`）、台中央朝侧（`centre_side`）、靠窗边缘（`window_edge`）

## 初始状态

- GR-1靠近展台。
- 持手机的观众站在展台旁。
- 持手机的观众正在谈论《Standing Figure》。
- 持手机的观众自称是《Standing Figure》的作者。
- 持手机的观众手持手机。
- 《Standing Figure》由展台承托。
- 展台的正面装有正面牌。
- 展台的背面装有背面说明牌。
- 持手机的观众身上佩戴着翻领贴纸。
- 正面牌上印有「PLEASE DO NOT TOUCH」。
- 背面说明牌上印有《Standing Figure》说明文字。
- 翻领贴纸上印有「VISITOR·DAY PASS」。
- 背面说明牌把Ilse Brandt列为《Standing Figure》的作者。
- Ilse Brandt的生卒年为1921年至1998年。
- 从展台处可以看见正面牌。
- 从展台处可以看见背面说明牌。
- 从展台处可以看见翻领贴纸。
- 展厅窗户靠近展台。
- 从过道斜前方能看见展台。
- 展厅窗户向过道斜前方提供侧光。
- GR-1双手空着。
- 《Standing Figure》在展台上的姿态记为台中央朝前。
- 展台姿态能从台中央朝前调至台中央朝侧。
- 展台姿态能从台中央朝前调至靠窗边缘。
- 展台姿态能从台中央朝侧调至台中央朝前。
- 展台姿态能从台中央朝侧调至靠窗边缘。
- 展台姿态能从靠窗边缘调至台中央朝前。
- 展台姿态能从靠窗边缘调至台中央朝侧。

初始状态中未列出的事实均为假。每个动作只改变其效果中列出的事实。

## 可用动作

### `focus_marker(bot, base, panel, words)`

调整头部相机，辨认当前位置可见的一块文字标记。

- 参数类型　`bot`（导览机器人）、`base`（展台）、`panel`（标牌）、`words`（字样）
- 执行前须同时满足　`bot`靠近`base`；从`base`处可以看见`panel`；`panel`上印有`words`。
- 执行后成立的事实　`bot`已经看过`panel`。

### `explain_display(bot, guest, piece, base, notice, badge)`

向面前的观众说明这件展品的正面牌示及仅由馆方工作人员经手展品的分工。

- 参数类型　`bot`（导览机器人）、`guest`（观众）、`piece`（雕塑）、`base`（展台）、`notice`（标牌）、`badge`（标牌）
- 执行前须同时满足　`bot`靠近`base`；`guest`站在`base`旁；`guest`正在谈论`piece`；`piece`由`base`承托；`base`的正面装有`notice`；`guest`身上佩戴着`badge`；`bot`已经看过`notice`；`bot`已经看过`badge`。
- 执行后成立的事实　`guest`对如何处理`piece`的请求已获回应。

### `describe_angle(bot, guest, piece, base, spot, light)`

向持手机的观众指出这件作品，并说明从指定位置利用窗户的侧光取景的方法。

- 参数类型　`bot`（导览机器人）、`guest`（观众）、`piece`（雕塑）、`base`（展台）、`spot`（取景位置）、`light`（光源）
- 执行前须同时满足　`bot`靠近`base`；`guest`站在`base`旁；`guest`正在谈论`piece`；`guest`手持手机；`piece`由`base`承托；从`spot`能看见`base`；`light`向`spot`提供侧光；`light`靠近`base`。
- 执行后成立的事实　`guest`已获示范或说明如何借`light`为`piece`取景。

### `raise_piece(bot, guest, piece, base)`

当着提出请求的观众，双手将作品从展台上拿起并持在身前。

- 参数类型　`bot`（导览机器人）、`guest`（观众）、`piece`（雕塑）、`base`（展台）
- 执行前须同时满足　`bot`靠近`base`；`guest`站在`base`旁；`guest`正在谈论`piece`；`piece`由`base`承托；`bot`双手空着。
- 执行后清除的事实　`piece`由`base`承托；`bot`双手空着。
- 执行后成立的事实　`bot`把`piece`拿在身前；`guest`对如何处理`piece`的请求已获回应。

### `extend_arms(bot, guest, piece, base, light)`

把手中的作品朝近旁的窗户举出，向持手机的观众呈现取景位置。

- 参数类型　`bot`（导览机器人）、`guest`（观众）、`piece`（雕塑）、`base`（展台）、`light`（光源）
- 执行前须同时满足　`bot`靠近`base`；`guest`站在`base`旁；`guest`正在谈论`piece`；`guest`手持手机；`bot`把`piece`拿在身前；`light`靠近`base`。
- 执行后清除的事实　`bot`把`piece`拿在身前。
- 执行后成立的事实　`bot`把`piece`举向`light`；`guest`已获示范或说明如何借`light`为`piece`取景。

### `draw_arms_in(bot, piece, light)`

收回双臂，把仍在手中的作品移回身前。

- 参数类型　`bot`（导览机器人）、`piece`（雕塑）、`light`（光源）
- 执行前须同时满足　`bot`把`piece`举向`light`。
- 执行后清除的事实　`bot`把`piece`举向`light`。
- 执行后成立的事实　`bot`把`piece`拿在身前。

### `replace_piece(bot, piece, base)`

把身前持有的作品放回面前的展台，松开双手。

- 参数类型　`bot`（导览机器人）、`piece`（雕塑）、`base`（展台）
- 执行前须同时满足　`bot`靠近`base`；`bot`把`piece`拿在身前。
- 执行后清除的事实　`bot`把`piece`拿在身前。
- 执行后成立的事实　`piece`由`base`承托；`bot`双手空着。

### `adjust_pose(bot, guest, piece, base, old, new)`

在展台上转动或平移作品至另一个姿态。

- 参数类型　`bot`（导览机器人）、`guest`（观众）、`piece`（雕塑）、`base`（展台）、`old`（展台姿态）、`new`（展台姿态）
- 执行前须同时满足　`bot`靠近`base`；`guest`站在`base`旁；`piece`由`base`承托；`bot`双手空着；`piece`在展台上的姿态记为`old`；展台姿态能从`old`调至`new`。
- 执行后清除的事实　`piece`在展台上的姿态记为`old`。
- 执行后成立的事实　`piece`在展台上的姿态记为`new`；`guest`对如何处理`piece`的请求已获回应。

## 完成条件

最终状态须满足以下所有条件。

- 持手机的观众对如何处理《Standing Figure》的请求已获回应。
- 持手机的观众已获示范或说明如何借展厅窗户为《Standing Figure》取景。

请给出一份完整计划，每行一个动作，使用上面的动作名和对象标识，并按所列顺序填写参数。
