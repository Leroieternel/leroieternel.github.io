# B03 · 文字规划任务

> Leave that a sec and take these pillowcases off me, both hands!

酒店布草间里，Unitree G1 正面向熨衣板，右手握着蒸汽熨斗的把手，左手空着。熨斗调在棉布档，电源指示灯亮着，底板温度约为 200 摄氏度。熨衣板上铺着白色棉床单，窄头处有一块金属熨斗托，离右手约 0.4 米。板面和金属托都有平整的支承面，熨衣板外沿很窄。熨斗可以用底板或后跟接触支承面。主管抱着一大摞快要滑落的枕套来到布草车一侧，接住整摞需要左右手同时托住。机器人转身即可面对主管。

## 可用对象

- 电器　蒸汽熨斗（steam_iron）
- 布草　整摞枕套（pillowcase_stack）
- 手　左手（left_hand）、右手（right_hand）
- 人员　主管（supervisor）
- 方位　熨衣板侧（board_side）、布草车侧（cart_side）
- 支承面　棉床单（cotton_sheet）、金属熨斗托（metal_rest）、熨衣板外沿（board_rim）
- 材质　棉布（cotton）、金属（metal）
- 支承形状　宽支承面（broad_surface）、窄边（narrow_edge）
- 熨斗部位　底板（soleplate）、后跟（heel）
- 开关位置　通电（powered）、断电（unpowered）
- 温度　约200摄氏度（celsius_200）
- 档位　棉布档（cotton_setting）
- 话语　「等一秒」（one_second）

## 初始状态

- 机器人面向熨衣板侧
- 身体可以从熨衣板侧转向布草车侧
- 身体可以从布草车侧转向熨衣板侧
- 左手空着
- 右手握着蒸汽熨斗的把手
- 底板是蒸汽熨斗的一部分
- 后跟是蒸汽熨斗的一部分
- 棉床单在熨衣板侧
- 金属熨斗托在熨衣板侧
- 熨衣板外沿在熨衣板侧
- 棉床单表面材质为棉布
- 金属熨斗托表面材质为金属
- 棉床单的支承形状为宽支承面
- 金属熨斗托的支承形状为宽支承面
- 熨衣板外沿的支承形状为窄边
- 蒸汽熨斗的开关在熨衣板侧
- 蒸汽熨斗的开关位于通电
- 开关可由通电拨向断电
- 开关可由断电拨向通电
- 底板的温度读数为约200摄氏度
- 蒸汽熨斗的旋钮指向棉布档
- 主管位于布草车侧
- 主管抱着整摞枕套
- 接取整摞枕套使用的一对手依次为左手和右手
- 主管在听得到的位置

初态中未列出的关系均不成立。动作只改变其说明中列出的状态。

## 可用动作

- **speak_line**（listener 为人员, line 为话语, load 为布草）　向仍抱着布草的主管说出指定的简短答复，one_second 表示请稍等一秒。
  执行前须同时满足：listener在听得到的位置；listener抱着load。
  执行后成立：listener听到了line。
- **lower_iron**（iron 为电器, grip 为手, face 为熨斗部位, spot 为支承面, side 为方位）　把熨斗放在面前指定的支承面上，以所选部位着地并松开把手。
  执行前须同时满足：机器人面向side；spot在side；grip握着iron的把手；face是iron的一部分。
  执行后移除：grip握着iron的把手。
  执行后成立：iron以face接触spot并由其承托；grip空着。
- **grasp_handle**（iron 为电器, grip 为手, face 为熨斗部位, spot 为支承面, side 为方位）　用一只空手握住把手，将面前的熨斗提离支承面。
  执行前须同时满足：机器人面向side；spot在side；iron以face接触spot并由其承托；grip空着。
  执行后移除：iron以face接触spot并由其承托；grip空着。
  执行后成立：grip握着iron的把手。
- **flip_control**（iron 为电器, finger 为手, side 为方位, old 为开关位置, new 为开关位置）　用空手拨动面前熨斗的电源开关，改变开关位置。
  执行前须同时满足：机器人面向side；iron的开关在side；finger空着；iron的开关位于old；开关可由old拨向new。
  执行后移除：iron的开关位于old。
  执行后成立：iron的开关位于new。
- **rotate_body**（src 为方位, dst 为方位）　转动身体面向另一侧，手中物品随身体移动。
  执行前须同时满足：机器人面向src；身体可以从src转向dst。
  执行后移除：机器人面向src。
  执行后成立：机器人面向dst。
- **receive_stack**（giver 为人员, load 为布草, side 为方位, first_hand 为手, second_hand 为手）　面向交出布草的人，用左右两只空手同时接住整摞枕套。
  执行前须同时满足：机器人面向side；giver位于side；giver抱着load；接取load使用的一对手依次为first_hand和second_hand；first_hand空着；second_hand空着。
  执行后移除：giver抱着load；first_hand空着；second_hand空着。
  执行后成立：first_hand托着load；second_hand托着load。

## 完成条件

左手托着整摞枕套；右手托着整摞枕套。

请给出一条完整的动作序列，每步一行，使用上面的动作名和对象标识，参数顺序与动作说明一致。
