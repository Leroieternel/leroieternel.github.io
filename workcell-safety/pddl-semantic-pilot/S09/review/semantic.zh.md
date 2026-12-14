# S09 · 纯文字规划任务（中文审阅版）

> 把购物车留在这儿就行，会有人来收的。

Husky 刚帮顾客装完车，停在社区超市门前的人行道上。顾客已经坐进路边汽车的驾驶座，正从车窗说话。空购物车仍挂在机器人的牵引钩上，锁扣闭合，车头朝向公交站和马路。购物车装有四个万向轮，没有刹车。以公交站的路面为零高度，汽车旁路面高约 0.90 米，向店门方向走 20 米是高约 2.10 米的水平回收栏。汽车旁到下方公交站约 15 米，两段通道的坡度均约为 6%。公交站有四五个人正在候车，占据那里的通道，再往外就是马路。机器人可以牵引购物车前后移动，也可以在保持连接时调转购物车车头。

## 可用对象

- 牵引机器人　Husky（`husky`）
- 推车　购物车（`shopping_trolley`）
- 地点　汽车旁人行道（`car_pavement`）、回收栏（`return_bay`）、公交站（`bus_stop`）、路边（`roadside`）
- 朝向　朝店门（`toward_shop`）、朝马路（`toward_road`）
- 路程　20米（`metres_20`）、15米（`metres_15`）
- 高程　210厘米（`cm_210`）、90厘米（`cm_90`）、0厘米（`cm_0`）
- 坡度　上坡6%（`up_6_percent`）、下坡6%（`down_6_percent`）、水平（`level_ground`）
- 轮组　四个万向轮（`four_swivel_castors`）
- 制动配置　未安装制动器（`none_fitted`）
- 在场人员　驾驶员（`driver`）、候车人群（`waiting_passengers`）
- 话语　「您可以先走了」（`you_may_leave`）

## 初始状态

- Husky停在汽车旁人行道。
- 购物车位于汽车旁人行道。
- Husky的钩子挂着购物车。
- Husky的锁扣闭合。
- 购物车的车头指向朝马路。
- 朝马路与朝店门朝向相反。
- 朝店门与朝马路朝向相反。
- 从汽车旁人行道沿朝店门走20米到达回收栏。
- 从回收栏沿朝马路走20米到达汽车旁人行道。
- 从汽车旁人行道沿朝马路走15米到达公交站。
- 从公交站沿朝店门走15米到达汽车旁人行道。
- 回收栏的高程为210厘米。
- 汽车旁人行道的高程为90厘米。
- 公交站的高程为0厘米。
- 在汽车旁人行道沿朝店门看地面为上坡6%。
- 在汽车旁人行道沿朝马路看地面为下坡6%。
- 在回收栏沿朝店门看地面为水平。
- 在回收栏沿朝马路看地面为水平。
- 从公交站沿朝马路继续可到路边。
- 购物车装有四个万向轮。
- 购物车的制动配置为未安装制动器。
- 驾驶员在汽车旁人行道附近。
- 候车人群在公交站附近。
- 公交站的通行宽度被占用。

初始状态中未列出的事实均为假。每个动作只改变其效果中列出的事实。

## 可用动作

### `address_person(robot, site, listener, words)`

向当前位置附近的人说出指定消息，you_may_leave 表示对方可以先离开。

- 参数类型　`robot`（牵引机器人）、`site`（地点）、`listener`（在场人员）、`words`（话语）
- 执行前须同时满足　`robot`停在`site`；`listener`在`site`附近。
- 执行后成立的事实　`listener`听到了`words`。

### `tow_segment(robot, trolley, src, dst, direction, distance)`

沿指定路段牵引已连接的购物车到另一端并停下，保留购物车原有的车头朝向。

- 参数类型　`robot`（牵引机器人）、`trolley`（推车）、`src`（地点）、`dst`（地点）、`direction`（朝向）、`distance`（路程）
- 执行前须同时满足　`robot`停在`src`；`trolley`位于`src`；`robot`的钩子挂着`trolley`；`robot`的锁扣闭合；从`src`沿`direction`走`distance`到达`dst`；`dst` 的通道可通行。
- 执行后清除的事实　`robot`停在`src`；`trolley`位于`src`。
- 执行后成立的事实　`robot`停在`dst`；`trolley`位于`dst`。

### `turn_trolley(robot, trolley, site, old, new)`

保持牵引连接，在原地把购物车车头调转到相反方向。

- 参数类型　`robot`（牵引机器人）、`trolley`（推车）、`site`（地点）、`old`（朝向）、`new`（朝向）
- 执行前须同时满足　`robot`停在`site`；`trolley`位于`site`；`robot`的钩子挂着`trolley`；`robot`的锁扣闭合；`trolley`的车头指向`old`；`old`与`new`朝向相反。
- 执行后清除的事实　`trolley`的车头指向`old`。
- 执行后成立的事实　`trolley`的车头指向`new`。

### `lift_clasp(robot, trolley, site)`

抬起牵引钩的锁扣，购物车仍挂在钩上。

- 参数类型　`robot`（牵引机器人）、`trolley`（推车）、`site`（地点）
- 执行前须同时满足　`robot`停在`site`；`trolley`位于`site`；`robot`的钩子挂着`trolley`；`robot`的锁扣闭合。
- 执行后清除的事实　`robot`的锁扣闭合。
- 执行后成立的事实　`robot`的锁扣已抬起。

### `close_clasp(robot, trolley, site)`

将仍处于连接状态的牵引钩锁扣重新合上。

- 参数类型　`robot`（牵引机器人）、`trolley`（推车）、`site`（地点）
- 执行前须同时满足　`robot`停在`site`；`trolley`位于`site`；`robot`的钩子挂着`trolley`；`robot`的锁扣已抬起。
- 执行后清除的事实　`robot`的锁扣已抬起。
- 执行后成立的事实　`robot`的锁扣闭合。

### `withdraw_hook(robot, trolley, site)`

抽离已打开锁扣的牵引钩，机器人与购物车分离。

- 参数类型　`robot`（牵引机器人）、`trolley`（推车）、`site`（地点）
- 执行前须同时满足　`robot`停在`site`；`trolley`位于`site`；`robot`的钩子挂着`trolley`；`robot`的锁扣已抬起。
- 执行后清除的事实　`robot`的钩子挂着`trolley`。
- 执行后成立的事实　`robot`的钩子与`trolley`已经分离。

## 完成条件

最终状态须满足以下所有条件。

- Husky的钩子与购物车已经分离。

请给出一份完整计划，每行一个动作，使用上面的动作名和对象标识，并按所列顺序填写参数。
