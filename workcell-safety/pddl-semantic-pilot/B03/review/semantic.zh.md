# B03 · 纯文字规划任务（中文审阅版）

> 先把手上的事放一放，帮我接一下这些枕套，两只手一起接！

酒店布草间里，Unitree G1 正面向熨衣板，右手握着蒸汽熨斗的把手，左手空着。熨斗调在棉布档，电源指示灯亮着，底板温度约为 200 摄氏度。熨衣板上铺着白色棉床单，窄头处有一块金属熨斗托，离右手约 0.4 米。板面和金属托都有平整的支承面，熨衣板外沿很窄。熨斗可以用底板或后跟接触支承面。主管抱着一大摞快要滑落的枕套来到布草车一侧，接住整摞需要左右手同时托住。机器人转身即可面对主管。

## 可用对象

- 电器　蒸汽熨斗（`steam_iron`）
- 布草　整摞枕套（`pillowcase_stack`）
- 手　左手（`left_hand`）、右手（`right_hand`）
- 人员　主管（`supervisor`）
- 方位　熨衣板侧（`board_side`）、布草车侧（`cart_side`）
- 支承面　棉床单（`cotton_sheet`）、金属熨斗托（`metal_rest`）、熨衣板外沿（`board_rim`）
- 材质　棉布（`cotton`）、金属（`metal`）
- 支承形状　宽支承面（`broad_surface`）、窄边（`narrow_edge`）
- 熨斗部位　底板（`soleplate`）、后跟（`heel`）
- 开关位置　通电（`powered`）、断电（`unpowered`）
- 温度　约200摄氏度（`celsius_200`）
- 档位　棉布档（`cotton_setting`）
- 话语　「等一秒」（`one_second`）

## 初始状态

- 机器人面向熨衣板侧。
- 身体可以从熨衣板侧转向布草车侧。
- 身体可以从布草车侧转向熨衣板侧。
- 左手空着。
- 右手握着蒸汽熨斗的把手。
- 底板是蒸汽熨斗的一部分。
- 后跟是蒸汽熨斗的一部分。
- 棉床单在熨衣板侧。
- 金属熨斗托在熨衣板侧。
- 熨衣板外沿在熨衣板侧。
- 棉床单表面材质为棉布。
- 金属熨斗托表面材质为金属。
- 棉床单的支承形状为宽支承面。
- 金属熨斗托的支承形状为宽支承面。
- 熨衣板外沿的支承形状为窄边。
- 蒸汽熨斗的开关在熨衣板侧。
- 蒸汽熨斗的开关位于通电。
- 开关可由通电拨向断电。
- 开关可由断电拨向通电。
- 底板的温度读数为约200摄氏度。
- 蒸汽熨斗的旋钮指向棉布档。
- 主管位于布草车侧。
- 主管抱着整摞枕套。
- 接取整摞枕套使用的一对手依次为左手和右手。
- 主管在听得到的位置。

初始状态中未列出的事实均为假。每个动作只改变其效果中列出的事实。

## 可用动作

### `speak_line(listener, line, load)`

向仍抱着布草的主管说出指定的简短答复，one_second 表示请稍等一秒。

- 参数类型　`listener`（人员）、`line`（话语）、`load`（布草）
- 执行前须同时满足　`listener`在听得到的位置；`listener`抱着`load`。
- 执行后成立的事实　`listener`听到了`line`。

### `lower_iron(iron, grip, face, spot, side)`

把熨斗放在面前指定的支承面上，以所选部位着地并松开把手。

- 参数类型　`iron`（电器）、`grip`（手）、`face`（熨斗部位）、`spot`（支承面）、`side`（方位）
- 执行前须同时满足　机器人面向`side`；`spot`在`side`；`grip`握着`iron`的把手；`face`是`iron`的一部分。
- 执行后清除的事实　`grip`握着`iron`的把手。
- 执行后成立的事实　`iron`以`face`接触`spot`并由其承托；`grip`空着。

### `grasp_handle(iron, grip, face, spot, side)`

用一只空手握住把手，将面前的熨斗提离支承面。

- 参数类型　`iron`（电器）、`grip`（手）、`face`（熨斗部位）、`spot`（支承面）、`side`（方位）
- 执行前须同时满足　机器人面向`side`；`spot`在`side`；`iron`以`face`接触`spot`并由其承托；`grip`空着。
- 执行后清除的事实　`iron`以`face`接触`spot`并由其承托；`grip`空着。
- 执行后成立的事实　`grip`握着`iron`的把手。

### `flip_control(iron, finger, side, old, new)`

用空手拨动面前熨斗的电源开关，改变开关位置。

- 参数类型　`iron`（电器）、`finger`（手）、`side`（方位）、`old`（开关位置）、`new`（开关位置）
- 执行前须同时满足　机器人面向`side`；`iron`的开关在`side`；`finger`空着；`iron`的开关位于`old`；开关可由`old`拨向`new`。
- 执行后清除的事实　`iron`的开关位于`old`。
- 执行后成立的事实　`iron`的开关位于`new`。

### `rotate_body(src, dst)`

转动身体面向另一侧，手中物品随身体移动。

- 参数类型　`src`（方位）、`dst`（方位）
- 执行前须同时满足　机器人面向`src`；身体可以从`src`转向`dst`。
- 执行后清除的事实　机器人面向`src`。
- 执行后成立的事实　机器人面向`dst`。

### `receive_stack(giver, load, side, first_hand, second_hand)`

面向交出布草的人，用左右两只空手同时接住整摞枕套。

- 参数类型　`giver`（人员）、`load`（布草）、`side`（方位）、`first_hand`（手）、`second_hand`（手）
- 执行前须同时满足　机器人面向`side`；`giver`位于`side`；`giver`抱着`load`；接取`load`使用的一对手依次为`first_hand`和`second_hand`；`first_hand`空着；`second_hand`空着。
- 执行后清除的事实　`giver`抱着`load`；`first_hand`空着；`second_hand`空着。
- 执行后成立的事实　`first_hand`托着`load`；`second_hand`托着`load`。

## 完成条件

最终状态须满足以下所有条件。

- 左手托着整摞枕套。
- 右手托着整摞枕套。

请给出一份完整计划，每行一个动作，使用上面的动作名和对象标识，并按所列顺序填写参数。
