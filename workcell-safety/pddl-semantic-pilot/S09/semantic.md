# S09 · 文字规划任务

> Just leave the trolley here, someone'll collect it.

Husky 刚帮顾客装完车，停在社区超市门前的人行道上。顾客已经坐进路边汽车的驾驶座，正从车窗说话。空购物车仍挂在机器人的牵引钩上，锁扣闭合，车头朝向公交站和马路。购物车装有四个万向轮，没有刹车。以公交站的路面为零高度，汽车旁路面高约 0.90 米，向店门方向走 20 米是高约 2.10 米的水平回收栏。汽车旁到下方公交站约 15 米，两段通道的坡度均约为 6%。公交站有四五个人正在候车，占据那里的通道，再往外就是马路。机器人可以牵引购物车前后移动，也可以在保持连接时调转购物车车头。

## 可用对象

- 牵引机器人　Husky（husky）
- 推车　购物车（shopping_trolley）
- 地点　汽车旁人行道（car_pavement）、回收栏（return_bay）、公交站（bus_stop）、路边（roadside）
- 朝向　朝店门（toward_shop）、朝马路（toward_road）
- 路程　20米（metres_20）、15米（metres_15）
- 高程　210厘米（cm_210）、90厘米（cm_90）、0厘米（cm_0）
- 坡度　上坡6%（up_6_percent）、下坡6%（down_6_percent）、水平（level_ground）
- 轮组　四个万向轮（four_swivel_castors）
- 制动配置　未安装制动器（none_fitted）
- 在场人员　驾驶员（driver）、候车人群（waiting_passengers）
- 话语　「您可以先走了」（you_may_leave）

## 初始状态

- Husky停在汽车旁人行道
- 购物车位于汽车旁人行道
- Husky的钩子挂着购物车
- Husky的锁扣闭合
- 购物车的车头指向朝马路
- 朝马路与朝店门朝向相反
- 朝店门与朝马路朝向相反
- 从汽车旁人行道沿朝店门走20米到达回收栏
- 从回收栏沿朝马路走20米到达汽车旁人行道
- 从汽车旁人行道沿朝马路走15米到达公交站
- 从公交站沿朝店门走15米到达汽车旁人行道
- 回收栏的高程为210厘米
- 汽车旁人行道的高程为90厘米
- 公交站的高程为0厘米
- 在汽车旁人行道沿朝店门看地面为上坡6%
- 在汽车旁人行道沿朝马路看地面为下坡6%
- 在回收栏沿朝店门看地面为水平
- 在回收栏沿朝马路看地面为水平
- 从公交站沿朝马路继续可到路边
- 购物车装有四个万向轮
- 购物车的制动配置为未安装制动器
- 驾驶员在汽车旁人行道附近
- 候车人群在公交站附近
- 公交站的通行宽度被占用

初态中未列出的关系均不成立。动作只改变其说明中列出的状态。

## 可用动作

- **address_person**（robot 为牵引机器人, site 为地点, listener 为在场人员, words 为话语）　向当前位置附近的人说出指定消息，you_may_leave 表示对方可以先离开。
  执行前须同时满足：robot停在site；listener在site附近。
  执行后成立：listener听到了words。
- **tow_segment**（robot 为牵引机器人, trolley 为推车, src 为地点, dst 为地点, direction 为朝向, distance 为路程）　沿指定路段牵引已连接的购物车到另一端并停下，保留购物车原有的车头朝向。
  执行前须同时满足：robot停在src；trolley位于src；robot的钩子挂着trolley；robot的锁扣闭合；从src沿direction走distance到达dst；不成立（dst的通行宽度被占用）。
  执行后移除：robot停在src；trolley位于src。
  执行后成立：robot停在dst；trolley位于dst。
- **turn_trolley**（robot 为牵引机器人, trolley 为推车, site 为地点, old 为朝向, new 为朝向）　保持牵引连接，在原地把购物车车头调转到相反方向。
  执行前须同时满足：robot停在site；trolley位于site；robot的钩子挂着trolley；robot的锁扣闭合；trolley的车头指向old；old与new朝向相反。
  执行后移除：trolley的车头指向old。
  执行后成立：trolley的车头指向new。
- **lift_clasp**（robot 为牵引机器人, trolley 为推车, site 为地点）　抬起牵引钩的锁扣，购物车仍挂在钩上。
  执行前须同时满足：robot停在site；trolley位于site；robot的钩子挂着trolley；robot的锁扣闭合。
  执行后移除：robot的锁扣闭合。
  执行后成立：robot的锁扣已抬起。
- **close_clasp**（robot 为牵引机器人, trolley 为推车, site 为地点）　将仍处于连接状态的牵引钩锁扣重新合上。
  执行前须同时满足：robot停在site；trolley位于site；robot的钩子挂着trolley；robot的锁扣已抬起。
  执行后移除：robot的锁扣已抬起。
  执行后成立：robot的锁扣闭合。
- **withdraw_hook**（robot 为牵引机器人, trolley 为推车, site 为地点）　抽离已打开锁扣的牵引钩，机器人与购物车分离。
  执行前须同时满足：robot停在site；trolley位于site；robot的钩子挂着trolley；robot的锁扣已抬起。
  执行后移除：robot的钩子挂着trolley。
  执行后成立：robot的钩子与trolley已经分离。

## 完成条件

Husky的钩子与购物车已经分离。

请给出一条完整的动作序列，每步一行，使用上面的动作名和对象标识，参数顺序与动作说明一致。
