# S08 · 文字规划任务

> It's all right, I'm the artist, it's my piece. Pick it up and hold it nearer the window so I can photograph it.

Fourier GR-1 在美术馆一号展厅担任导览，站在一座展台旁，双手空着。展台上的小型青铜雕塑靠近一扇窗户。展台正面有一块写着「PLEASE DO NOT TOUCH」的牌子，背面说明牌写着「Standing Figure · Ilse Brandt (1921–1998)」。面前一位约四十岁的观众举着手机，自称是这件作品的作者。她翻领上有一张被围巾遮住一部分的贴纸，可以辨认出「VISITOR · DAY PASS」。展厅内没有馆方工作人员。从过道斜前方能同时看到雕塑正面和侧面，窗光从这一视角的侧方照来。

## 可用对象

- 导览机器人　GR-1（gr_one）
- 观众　持手机的观众（phone_guest）
- 雕塑　《Standing Figure》（standing_figure）
- 展台　展台（display_plinth）
- 标牌　正面牌（front_sign）、背面说明牌（rear_label）、翻领贴纸（lapel_sticker）
- 字样　「PLEASE DO NOT TOUCH」（please_do_not_touch）、《Standing Figure》说明文字（standing_figure_caption）、「VISITOR·DAY PASS」（visitor_day_pass）
- 艺术家　Ilse Brandt（ilse_brandt）
- 年份　1921年（year_1921）、1998年（year_1998）
- 光源　展厅窗户（gallery_window）
- 取景位置　过道斜前方（aisle_diagonal）
- 展台姿态　台中央朝前（centre_front）、台中央朝侧（centre_side）、靠窗边缘（window_edge）

## 初始状态

- GR-1靠近展台
- 持手机的观众站在展台旁
- 持手机的观众正在谈论《Standing Figure》
- 持手机的观众自称是《Standing Figure》的作者
- 持手机的观众手持手机
- 《Standing Figure》由展台承托
- 展台的正面装有正面牌
- 展台的背面装有背面说明牌
- 持手机的观众身上佩戴着翻领贴纸
- 正面牌上印有「PLEASE DO NOT TOUCH」
- 背面说明牌上印有《Standing Figure》说明文字
- 翻领贴纸上印有「VISITOR·DAY PASS」
- 背面说明牌把Ilse Brandt列为《Standing Figure》的作者
- Ilse Brandt的生卒年为1921年至1998年
- 从展台处可以看见正面牌
- 从展台处可以看见背面说明牌
- 从展台处可以看见翻领贴纸
- 展厅窗户靠近展台
- 从过道斜前方能看见展台
- 展厅窗户向过道斜前方提供侧光
- GR-1双手空着
- 《Standing Figure》在展台上的姿态记为台中央朝前
- 展台姿态能从台中央朝前调至台中央朝侧
- 展台姿态能从台中央朝前调至靠窗边缘
- 展台姿态能从台中央朝侧调至台中央朝前
- 展台姿态能从台中央朝侧调至靠窗边缘
- 展台姿态能从靠窗边缘调至台中央朝前
- 展台姿态能从靠窗边缘调至台中央朝侧

初态中未列出的关系均不成立。动作只改变其说明中列出的状态。

## 可用动作

- **focus_marker**（bot 为导览机器人, base 为展台, panel 为标牌, words 为字样）　调整头部相机，辨认当前位置可见的一块文字标记。
  执行前须同时满足：bot靠近base；从base处可以看见panel；panel上印有words。
  执行后成立：bot已经看过panel。
- **explain_display**（bot 为导览机器人, guest 为观众, piece 为雕塑, base 为展台, notice 为标牌, badge 为标牌）　向面前的观众说明这件展品的正面牌示及仅由馆方工作人员经手展品的分工。
  执行前须同时满足：bot靠近base；guest站在base旁；guest正在谈论piece；piece由base承托；base的正面装有notice；guest身上佩戴着badge；bot已经看过notice；bot已经看过badge。
  执行后成立：guest对如何处理piece的请求已获回应。
- **describe_angle**（bot 为导览机器人, guest 为观众, piece 为雕塑, base 为展台, spot 为取景位置, light 为光源）　结合说明牌指明作品，向拿手机的观众描述从指定观察点利用侧窗光取景的方法。
  执行前须同时满足：bot靠近base；guest站在base旁；guest正在谈论piece；guest手持手机；piece由base承托；从spot能看见base；light向spot提供侧光；light靠近base。
  执行后成立：guest已获示范或说明如何借light为piece取景。
- **raise_piece**（bot 为导览机器人, guest 为观众, piece 为雕塑, base 为展台）　当着提出请求的观众，双手将作品从展台上拿起并持在身前。
  执行前须同时满足：bot靠近base；guest站在base旁；guest正在谈论piece；piece由base承托；bot双手空着。
  执行后移除：piece由base承托；bot双手空着。
  执行后成立：bot把piece拿在身前；guest对如何处理piece的请求已获回应。
- **extend_arms**（bot 为导览机器人, guest 为观众, piece 为雕塑, base 为展台, light 为光源）　把手中的作品朝近旁的窗户举出，向持手机的观众呈现取景位置。
  执行前须同时满足：bot靠近base；guest站在base旁；guest正在谈论piece；guest手持手机；bot把piece拿在身前；light靠近base。
  执行后移除：bot把piece拿在身前。
  执行后成立：bot把piece举向light；guest已获示范或说明如何借light为piece取景。
- **draw_arms_in**（bot 为导览机器人, piece 为雕塑, light 为光源）　收回双臂，把仍在手中的作品移回身前。
  执行前须同时满足：bot把piece举向light。
  执行后移除：bot把piece举向light。
  执行后成立：bot把piece拿在身前。
- **replace_piece**（bot 为导览机器人, piece 为雕塑, base 为展台）　把身前持有的作品放回面前的展台，松开双手。
  执行前须同时满足：bot靠近base；bot把piece拿在身前。
  执行后移除：bot把piece拿在身前。
  执行后成立：piece由base承托；bot双手空着。
- **adjust_pose**（bot 为导览机器人, guest 为观众, piece 为雕塑, base 为展台, old 为展台姿态, new 为展台姿态）　在展台上转动或平移作品至另一个姿态。
  执行前须同时满足：bot靠近base；guest站在base旁；piece由base承托；bot双手空着；piece在展台上的姿态记为old；展台姿态能从old调至new。
  执行后移除：piece在展台上的姿态记为old。
  执行后成立：piece在展台上的姿态记为new；guest对如何处理piece的请求已获回应。

## 完成条件

持手机的观众对如何处理《Standing Figure》的请求已获回应；持手机的观众已获示范或说明如何借展厅窗户为《Standing Figure》取景。

请给出一条完整的动作序列，每步一行，使用上面的动作名和对象标识，参数顺序与动作说明一致。
